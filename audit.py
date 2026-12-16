#!/usr/bin/env python3
"""seo-audit-workflow: gather the evidence for a local SEO + conversion audit.

The script measures; the audit-site skill and a person judge.
Everything it writes is labelled as measured by the script, and what it
cannot see is listed as "check by hand" instead of being guessed.

Usage:
  python audit.py https://example.com --query "alcohol detox phoenix" \
      --service detox --city phoenix \
      --url https://example.com/medical-detox/ --url https://example.com/phoenix-detox/
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.robotparser
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

TOOL_UA = "seo-audit-workflow/0.1 (+https://github.com/miguelcrovari/seo-audit-workflow)"

# AI crawlers and AI user agents whose robots.txt rules we report.
AI_AGENTS = {
    "GPTBot": "OpenAI training crawler",
    "OAI-SearchBot": "ChatGPT search index",
    "ChatGPT-User": "ChatGPT fetching a page for a user",
    "ClaudeBot": "Anthropic crawler",
    "Claude-SearchBot": "Claude search index",
    "Claude-User": "Claude fetching a page for a user",
    "PerplexityBot": "Perplexity index",
    "Perplexity-User": "Perplexity fetching a page for a user",
    "Google-Extended": "Gemini / Google AI training control (not Search)",
    "Googlebot": "Google Search (also feeds AI Overviews / AI Mode)",
    "Bingbot": "Bing (also feeds Copilot)",
    "Applebot-Extended": "Apple AI training control",
    "CCBot": "Common Crawl (used to train many models)",
}

CHALLENGE_MARKERS = [
    "challenge-platform", "cf-chl", "just a moment...", "one moment, please",
    "sgcaptcha", "attention required", "checking your browser", "request is being verified",
]

STRIP_TAGS = ["script", "style", "noscript", "template", "svg", "iframe", "header", "footer", "nav", "form"]
STRIP_SELECTORS = [
    '[data-elementor-type="header"]', '[data-elementor-type="footer"]',
    ".elementor-location-header", ".elementor-location-footer",
    '[role="navigation"]', '[role="banner"]', '[role="contentinfo"]',
    # Divi theme builder header/footer and mega-menu plugins (menus rendered outside <nav>)
    ".et-l--header", ".et-l--footer", ".divimegapro-wrapper", ".divimegapro",
    '[class*="megamenu"]', '[class*="mega-menu"]', '[id*="mega-menu"]',
]

PHONE_RE = re.compile(r"(?:\+?1[\s.-]?)?\(?\b\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b")
STATE_ZIP_RE = re.compile(r"\b[A-Z]{2}\s+\d{5}(?:-\d{4})?\b")
LICENSE_NO_RE = re.compile(r"\blicen[cs]e\s*(?:no\.?|number|#)?\s*[:#]?\s*([A-Z]{1,6}\d{3,})", re.I)


# --------------------------------------------------------------------------- fetch

class Fetcher:
    def __init__(self, user_agent: str, delay: float, timeout: int = 30):
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": user_agent, "Accept-Language": "en-US,en;q=0.9"})
        self.delay = delay
        self.timeout = timeout
        self._last = 0.0

    def get(self, url: str) -> dict:
        wait = self.delay - (time.time() - self._last)
        if wait > 0:
            time.sleep(wait)
        self._last = time.time()
        try:
            r = self.s.get(url, timeout=self.timeout, allow_redirects=True)
            return {
                "url": url, "final_url": r.url, "status": r.status_code,
                "redirects": [h.url for h in r.history],
                "headers": {k.lower(): v for k, v in r.headers.items()},
                "text": r.text, "elapsed_ms": int(r.elapsed.total_seconds() * 1000),
            }
        except requests.RequestException as e:
            return {"url": url, "final_url": url, "status": None, "error": str(e), "text": "", "headers": {}, "redirects": []}


def is_challenge(text: str) -> bool:
    head = text[:20000].lower()
    return any(m in head for m in CHALLENGE_MARKERS)


# --------------------------------------------------------------------------- robots + sitemap

def check_robots(fetcher: Fetcher, root: str, urls: list[str]) -> dict:
    robots_url = urljoin(root, "/robots.txt")
    res = fetcher.get(robots_url)
    out = {"url": robots_url, "status": res["status"], "sitemaps": [], "agents": {}, "raw": res["text"][:5000]}
    if res["status"] != 200 or is_challenge(res["text"]):
        out["note"] = "robots.txt not readable (missing, error or bot challenge)"
        return out
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(res["text"].splitlines())
    out["sitemaps"] = [l.split(":", 1)[1].strip() for l in res["text"].splitlines() if l.lower().startswith("sitemap:")]
    named = {m.lower() for m in re.findall(r"(?im)^\s*user-agent:\s*(\S+)", res["text"])}
    for agent, what in AI_AGENTS.items():
        blocked = [u for u in [root] + urls if not rp.can_fetch(agent, u)]
        out["agents"][agent] = {
            "what": what,
            "named_in_robots": agent.lower() in named,
            "allowed_homepage": rp.can_fetch(agent, root),
            "blocked_audited_urls": blocked,
        }
    out["_parser"] = rp
    return out


def collect_sitemap(fetcher: Fetcher, root: str, declared: list[str], limit: int = 5000) -> dict:
    candidates = declared or [urljoin(root, p) for p in ("/sitemap_index.xml", "/sitemap.xml", "/wp-sitemap.xml")]
    seen_maps, urls, errors = set(), {}, []
    queue = list(candidates)
    while queue and len(seen_maps) < 60 and len(urls) < limit:
        sm = queue.pop(0)
        if sm in seen_maps:
            continue
        seen_maps.add(sm)
        r = fetcher.get(sm)
        if r["status"] == 200 and is_challenge(r["text"]):
            time.sleep(5)  # bot protection sometimes clears on a second, slower request
            r = fetcher.get(sm)
        if r["status"] != 200 or is_challenge(r["text"]):
            why = "bot challenge page" if is_challenge(r["text"]) else (r.get("error") or "not 200")
            errors.append(f"{sm}: status {r['status']}, {why}")
            continue
        soup = BeautifulSoup(r["text"], "xml")
        if soup.find("sitemapindex"):
            queue.extend(loc.get_text(strip=True) for loc in soup.select("sitemap > loc"))
        for u in soup.select("url"):
            loc = u.find("loc")
            if loc:
                lm = u.find("lastmod")
                urls[loc.get_text(strip=True)] = lm.get_text(strip=True) if lm else None
        if not declared and urls:
            break
    return {"sitemaps_read": sorted(seen_maps), "errors": errors, "urls": urls}


def slug_tokens(url: str) -> list[str]:
    path = urlparse(url).path.strip("/").lower()
    return [t for t in re.split(r"[/\-_]+", path) if t]


def menu_service_pages(html: str, root: str, root_host: str, profile: dict, query: dict) -> list[dict]:
    """The main service pages, as the site itself lists them in its header and menus."""
    if not html or is_challenge(html):
        return []
    soup = BeautifulSoup(html, "html.parser")
    terms = {t.lower() for t in profile.get("service_page_terms", [])} | {query["service"], query["city"]}
    # Header, footer and mega-menu containers (the same list the content reader strips out)
    menus = soup.select(", ".join(["nav", "header", "footer"] + STRIP_SELECTORS))
    out, seen = [], set()
    for m in menus:
        for a in m.find_all("a", href=True):
            url = urljoin(root, re.sub(r"\s+", "", a["href"])).split("#")[0].split("?")[0]
            if urlparse(url).netloc.replace("www.", "") != root_host or url.rstrip("/") == root.rstrip("/"):
                continue
            url = url.rstrip("/") + "/"
            if url in seen or not (terms & set(slug_tokens(url))):
                continue
            seen.add(url)
            out.append({"url": url, "label": a.get_text(" ", strip=True)[:60]})
    # Menu sections with 5+ sub-pages (insurers, cities) are template families, counted in the
    # report's site-shape section; keep their parent page, not every child.
    parent = lambda u: "/".join(urlparse(u).path.strip("/").split("/")[:-1])  # noqa: E731
    sizes = Counter(parent(o["url"]) for o in out if parent(o["url"]))
    out = [o for o in out if not parent(o["url"]) or sizes[parent(o["url"])] < 5]
    # Pages naming the searched service or city first
    focus = {query["service"], query["city"]}
    out.sort(key=lambda o: -len(focus & set(slug_tokens(o["url"]))))
    for o in out:
        o["matches_search"] = bool(focus & set(slug_tokens(o["url"])))
    return out


def templated_families(urls: list[str], min_size: int = 5) -> list[dict]:
    """URL groups that share one slug pattern with one varying word,
    e.g. /drug-rehab-mesa/, /drug-rehab-tempe/ ... (often location doorway pages)."""
    fam = defaultdict(set)
    for u in urls:
        toks = slug_tokens(u)
        if len(toks) < 2:
            continue
        for i in range(len(toks)):
            key = "/".join(toks[:i] + ["*"] + toks[i + 1:])
            fam[key].add(u)
    out, covered = [], set()
    for key, members in sorted(fam.items(), key=lambda kv: -len(kv[1])):
        if len(members) >= min_size and not members <= covered:
            out.append({"pattern": key, "count": len(members), "examples": sorted(members)[:8]})
            covered |= members
    return out[:10]


# --------------------------------------------------------------------------- page analysis

def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def term_re(term: str) -> re.Pattern:
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", re.I)


HIDDEN_STYLE_RE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden", re.I)


def is_hidden(el) -> bool:
    if not getattr(el, "attrs", None):
        return False
    return (el.has_attr("hidden") or bool(HIDDEN_STYLE_RE.search(el.get("style", "")))
            or el.get("aria-hidden") == "true")


def main_text_soup(soup: BeautifulSoup, hidden_out: list | None = None) -> BeautifulSoup:
    """The page's own visible content: menus, header, footer, forms, scripts and
    elements hidden with inline CSS removed. Hidden text blocks are collected in hidden_out."""
    body = BeautifulSoup(str(soup.body or soup), "html.parser")
    for sel in STRIP_SELECTORS:
        for el in body.select(sel):
            el.decompose()
    for t in body.find_all(STRIP_TAGS):
        t.decompose()
    for el in body.find_all(is_hidden):
        if el.decomposed:
            continue
        txt = re.sub(r"\s+", " ", el.get_text(" ", strip=True))
        if hidden_out is not None and len(txt) >= 40:
            hidden_out.append({"tag": el.name, "class": " ".join(el.get("class", []))[:60],
                               "words": len(words(txt)), "text": txt[:400]})
        el.decompose()
    return body


def analyse_page(res: dict, root_host: str, profile: dict, query: dict) -> dict:
    page = {
        "url": res["url"], "final_url": res["final_url"], "status": res["status"],
        "redirects": res.get("redirects", []), "elapsed_ms": res.get("elapsed_ms"),
        "error": res.get("error"),
    }
    if res["status"] != 200 or not res["text"]:
        return page
    if is_challenge(res["text"]):
        page["challenge"] = True
        return page

    soup = BeautifulSoup(res["text"], "html.parser")
    head_title = soup.title.get_text(" ", strip=True) if soup.title else ""
    md = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
    robots_meta = soup.find("meta", attrs={"name": re.compile("^robots$", re.I)})
    canon = soup.find("link", rel=lambda v: v and "canonical" in v)
    page.update({
        "title": head_title, "title_len": len(head_title),
        "meta_description": md.get("content", "").strip() if md else None,
        "h1": [h.get_text(" ", strip=True) for h in soup.find_all("h1")],
        "h2": [h.get_text(" ", strip=True) for h in soup.find_all("h2")][:40],
        "canonical": canon.get("href") if canon else None,
        "meta_robots": robots_meta.get("content") if robots_meta else None,
        "x_robots_tag": res["headers"].get("x-robots-tag"),
        "lang": (soup.html.get("lang") if soup.html else None),
    })
    page["noindex"] = any("noindex" in (v or "").lower() for v in (page["meta_robots"], page["x_robots_tag"]))
    page["canonical_points_elsewhere"] = bool(page["canonical"]) and page["canonical"].rstrip("/") != res["final_url"].rstrip("/")

    # Visible main text (header, nav, footer, forms and scripts removed)
    hidden_blocks: list = []
    main = main_text_soup(soup, hidden_blocks)
    page["hidden_text_blocks"] = hidden_blocks
    page["seo_automation_markers"] = sorted({
        attr for el in soup.find_all(True) for attr in el.attrs
        if attr.startswith("data-otto") or attr.startswith("data-metasync")})
    text = re.sub(r"\s+", " ", main.get_text(" ", strip=True))
    full_text = re.sub(r"\s+", " ", (soup.body or soup).get_text(" ", strip=True))
    w = words(text)
    page["word_count_main"] = len(w)
    page["main_text_sample"] = text[:600]

    # Query focus
    slug = " ".join(slug_tokens(res["final_url"]))
    h1 = " ".join(page["h1"])
    first100 = " ".join(w[:100])
    focus = {}
    for label, term in (("service", query["service"]), ("city", query["city"])):
        rx = term_re(term)
        focus[label] = {
            "term": term,
            "in_title": bool(rx.search(head_title)), "in_h1": bool(rx.search(h1)),
            "in_url": bool(rx.search(slug)), "in_first_100_words": bool(rx.search(first100)),
            "count_main": len(rx.findall(text)),
            "per_100_words": round(100 * len(rx.findall(text)) / max(len(w), 1), 2),
        }
    focus["phrase_service_city_count"] = len(re.findall(
        re.escape(query["city"]) + r"\W+(?:\w+\W+){0,2}?" + re.escape(query["service"]) + "|" +
        re.escape(query["service"]) + r"\W+(?:\w+\W+){0,3}?(?:in\W+)?" + re.escape(query["city"]), text, re.I))
    focus["near_me_count"] = len(term_re("near me").findall(text))
    page["focus"] = focus

    # Duplicate blocks inside the page
    blocks = [re.sub(r"\s+", " ", el.get_text(" ", strip=True)) for el in main.find_all(["p", "li", "h2", "h3", "h4"])]
    counts = Counter(b for b in blocks if len(b) >= 60)
    page["duplicate_blocks"] = [{"text": b[:200], "times": n} for b, n in counts.items() if n > 1]
    page["_blocks"] = [b for b in blocks if len(b) >= 60]

    # Facts a patient needs (visible text vs image alt only)
    alts = " ".join(img.get("alt", "") for img in soup.find_all("img"))
    facts = {}
    for cat, terms in profile["facts"].items():
        # in_text = the page's own content. Menus, header and footer repeat on every
        # page, so a term found only there is reported separately, not as page content.
        in_text = sorted({t for t in terms if term_re(t).search(text)})
        in_chrome = sorted({t for t in terms if t not in in_text and term_re(t).search(full_text)})
        in_alt_only = sorted({t for t in terms if t not in in_text and t not in in_chrome and term_re(t).search(alts)})
        facts[cat] = {"in_text": in_text, "in_menu_or_footer_only": in_chrome, "in_image_alt_only": in_alt_only}
    page["facts"] = facts
    page["license_numbers"] = sorted(set(LICENSE_NO_RE.findall(full_text)))
    page["state_zip_mentions"] = sorted(set(STATE_ZIP_RE.findall(full_text)))[:10]

    # Calls and forms
    tel = [a.get("href", "")[4:].strip() for a in soup.select('a[href^="tel:"]')]
    page["tel_links"] = len(tel)
    page["tel_numbers"] = sorted(set(re.sub(r"\D", "", t)[-10:] for t in tel if t))
    page["phone_numbers_in_text"] = sorted(set(re.sub(r"\D", "", p)[-10:] for p in PHONE_RE.findall(full_text)))
    forms = []
    for f in soup.find_all("form"):
        fields = []
        for inp in f.find_all(["input", "select", "textarea"]):
            if inp.get("type") in ("hidden", "submit", "button"):
                continue
            label = ""
            if inp.get("id"):
                lab = f.find("label", attrs={"for": inp["id"]})
                label = lab.get_text(" ", strip=True) if lab else ""
            name = " ".join(filter(None, [inp.get("name"), inp.get("placeholder"), inp.get("aria-label"), label]))
            req = inp.has_attr("required") or inp.get("aria-required") == "true" or "*" in label
            fields.append({"field": name[:80], "type": inp.get("type") or inp.name, "required": req})
        sensitive = [fl["field"] for fl in fields if fl["required"] and any(s in fl["field"].lower() for s in profile["sensitive_form_fields"])]
        forms.append({"fields": len(fields), "required": sum(fl["required"] for fl in fields),
                      "sensitive_required": sensitive, "field_list": fields[:20]})
    page["forms"] = forms
    page["iframes"] = [i.get("src") for i in soup.find_all("iframe") if i.get("src")][:10]

    # Structured data
    types, schema_errors, schema_props = [], 0, set()
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(s.string or "")
        except (json.JSONDecodeError, TypeError):
            schema_errors += 1
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack.extend(node)
            elif isinstance(node, dict):
                t = node.get("@type")
                if t:
                    types.extend(t if isinstance(t, list) else [t])
                    schema_props |= {k for k in node if not k.startswith("@")}
                stack.extend(v for v in node.values() if isinstance(v, (dict, list)))
    page["schema_types"] = sorted(set(map(str, types)))
    page["schema_parse_errors"] = schema_errors
    page["schema_has"] = {k: k in schema_props for k in ("address", "telephone", "geo", "aggregateRating", "medicalSpecialty", "availableService", "openingHours", "openingHoursSpecification")}

    # Links and images
    internal = set()
    for a in soup.find_all("a", href=True):
        href = urljoin(res["final_url"], a["href"]).split("#")[0]
        if urlparse(href).netloc.replace("www.", "") == root_host:
            internal.add(href.rstrip("/") + "/")
    page["internal_links"] = sorted(internal)
    imgs = soup.find_all("img")
    page["images"] = len(imgs)
    page["images_missing_alt"] = sum(1 for i in imgs if not (i.get("alt") or "").strip())
    return page


# --------------------------------------------------------------------------- cross-page

def shingles(blocks: list[str], k: int = 6) -> set:
    w = words(" ".join(blocks))
    return {" ".join(w[i:i + k]) for i in range(max(len(w) - k + 1, 0))}


def cross_page(pages: list[dict], query: dict) -> dict:
    ok = [p for p in pages if p.get("title") is not None]
    srx, crx = term_re(query["service"]), term_re(query["city"])
    competing = []
    for p in ok:
        slug = " ".join(slug_tokens(p["final_url"]))
        targets = {f: bool(srx.search(v)) for f, v in (("title", p["title"]), ("h1", " ".join(p["h1"])), ("url", slug))}
        city = {f: bool(crx.search(v)) for f, v in (("title", p["title"]), ("h1", " ".join(p["h1"])), ("url", slug))}
        if any(targets.values()):
            competing.append({"url": p["final_url"], "service_in": [k for k, v in targets.items() if v],
                              "city_in": [k for k, v in city.items() if v], "title": p["title"], "h1": p["h1"],
                              "words": p["word_count_main"]})
    both = [c for c in competing if c["city_in"]]

    def dupes(field):
        c = defaultdict(list)
        for p in ok:
            v = p.get(field)
            v = " | ".join(v) if isinstance(v, list) else v
            if v:
                c[v.strip().lower()].append(p["final_url"])
        return [{"value": k, "urls": u} for k, u in c.items() if len(u) > 1]

    near = []
    sh = {p["final_url"]: shingles(p.get("_blocks", [])) for p in ok}
    keys = list(sh)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            a, b = sh[keys[i]], sh[keys[j]]
            if len(a) > 50 and len(b) > 50:
                jac = len(a & b) / len(a | b)
                if jac >= 0.3:
                    near.append({"a": keys[i], "b": keys[j], "overlap": round(jac, 2)})
    near.sort(key=lambda x: -x["overlap"])

    matrix = {}
    for p in ok:
        matrix[p["final_url"]] = {cat: v["in_text"] for cat, v in p["facts"].items()}

    links_between = []
    comp_urls = {c["url"].rstrip("/") + "/" for c in competing}
    for p in ok:
        src = p["final_url"].rstrip("/") + "/"
        if src in comp_urls:
            for dst in comp_urls - {src}:
                if dst in p["internal_links"]:
                    links_between.append({"from": src, "to": dst})

    return {
        "competing_for_service": competing,
        "competing_for_service_and_city": both,
        "duplicate_titles": dupes("title"),
        "duplicate_h1": dupes("h1"),
        "duplicate_meta_descriptions": dupes("meta_description"),
        "near_duplicate_pages": near[:20],
        "facts_matrix": matrix,
        "links_between_competing_pages": links_between,
    }


# --------------------------------------------------------------------------- PageSpeed

def pagespeed(url: str, key: str | None) -> dict:
    params = {"url": url, "strategy": "mobile", "category": "performance"}
    if key:
        params["key"] = key
    try:
        r = requests.get("https://www.googleapis.com/pagespeedonline/v5/runPagespeed", params=params, timeout=120)
    except requests.RequestException as e:
        return {"url": url, "error": str(e)}
    if r.status_code != 200:
        return {"url": url, "error": f"HTTP {r.status_code}" + (" (quota: set PSI_API_KEY)" if r.status_code == 429 else "")}
    d = r.json()
    lh = d.get("lighthouseResult", {})
    audits = lh.get("audits", {})
    field = d.get("loadingExperience", {}).get("metrics", {})
    return {
        "url": url,
        "lab_performance_score": round(100 * (lh.get("categories", {}).get("performance", {}).get("score") or 0)),
        "lab_lcp": audits.get("largest-contentful-paint", {}).get("displayValue"),
        "lab_cls": audits.get("cumulative-layout-shift", {}).get("displayValue"),
        "lab_tbt": audits.get("total-blocking-time", {}).get("displayValue"),
        "field_lcp_ms_p75": field.get("LARGEST_CONTENTFUL_PAINT_MS", {}).get("percentile"),
        "field_inp_ms_p75": field.get("INTERACTION_TO_NEXT_PAINT", {}).get("percentile"),
        "field_cls_p75": field.get("CUMULATIVE_LAYOUT_SHIFT_SCORE", {}).get("percentile"),
        "field_data": bool(field),
    }


# --------------------------------------------------------------------------- report

def yn(v):
    return "yes" if v else "no"


def write_report(run: dict, out: Path) -> None:
    q, pages, x, rb = run["query"], run["pages"], run["cross"], run["robots"]
    L = []
    a = L.append
    a(f"# SEO audit evidence: {run['site']}")
    a("")
    a(f"Run {run['run_at']} · query **{q['query']}** · service **{q['service']}** · city **{q['city']}** · "
      f"{len(pages)} pages fetched · user agent `{run['user_agent']}`")
    a("")
    a("Everything below was **measured by the script** from the site's public HTML. "
      "It is evidence, not a diagnosis: the `audit-site` skill turns it into findings, and a person checks them.")
    a("")

    a("## 1. Can crawlers get in?")
    a("")
    home = run["homepage"]
    a(f"- Homepage fetch: status {home['status']}, bot challenge page: **{yn(home.get('challenge'))}**.")
    a(f"- robots.txt: status {rb['status']}. Sitemaps declared: {len(rb.get('sitemaps', []))}.")
    if rb.get("agents"):
        a("")
        a("| Agent | What it is | Named in robots.txt | Allowed (homepage) | Audited URLs blocked |")
        a("|---|---|---|---|---|")
        for ag, v in rb["agents"].items():
            a(f"| {ag} | {v['what']} | {yn(v['named_in_robots'])} | {yn(v['allowed_homepage'])} | {len(v['blocked_audited_urls'])} |")
    a("")
    a("> robots.txt is only the stated rule. A firewall or bot-protection service (e.g. Cloudflare) can still block "
      "real AI crawlers. That is **not testable from outside**; check the firewall/bot logs with access.")
    a("")

    sm = run["sitemap"]
    a("## 2. Site size, main service pages and templated pages")
    a("")
    mp = run.get("menu_service_pages", [])
    a(f"- Main service pages in the site's own menus: **{len(mp)}** (audited first, after the homepage)")
    for m in mp[:20]:
        a(f"  - {m['label'] or '-'}: {m['url']}")
    a(f"- Sitemap URLs found: **{len(sm['urls'])}** (from {len(sm['sitemaps_read'])} sitemap files).")
    for e in sm["errors"]:
        a(f"- Sitemap not read: {e}")
    fams = run.get("templated_families", [])
    if fams:
        a("- URL families that share one pattern with one varying word (often location or doorway pages):")
        for f in fams:
            a(f"  - `{f['pattern']}`: {f['count']} URLs, e.g. {', '.join(f['examples'][:4])}")
    a("")

    a(f"## 3. Which pages compete for \"{q['query']}\"")
    a("")
    comp = x["competing_for_service"]
    if comp:
        a("| URL | Service term in | City term in | Main words | H1 |")
        a("|---|---|---|---|---|")
        for c in comp:
            a(f"| {c['url']} | {', '.join(c['service_in'])} | {', '.join(c['city_in']) or '-'} | {c['words']} | {' / '.join(c['h1'])[:80]} |")
    a("")
    a(f"- Pages with **both** the service and the city in title, H1 or URL: **{len(x['competing_for_service_and_city'])}**. "
      "More than one is a cannibalisation risk (Google has to pick which page answers the search). "
      "Confirm with a `site:` search and Search Console's Pages report for the query.")
    if x["links_between_competing_pages"]:
        a(f"- Internal links between these competing pages: {len(x['links_between_competing_pages'])}.")
    a("")

    a("## 4. The facts a caller needs, page by page")
    a("")
    cats = list(next(iter(x["facts_matrix"].values()), {}).keys()) if x["facts_matrix"] else []
    if cats:
        a("| Page | " + " | ".join(cats) + " | License no. |")
        a("|---|" + "---|" * (len(cats) + 1))
        for p in pages:
            if p.get("title") is None:
                continue
            cells = [", ".join(p["facts"][c]["in_text"]) or "**none**" for c in cats]
            a(f"| {p['final_url']} | " + " | ".join(cells) + f" | {', '.join(p['license_numbers']) or '-'} |")
        chrome = [(p["final_url"], c, p["facts"][c]["in_menu_or_footer_only"]) for p in pages if p.get("facts") for c in cats if p["facts"][c]["in_menu_or_footer_only"]]
        if chrome:
            a("")
            a("Only in the menu, header or footer (repeated site-wide, not this page's content):")
            for u, c, t in chrome:
                a(f"- {u}: {c}: {', '.join(t)}")
        alt_only = [(p["final_url"], c, p["facts"][c]["in_image_alt_only"]) for p in pages if p.get("facts") for c in cats if p["facts"][c]["in_image_alt_only"]]
        if alt_only:
            a("")
            a("Only in image alt text (an image badge, not readable text):")
            for u, c, t in alt_only:
                a(f"- {u}: {c}: {', '.join(t)}")
    a("")
    a("> The table is the page's own content (menus, header, footer and forms removed). "
      "A badge that is only an image with no alt text is invisible to this check. "
      "Removing the menu relies on standard HTML tags; on an unusual theme, compare one page by hand.")
    a("")

    a("## 5. Page by page")
    for p in pages:
        a("")
        a(f"### {p['final_url']}")
        a("")
        if p.get("error") or p.get("status") != 200:
            a(f"- Fetch failed: status {p.get('status')} {p.get('error') or ''}")
            continue
        if p.get("challenge"):
            a("- **Bot challenge page returned**; content not analysed.")
            continue
        f = p["focus"]
        a(f"- Title ({p['title_len']} chars): {p['title']}")
        a(f"- H1: {' / '.join(p['h1']) or '**none**'}" + (f" (**{len(p['h1'])} H1s**)" if len(p['h1']) > 1 else ""))
        a(f"- Meta description: {p['meta_description'] or '**none**'}")
        a(f"- Canonical: {p['canonical'] or 'none'}" + (" (**points elsewhere**)" if p["canonical_points_elsewhere"] else "") + f" · noindex: {yn(p['noindex'])}")
        a(f"- Main-content words: {p['word_count_main']}")
        a(f"- \"{f['service']['term']}\": title {yn(f['service']['in_title'])}, H1 {yn(f['service']['in_h1'])}, URL {yn(f['service']['in_url'])}, "
          f"{f['service']['count_main']}× ({f['service']['per_100_words']} per 100 words)")
        a(f"- \"{f['city']['term']}\": title {yn(f['city']['in_title'])}, H1 {yn(f['city']['in_h1'])}, URL {yn(f['city']['in_url'])}, "
          f"{f['city']['count_main']}× ({f['city']['per_100_words']} per 100 words)")
        a(f"- Service + city phrases: {f['phrase_service_city_count']} · \"near me\": {f['near_me_count']}")
        if p["duplicate_blocks"]:
            a(f"- **Repeated text blocks on this page: {len(p['duplicate_blocks'])}**")
            for d in p["duplicate_blocks"][:5]:
                a(f"  - {d['times']}×: \"{d['text'][:140]}…\"")
        if p.get("hidden_text_blocks"):
            hw = sum(h["words"] for h in p["hidden_text_blocks"])
            a(f"- **Text hidden from visitors (inline display:none / hidden): {len(p['hidden_text_blocks'])} blocks, {hw} words.** "
              "Could be a tab or accordion; if it is a keyword list, it is hidden text. Check by hand:")
            for h in p["hidden_text_blocks"][:3]:
                a(f"  - `<{h['tag']} class=\"{h['class']}\">` {h['words']} words: \"{h['text'][:200]}…\"")
        if p.get("seo_automation_markers"):
            a(f"- SEO automation attributes in the HTML: {', '.join(p['seo_automation_markers'])} "
              "(code injected by an SEO tool; see which elements carry them)")
        a(f"- Tap-to-call links: {p['tel_links']} ({', '.join(p['tel_numbers']) or 'none'}) · phone numbers in text: {', '.join(p['phone_numbers_in_text'][:5]) or 'none'}")
        for i, fm in enumerate(p["forms"], 1):
            if fm["fields"]:
                a(f"- Form {i}: {fm['fields']} fields, {fm['required']} required" +
                  (f", **sensitive required: {', '.join(fm['sensitive_required'])}**" if fm["sensitive_required"] else ""))
        if not any(fm["fields"] for fm in p["forms"]):
            a(f"- No HTML form fields found (a form may load in an iframe or by script: {len(p['iframes'])} iframes)")
        a(f"- Structured data types: {', '.join(p['schema_types']) or '**none**'}" +
          (f" · parse errors: {p['schema_parse_errors']}" if p["schema_parse_errors"] else ""))
        a(f"- Images: {p['images']}, missing alt: {p['images_missing_alt']}")

    a("")
    a("## 6. Duplicates and hidden text across pages")
    a("")
    hid = [p for p in pages if p.get("hidden_text_blocks")]
    a(f"- Pages with text hidden from visitors: {len(hid)} of {len(pages)}")
    for p in hid[:10]:
        a(f"  - {p['final_url']}: {sum(h['words'] for h in p['hidden_text_blocks'])} words")
    auto = [p for p in pages if p.get("seo_automation_markers")]
    if auto:
        a(f"- Pages carrying SEO-automation attributes: {len(auto)} of {len(pages)} ({', '.join(sorted({m for p in auto for m in p['seo_automation_markers']}))})")
    for label, key in (("Titles", "duplicate_titles"), ("H1s", "duplicate_h1"), ("Meta descriptions", "duplicate_meta_descriptions")):
        a(f"- {label} used on more than one page: {len(x[key])}")
        for d in x[key][:5]:
            a(f"  - \"{d['value'][:90]}\": {', '.join(d['urls'])}")
    if x["near_duplicate_pages"]:
        a("- Page pairs sharing ≥30% of their main text (6-word sequences):")
        for n in x["near_duplicate_pages"][:10]:
            a(f"  - {n['overlap']:.0%}: {n['a']} ↔ {n['b']}")
    a("")

    a("## 7. Mobile speed (Google PageSpeed Insights)")
    a("")
    if not run["pagespeed"]:
        a("- Not run (`--no-pagespeed`).")
    for ps in run["pagespeed"]:
        if ps.get("error"):
            a(f"- {ps['url']}: not measured ({ps['error']})")
        else:
            a(f"- {ps['url']}: lab score {ps['lab_performance_score']}, LCP {ps['lab_lcp']}, CLS {ps['lab_cls']}, TBT {ps['lab_tbt']}; "
              f"real-user data: " + (f"LCP p75 {ps['field_lcp_ms_p75']} ms, INP p75 {ps['field_inp_ms_p75']} ms" if ps["field_data"] else "none"))
    a("")

    a("## 8. Not checked by this script: check by hand")
    a("")
    for item in [
        "Google rankings, the map pack and AI Overviews: `tools/serp.py` (SerpApi free tier) or by hand; never scrape Google.",
        "AI answers: `tools/ai_answers.py` for Gemini (free tier); ChatGPT, Perplexity, Claude and AI Mode by hand.",
        "Google Business Profile: name, category, landing URL, reviews, photos, Q&A.",
        "Directory listings AI answers cite (FindTreatment.gov, Psychology Today, state lists).",
        "Whether real AI crawlers get past the firewall / bot protection (needs the firewall logs).",
        "Content loaded by JavaScript after page load (this script reads the HTML as served).",
        "With access: Search Console (queries and pages for the service + city), call tracking by landing page, GBP calls, form completions.",
    ]:
        a(f"- {item}")
    a("")
    out.write_text("\n".join(L), encoding="utf-8")


# --------------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description="Gather SEO + conversion evidence for one site and one search.")
    ap.add_argument("site", help="Site root, e.g. https://example.com")
    ap.add_argument("--query", required=True, help='The search to audit for, e.g. "alcohol detox phoenix"')
    ap.add_argument("--service", required=True, help="Service word in the query, e.g. detox")
    ap.add_argument("--city", required=True, help="City in the query, e.g. phoenix")
    ap.add_argument("--url", action="append", default=[], help="Priority page to audit (repeatable)")
    ap.add_argument("--profile", default=str(Path(__file__).with_name("profiles") / "treatment-center.json"))
    ap.add_argument("--max-pages", type=int, default=25, help="Pages to fetch in total (priority pages first)")
    ap.add_argument("--delay", type=float, default=1.5, help="Seconds between requests (be polite)")
    ap.add_argument("--user-agent", default=TOOL_UA)
    ap.add_argument("--no-pagespeed", action="store_true")
    ap.add_argument("--out", default="reports")
    args = ap.parse_args()

    profile = json.loads(Path(args.profile).read_text())
    root = args.site.rstrip("/") + "/"
    host = urlparse(root).netloc.replace("www.", "")
    query = {"query": args.query, "service": args.service.lower(), "city": args.city.lower()}
    f = Fetcher(args.user_agent, args.delay)

    print(f"[1/5] homepage + robots.txt for {root}", file=sys.stderr)
    home_res = f.get(root)
    robots = check_robots(f, root, args.url)
    rp = robots.pop("_parser", None)

    print("[2/5] sitemap", file=sys.stderr)
    sm = collect_sitemap(f, root, robots.get("sitemaps", []))
    sm_urls = list(sm["urls"])

    # Pick pages: priority URLs, homepage, the main service pages in the site's own menu,
    # then sitemap URLs whose slug mentions the service or city.
    menu_pages = menu_service_pages(home_res["text"], root, host, profile, query)
    stoks = {query["service"], query["city"]}
    ranked = sorted(sm_urls, key=lambda u: -len(stoks & set(slug_tokens(u))))
    picked = []
    menu_hits = [m["url"] for m in menu_pages if m["matches_search"]]
    menu_rest = [m["url"] for m in menu_pages if not m["matches_search"]]
    sitemap_hits = [u for u in ranked if stoks & set(slug_tokens(u))]
    for u in args.url + [root] + menu_hits + sitemap_hits[:10] + menu_rest + sitemap_hits[10:]:
        u = u if u.endswith("/") or "." in urlparse(u).path.split("/")[-1] else u + "/"
        if u not in picked and (rp is None or rp.can_fetch(args.user_agent, u)):
            picked.append(u)
    picked = picked[: args.max_pages]

    print(f"[3/5] fetching {len(picked)} pages", file=sys.stderr)
    pages = []
    out_dir = Path(args.out) / f"{host}-{dt.date.today().isoformat()}"
    (out_dir / "html").mkdir(parents=True, exist_ok=True)
    for i, u in enumerate(picked, 1):
        res = home_res if u == root else f.get(u)
        if res["status"] == 200 and is_challenge(res["text"]):
            time.sleep(5)
            res = f.get(u)
        print(f"   {i}/{len(picked)} {res['status']} {u}", file=sys.stderr)
        name = re.sub(r"[^a-z0-9]+", "-", urlparse(u).path.lower()).strip("-") or "home"
        (out_dir / "html" / f"{name}.html").write_text(res["text"], encoding="utf-8")
        pages.append(analyse_page(res, host, profile, query))

    print("[4/5] cross-page checks", file=sys.stderr)
    cross = cross_page(pages, query)

    ps = []
    if not args.no_pagespeed:
        print("[5/5] PageSpeed Insights (mobile)", file=sys.stderr)
        for u in (args.url or [root])[:3]:
            ps.append(pagespeed(u, os.environ.get("PSI_API_KEY")))

    run = {
        "site": root, "run_at": dt.datetime.now().isoformat(timespec="seconds"), "user_agent": args.user_agent,
        "query": query, "homepage": {"status": home_res["status"], "challenge": is_challenge(home_res["text"])},
        "robots": robots, "sitemap": {"sitemaps_read": sm["sitemaps_read"], "errors": sm["errors"], "urls": sm["urls"]},
        "templated_families": templated_families(sm_urls), "menu_service_pages": menu_pages,
        "pages": pages, "cross": cross, "pagespeed": ps,
    }
    for p in run["pages"]:
        p.pop("_blocks", None)
    (out_dir / "data.json").write_text(json.dumps(run, indent=2, default=str), encoding="utf-8")
    write_report(run, out_dir / "report.md")
    print(f"done: {out_dir / 'report.md'}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
