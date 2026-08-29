#!/usr/bin/env python3
"""Q-70 literature audit: OpenAlex title+abstract query battery.

Oxide/nitride passivation layers on Ir.  Methodology copied from
scripts/q68_lit_openalex.py: ALWAYS `filter=title_and_abstract.search:` (the
plain `search=` parameter is relevance-fuzzy and its counts are
meaningless); <= 3 conjuncts; every zero paired with a control sharing its
conjuncts.  OA status read off OpenAlex directly.

Usage: python scripts/q70_lit_openalex.py --json out.json
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://api.openalex.org/works"
MAIL = "filipmasarik04@gmail.com"          # OpenAlex polite pool
YEARS = "2015-2026"                        # task window


def query(search, years=YEARS, per_page=10):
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
    ("CTRL-1", 'Casimir', True),
    ("CTRL-2", '"optical constants"', True),
    ("CTRL-3", '"iridium oxide"', True),
    ("CTRL-4", '"atomic layer deposition" AND iridium', True),
    ("CTRL-5", 'Casimir AND "thin film"', True),
    # iridium oxide
    ("IRO-1", '"iridium oxide" AND "optical constants"', False),
    ("IRO-2", '"iridium oxide" AND "dielectric function"', False),
    ("IRO-3", '"iridium oxide" AND ellipsometry', False),
    ("IRO-4", '"iridium oxide" AND Casimir', False),
    ("IRO-5", '"iridium oxide" AND "refractive index"', False),
    # iridium nitride
    ("IRN-1", '"iridium nitride"', False),
    ("IRN-2", 'iridium AND nitride AND synthesis', False),
    ("IRN-3", 'IrN2 AND "high pressure"', False),
    # oxide coatings x Casimir
    ("OX-1", 'Casimir AND oxide AND coating', False),
    ("OX-2", 'Casimir AND oxide AND "thin film"', False),
    ("OX-3", 'Casimir AND passivation', False),
    ("OX-4", 'Casimir AND "native oxide"', False),
    ("OX-5", 'Casimir AND nitride', False),
    # Al2O3
    ("ALO-1", 'Casimir AND Al2O3', False),
    ("ALO-2", 'Casimir AND alumina', False),
    ("ALO-3", 'Al2O3 AND "dielectric function" AND "imaginary frequency"',
     False),
    ("ALO-4", 'alumina AND Hamaker', False),
    # HfO2
    ("HFO-1", 'Casimir AND HfO2', False),
    ("HFO-2", 'Casimir AND "hafnium oxide"', False),
    ("HFO-3", 'HfO2 AND "optical constants"', False),
    ("HFO-4", 'HfO2 AND ellipsometry AND "dielectric function"', False),
    # TiO2
    ("TIO-1", 'Casimir AND TiO2', False),
    ("TIO-2", 'Casimir AND "titanium dioxide"', False),
    ("TIO-3", 'TiO2 AND Hamaker', False),
    # cross-cutting: eps(i xi) tabulations for stacks / coatings
    ("X-1", '"imaginary frequency" AND "dielectric function" AND Casimir',
     False),
    ("X-2", 'Lifshitz AND oxide AND metal', False),
    ("X-3", 'Casimir AND multilayer AND coating', False),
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
            print(f"      [{t['year']}] {str(t['oa_status']):8s} "
                  f"{t['title'][:95]}")
        time.sleep(1.2)
    if a.json:
        with open(a.json, "w") as f:
            json.dump({"source": "OpenAlex", "years": YEARS, "rows": rows},
                      f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
