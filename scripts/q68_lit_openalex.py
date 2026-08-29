#!/usr/bin/env python3
"""Q-68 literature audit: OpenAlex title+abstract query battery.

Per the frozen P3a caveat (STATE.md 2026-08-29) OpenAlex's boolean parser is
capped at 3 conjuncts here; longer conjunctions silently degrade.  Every zero
is paired with a control sharing its conjuncts.  OA status of each hit is read
straight off OpenAlex (`open_access.oa_status`, `best_oa_location`), which is
the same signal Unpaywall serves -- repo policy: a login/bot wall is NOT a
paywall.

Usage: python scripts/q68_lit_openalex.py --json out.json
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://api.openalex.org/works"
MAIL = "filipmasarik04@gmail.com"          # OpenAlex polite pool
YEARS = "2010-2026"


def query(search, years=YEARS, per_page=10):
    # title_and_abstract.search honours strict boolean AND/OR; the plain
    # `search=` parameter is relevance-fuzzy and its counts are meaningless
    # (verified 2026-08-29: `iridium AND "optical constants"` gives 446 fuzzy
    # vs 11 boolean, the fuzzy top hits being OLED chemistry).
    f = f"title_and_abstract.search:{search}"
    if years:
        f += f",publication_year:{years}"
    p = {"filter": f, "per_page": per_page, "mailto": MAIL}
    url = BASE + "?" + urllib.parse.urlencode(p)
    for a in range(3):
        try:
            d = json.loads(urllib.request.urlopen(url, timeout=60).read())
            return d
        except Exception as e:                       # noqa: BLE001
            if a == 2:
                return {"meta": {"count": f"ERR {e}"}, "results": []}
            time.sleep(5)
    return {"meta": {"count": "ERR"}, "results": []}


def brief(w):
    loc = w.get("best_oa_location") or {}
    return {
        "title": (w.get("title") or "")[:150],
        "year": w.get("publication_year"),
        "doi": w.get("doi"),
        "oa_status": (w.get("open_access") or {}).get("oa_status"),
        "oa_url": loc.get("pdf_url") or loc.get("landing_page_url"),
        "cited_by": w.get("cited_by_count"),
    }


Q = [
    # controls
    ("CTRL-1", 'iridium', True),
    ("CTRL-2", '"optical constants"', True),
    ("CTRL-3", '"dielectric function" AND cryogenic', True),
    ("CTRL-4", 'Casimir AND temperature', True),
    ("CTRL-5", '"Mattis-Bardeen"', True),
    # iridium
    ("OA-IR-1", 'iridium AND "optical constants"', False),
    ("OA-IR-2", 'iridium AND "dielectric function"', False),
    ("OA-IR-3", 'iridium AND "optical constants" AND cryogenic', False),
    ("OA-IR-4", 'iridium AND ellipsometry AND "low temperature"', False),
    ("OA-IR-5", 'iridium AND "optical conductivity"', False),
    # gold
    ("OA-AU-1", 'gold AND "optical constants" AND cryogenic', False),
    ("OA-AU-2", 'gold AND "dielectric function" AND "low temperature"', False),
    ("OA-AU-3", '"gold film" AND "Drude" AND cryogenic', False),
    ("OA-AU-4", 'gold AND ellipsometry AND "4 K"', False),
    # niobium
    ("OA-NB-1", 'niobium AND "optical constants"', False),
    ("OA-NB-2", 'niobium AND "dielectric function" AND superconducting',
     False),
    ("OA-NB-3", 'niobium AND "surface impedance" AND terahertz', False),
    ("OA-NB-4", 'niobium AND "optical conductivity" AND superconducting',
     False),
    # tantalum
    ("OA-TA-1", 'tantalum AND "optical constants"', False),
    ("OA-TA-2", 'tantalum AND "optical conductivity" AND superconducting',
     False),
    ("OA-TA-3", 'tantalum AND "surface impedance" AND terahertz', False),
    # vanadium
    ("OA-V-1", 'vanadium AND "optical constants"', False),
    ("OA-V-2", 'vanadium AND "optical conductivity" AND superconducting',
     False),
    ("OA-V-3", 'vanadium AND "surface impedance" AND superconducting', False),
    # closure / cross-cutting
    ("OA-X-1", 'Casimir AND superconducting AND transition', False),
    ("OA-X-2", 'Casimir AND "temperature dependence" AND "optical '
               'properties"', False),
    ("OA-X-3", '"optical constants" AND metal AND "temperature dependence"',
     False),
    # targeted: the superconducting-Casimir literature (Bimonte et al.)
    ("OA-X-4", 'Casimir AND superconducting AND cavity', False),
    ("OA-X-5", '"Casimir energy" AND superconductor', False),
    ("OA-X-6", 'ellipsometry AND cryogenic AND metal', False),
    ("OA-X-7", '"optical properties" AND "liquid helium" AND film', False),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    rows = []
    for label, s, ctrl in Q:
        d = query(s)
        n = d.get("meta", {}).get("count")
        top = [brief(w) for w in d.get("results", [])[:8]]
        rows.append({"label": label, "search": s, "count": n,
                     "control": ctrl, "top": top})
        print(f"{label:10s} {'CTRL' if ctrl else '    '} {str(n):>8s}  {s}",
              flush=True)
        for t in top[:4]:
            print(f"      [{t['year']}] {t['oa_status']:8s} {t['title'][:95]}")
        time.sleep(1.2)
    if a.json:
        with open(a.json, "w") as f:
            json.dump({"source": "OpenAlex", "years": YEARS, "rows": rows},
                      f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
