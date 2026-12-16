#!/usr/bin/env python3
"""Collect Google results for each search, as seen from a city: organic 1-20,
the map pack, the AI Overview and its sources, and where the audited site ranks.

Uses SerpApi's free tier (250 searches a month) when SERPAPI_KEY is set: about
2 searches per query (pages 1 and 2) plus one per AI Overview that needs a
second request. Without a key it prints the Google links to record by hand,
because Google's terms forbid querying it with a script directly.

  python tools/serp.py --out reports/<run> --domain example.com \
      --location "Phoenix,Arizona,United States" \
      --search "alcohol detox phoenix" --search "drug rehab phoenix"

Writes <out>/serp.json and <out>/serp.md.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
from pathlib import Path
from urllib.parse import quote_plus, urlparse

import requests

API = "https://serpapi.com/search.json"
KEY_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def uule(canonical: str) -> str:
    """Google's (undocumented) location parameter for a canonical place name."""
    raw = canonical.encode("utf-8")
    return "w+CAIQICI" + KEY_CHARS[len(raw)] + base64.b64encode(raw).decode()


def manual_links(search: str, location: str, domain: str | None) -> list[str]:
    base = f"https://www.google.com/search?q={quote_plus(search)}&gl=us&hl=en&uule={uule(location)}"
    links = [f"Page 1 (map pack, AI Overview, organic 1-10): {base}", f"Page 2: {base}&start=10"]
    if domain:
        links.append(f"site: check: https://www.google.com/search?q={quote_plus('site:' + domain + ' ' + search)}&gl=us&hl=en")
    return links


def host(url: str | None) -> str:
    return urlparse(url or "").netloc.lower().removeprefix("www.")


def get(params: dict, key: str) -> dict:
    r = requests.get(API, params={**params, "api_key": key}, timeout=60)
    data = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
    if r.status_code != 200 or data.get("error"):
        raise RuntimeError(data.get("error") or f"HTTP {r.status_code}")
    return data


def local_places(data: dict) -> list[dict]:
    lr = data.get("local_results")
    places = lr.get("places", []) if isinstance(lr, dict) else (lr or [])
    out = []
    for p in places[:10]:
        links = p.get("links") or {}
        out.append({"position": p.get("position"), "name": p.get("title"), "rating": p.get("rating"),
                    "reviews": p.get("reviews"), "type": p.get("type"),
                    "website": links.get("website") if isinstance(links, dict) else None})
    return out


def ai_overview(data: dict, key: str) -> dict:
    ao = data.get("ai_overview")
    if not ao:
        return {"shown": False}
    if ao.get("page_token") and not ao.get("references"):
        try:  # some AI Overviews load in a second request
            ao = get({"engine": "google_ai_overview", "page_token": ao["page_token"]}, key).get("ai_overview", ao)
        except Exception as e:  # noqa: BLE001
            return {"shown": True, "error": f"second request failed: {e}"}
    refs = [{"title": r.get("title"), "link": r.get("link"), "source": r.get("source")} for r in ao.get("references", [])]
    return {"shown": True, "references": refs}


def collect(search: str, location: str, pages: int, key: str, domain: str | None) -> dict:
    res = {"search": search, "organic": [], "map_pack": [], "ai_overview": {"shown": False}}
    for page in range(pages):
        data = get({"engine": "google", "q": search, "location": location, "google_domain": "google.com",
                    "gl": "us", "hl": "en", "start": page * 10}, key)
        for o in data.get("organic_results", []):
            res["organic"].append({"position": page * 10 + (o.get("position") or 0), "title": o.get("title"), "link": o.get("link")})
        if page == 0:
            res["map_pack"] = local_places(data)
            res["ai_overview"] = ai_overview(data, key)
    if domain:
        d = domain.lower().removeprefix("www.")
        own = [o for o in res["organic"] if host(o["link"]) == d]
        res["site"] = {"organic_position": own[0]["position"] if own else None, "organic_page": own[0]["link"] if own else None,
                       "in_map_pack": next((p["position"] for p in res["map_pack"] if host(p.get("website")) == d), None),
                       "cited_in_ai_overview": any(host(r.get("link")) == d for r in res["ai_overview"].get("references", []))}
    return res


def write_md(results: list[dict], location: str, domain: str | None, out: Path) -> None:
    L = [f"# Google results from {location}", "",
         "Collected with SerpApi's free tier (measured). Results vary by device, time and personalisation; "
         "the map pack ordering from an API can differ from what a phone in the city sees.", ""]
    for r in results:
        L += [f"## {r['search']}", ""]
        if r.get("error"):
            L += [f"Not collected: {r['error']}", ""]
            continue
        s = r.get("site")
        if s:
            L += [f"- **{domain}**: organic position {s['organic_position'] or 'not in top 20'}"
                  + (f" ({s['organic_page']})" if s["organic_page"] else "")
                  + f" · map pack {s['in_map_pack'] or 'not matched by website'} · cited in AI Overview: {'yes' if s['cited_in_ai_overview'] else 'no'}"]
        ao = r["ai_overview"]
        L.append(f"- AI Overview: {'shown' if ao.get('shown') else 'not shown'}" + (f" ({ao['error']})" if ao.get("error") else ""))
        for ref in ao.get("references", [])[:8]:
            L.append(f"  - {ref.get('source') or host(ref.get('link'))}: {ref.get('link')}")
        if r["map_pack"]:
            L += ["", "| Map pack | Name | Rating | Reviews | Website |", "|---|---|---|---|---|"]
            for p in r["map_pack"]:
                L.append(f"| {p['position']} | {p['name']} | {p['rating']} | {p['reviews']} | {host(p.get('website')) or '-'} |")
        L += ["", "| Organic | Domain | Page |", "|---|---|---|"]
        for o in r["organic"][:20]:
            L.append(f"| {o['position']} | {host(o['link'])} | {o['link']} |")
        L.append("")
    out.write_text("\n".join(L), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--search", action="append", required=True, help="repeatable")
    ap.add_argument("--location", required=True, help='Google canonical name, e.g. "Phoenix,Arizona,United States"')
    ap.add_argument("--domain", help="the audited site, to find its positions")
    ap.add_argument("--pages", type=int, default=2, help="result pages per search (10 results each)")
    ap.add_argument("--out", required=True, help="run folder")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    key = os.environ.get("SERPAPI_KEY")

    if not key:
        print("No SERPAPI_KEY: record these by hand in research/<site>/evidence.md (Google's terms forbid scripted queries).\n")
        for s in args.search:
            print(f"## {s}")
            for line in manual_links(s, args.location, args.domain):
                print("  " + line)
            print()
        return 0

    results = []
    for s in args.search:
        try:
            results.append(collect(s, args.location, args.pages, key, args.domain))
            print(f"collected: {s}", file=sys.stderr)
        except Exception as e:  # noqa: BLE001
            results.append({"search": s, "error": str(e), "organic": [], "map_pack": [], "ai_overview": {}})
            print(f"failed: {s}: {e}", file=sys.stderr)
    (out / "serp.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    write_md(results, args.location, args.domain, out / "serp.md")
    print(f"done: {out / 'serp.md'}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
