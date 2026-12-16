#!/usr/bin/env python3
"""Print the Google links to record by hand for one search, as seen from a city.

The workflow uses no paid APIs, and Google's terms forbid automated querying,
so rankings, the map pack and AI Overviews are read by a person in a browser.
This builds the links so every run looks at the same results.

Usage:
  python tools/search_urls.py "alcohol detox phoenix" "Phoenix,Arizona,United States" --site example.com

The location string is Google's canonical name for the place (city,state,country).
The `uule` location parameter is undocumented by Google: if the map pack shows
places outside the city, use a VPN or browser location set to that city instead.
"""
import argparse
import base64
from urllib.parse import quote_plus

KEY = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def uule(canonical: str) -> str:
    raw = canonical.encode("utf-8")
    if len(raw) >= len(KEY):
        raise SystemExit("location name too long for uule")
    return "w+CAIQICI" + KEY[len(raw)] + base64.b64encode(raw).decode()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("query")
    ap.add_argument("location", help='e.g. "Phoenix,Arizona,United States"')
    ap.add_argument("--site", help="the audited domain, for the site: check")
    args = ap.parse_args()
    base = f"https://www.google.com/search?q={quote_plus(args.query)}&gl=us&hl=en&uule={uule(args.location)}"
    print("Page 1 (map pack, AI Overview, organic 1-10):")
    print(" ", base)
    print("Page 2 (organic 11-20):")
    print(" ", base + "&start=10")
    if args.site:
        print("Which of the site's pages Google matches to this search:")
        print(" ", f"https://www.google.com/search?q={quote_plus('site:' + args.site + ' ' + args.query)}&gl=us&hl=en")


if __name__ == "__main__":
    main()
