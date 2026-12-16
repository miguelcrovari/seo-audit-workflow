#!/usr/bin/env python3
"""Ask Gemini (grounded in Google Search) the audit's AI prompt several times and
record whether the business is named and which sources the answers cite.

Uses the Gemini API's free tier when GEMINI_API_KEY is set. The free quota for
search grounding depends on the model, and Google's pages have given different
figures, so check your quota. ChatGPT, Perplexity, Claude and Google AI Mode have
no free API route: ask them by hand, 3 times each, in research/<site>/evidence.md.

  python tools/ai_answers.py --out reports/<run> --name "Business Name" --domain example.com \
      --prompt "What are the best alcohol detox centers in Phoenix?"

Writes <out>/ai_answers.json and <out>/ai_answers.md.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests


def ask(prompt: str, model: str, key: str) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {"contents": [{"parts": [{"text": prompt}]}], "tools": [{"google_search": {}}]}
    r = requests.post(url, json=body, headers={"x-goog-api-key": key}, timeout=120)
    data = r.json()
    if r.status_code != 200:
        raise RuntimeError(data.get("error", {}).get("message") or f"HTTP {r.status_code}")
    cand = (data.get("candidates") or [{}])[0]
    text = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []))
    chunks = cand.get("groundingMetadata", {}).get("groundingChunks", [])
    sources = [{"title": c.get("web", {}).get("title"), "uri": c.get("web", {}).get("uri")} for c in chunks if c.get("web")]
    return {"text": text, "sources": sources}


def named(answer: dict, name: str, domain: str | None) -> bool:
    core = re.sub(r"\b(center|centre|inc|llc)\b", "", name, flags=re.I).strip()
    if re.search(re.escape(core), answer["text"], re.I):
        return True
    # Grounding source titles carry the cited site's name or domain
    return bool(domain) and any(domain.lower() in (s.get("title") or "").lower() for s in answer["sources"])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--name", required=True, help="business name as people would write it")
    ap.add_argument("--domain")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--model", default="gemini-2.5-flash", help="model names change; check Google's model list")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("No GEMINI_API_KEY: ask Gemini by hand, with the other assistants, in research/<site>/evidence.md.")
        return 0

    runs = []
    for i in range(args.runs):
        try:
            a = ask(args.prompt, args.model, key)
            a["named"] = named(a, args.name, args.domain)
        except Exception as e:  # noqa: BLE001
            a = {"error": str(e)}
        runs.append(a)
        print(f"run {i + 1}: {'error' if a.get('error') else ('named' if a['named'] else 'not named')}", file=sys.stderr)

    ok = [r for r in runs if not r.get("error")]
    hits = sum(r["named"] for r in ok)
    L = [f"# AI answers: Gemini ({args.model}, grounded in Google Search)", "",
         f"Prompt: *{args.prompt}*", "",
         f"**{args.name} named in {hits} of {len(ok)} runs** (measured; answers vary between runs, "
         "and the API can differ from the Gemini app).", ""]
    for i, r in enumerate(runs, 1):
        L += [f"## Run {i}", ""]
        if r.get("error"):
            L += [f"Error: {r['error']}", ""]
            continue
        L += [f"Named: {'yes' if r['named'] else 'no'}", "", "Sources cited:"]
        L += [f"- {s.get('title')}" for s in r["sources"]] or ["- none"]
        L += ["", "<details><summary>Answer</summary>", "", r["text"], "", "</details>", ""]
    L += ["Not scripted (no free API route): ChatGPT, Perplexity, Claude, Google AI Mode. Record them by hand."]
    (out / "ai_answers.json").write_text(json.dumps({"prompt": args.prompt, "model": args.model, "runs": runs}, indent=2), encoding="utf-8")
    (out / "ai_answers.md").write_text("\n".join(L), encoding="utf-8")
    print(f"done: {out / 'ai_answers.md'}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
