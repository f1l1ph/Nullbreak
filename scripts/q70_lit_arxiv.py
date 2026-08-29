#!/usr/bin/env python3
"""Q-70 literature audit: arXiv API query battery (hit counts only).

Oxide/nitride passivation layers on Ir: eps(i xi) measurements or Casimir
studies of oxide coatings (IrO2, Al2O3, HfO2, TiO2) on metals, and Ir
nitrides.  Methodology copied from scripts/q68_lit_arxiv.py: every zero must
be accompanied by a green control sharing its conjuncts.

TOOLING (Q-68 lessons, STATE.md 2026-08-29): max_results MUST be >= 1 (the
API answers max_results=0 with HTTP 500 and the retry storm earns an HTTP
429 IP block); >= 8 s spacing; a 500 is NOT a zero.

Usage: python scripts/q70_lit_arxiv.py [--json out.json]
"""
import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request

API = "http://export.arxiv.org/api/query?"
WINDOW = "submittedDate:[201501010000 TO 202612312359]"   # task: 2015-2026


def hits(query, retries=4):
    url = API + urllib.parse.urlencode(
        {"search_query": query, "max_results": 1})
    for a in range(retries):
        try:
            d = urllib.request.urlopen(url, timeout=90).read().decode()
            m = re.search(r"opensearch:totalResults[^>]*>(\d+)<", d)
            if m:
                return int(m.group(1))
        except Exception as e:                       # noqa: BLE001
            if a == retries - 1:
                return f"ERR {e}"
        time.sleep(30 * (a + 1))                     # back off hard on 429
    return "ERR no-count"


Q = []


def add(label, q, control=False, windowed=True):
    Q.append((label, f"({q}) AND {WINDOW}" if windowed else q, control))


# ---- controls: broad, must be non-zero -----------------------------------
add("CTRL all:Casimir", "all:Casimir", True)
add("CTRL all:\"optical constants\"", 'all:"optical constants"', True)
add("CTRL all:iridium", "all:iridium", True)
add("CTRL all:\"iridium oxide\" (all-time)", 'all:"iridium oxide"', True,
    False)
add("CTRL all:Al2O3", "all:Al2O3", True)
add("CTRL all:HfO2", "all:HfO2", True)
add("CTRL all:TiO2 AND all:\"optical\"", 'all:TiO2 AND all:optical', True)
add("CTRL all:\"atomic layer deposition\"", 'all:"atomic layer deposition"',
    True)
add("CTRL all:nitride", "all:nitride", True)
add("CTRL all:Hamaker", "all:Hamaker", True)

# ---- generic oxide/nitride x Casimir/eps crossings -----------------------
add("OX-1", 'all:oxide AND all:Casimir AND all:"thin film"')
add("OX-2", 'all:oxide AND all:Casimir AND all:coating')
add("OX-3", 'all:nitride AND all:Casimir')
add("OX-4", 'all:Casimir AND all:passivation')
add("OX-5", 'all:Casimir AND all:overlayer')
add("OX-6", 'all:Hamaker AND all:oxide AND all:"thin film"')

# ---- IrO2 / iridium oxide ------------------------------------------------
add("IRO-1", 'all:"iridium oxide" AND all:"optical constants"', windowed=False)
add("IRO-2", 'all:"iridium oxide" AND all:"dielectric function"',
    windowed=False)
add("IRO-3", 'all:"iridium oxide" AND all:ellipsometry', windowed=False)
add("IRO-4", 'all:"iridium oxide" AND all:Casimir', windowed=False)
add("IRO-5", 'all:IrO2 AND all:"optical conductivity"', windowed=False)

# ---- iridium nitride -----------------------------------------------------
add("IRN-1", 'all:"iridium nitride"', windowed=False)
add("IRN-2", 'all:IrN AND all:nitride', windowed=False)
add("IRN-3", 'all:iridium AND all:nitride AND all:optical', windowed=False)

# ---- Al2O3 ---------------------------------------------------------------
add("ALO-1", 'all:Al2O3 AND all:Casimir')
add("ALO-2", 'all:alumina AND all:Casimir')
add("ALO-3", 'all:Al2O3 AND all:Hamaker')
add("ALO-4", 'all:Al2O3 AND all:"dielectric function" AND all:ellipsometry')

# ---- HfO2 ----------------------------------------------------------------
add("HFO-1", 'all:HfO2 AND all:Casimir')
add("HFO-2", 'all:HfO2 AND all:"optical constants"')
add("HFO-3", 'all:hafnia AND all:ellipsometry')
add("HFO-4", 'all:HfO2 AND all:Hamaker')

# ---- TiO2 ----------------------------------------------------------------
add("TIO-1", 'all:TiO2 AND all:Casimir')
add("TIO-2", 'all:"titanium dioxide" AND all:Casimir')
add("TIO-3", 'all:TiO2 AND all:Hamaker')

# ---- oxide-on-metal coating optics --------------------------------------
add("XM-1", 'all:oxide AND all:metal AND all:Casimir')
add("XM-2", 'all:"native oxide" AND all:Casimir')
add("XM-3", 'all:"oxide layer" AND all:Casimir')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    rows = []
    for label, q, ctrl in Q:
        n = hits(q)
        rows.append({"label": label, "query": q, "hits": n, "control": ctrl})
        print(f"{label:12s} {'CTRL' if ctrl else '    '} {str(n):>7s}  {q}",
              flush=True)
        time.sleep(8.0)                     # arXiv API courtesy rate limit
    if a.json:
        with open(a.json, "w") as f:
            json.dump({"source": "arXiv API", "window": WINDOW,
                       "rows": rows}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
