#!/usr/bin/env python3
"""Q-68 literature audit: arXiv API query battery (hit counts only).

Records query string, hit count, and whether the row is a CONTROL (a query
that MUST be non-zero for the zeros in the same battery to be believable).
Methodology copied from the Q-9/P3a Ir palette audit (STATE.md 2026-08-29):
every zero must be accompanied by a green control that shares its conjuncts.

Usage: python scripts/q68_lit_arxiv.py [--json out.json]
"""
import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request

API = "http://export.arxiv.org/api/query?"
WINDOW = "submittedDate:[201001010000 TO 202612312359]"


def hits(query, retries=4):
    # max_results MUST be >= 1: the arXiv API answers max_results=0 with an
    # HTTP 500, and the retry storm that follows earns an HTTP 429 IP block
    # (observed 2026-08-29; the first battery returned 47/47 ERR).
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


# (label, query, is_control)
Q = []


def add(label, q, control=False, windowed=True):
    Q.append((label, f"({q}) AND {WINDOW}" if windowed else q, control))


# ---- controls: broad, must be non-zero -----------------------------------
add("CTRL all:iridium (all-time)", "all:iridium", True, False)
add("CTRL all:iridium (2010-26)", "all:iridium", True)
add("CTRL all:\"optical constants\"", 'all:"optical constants"', True)
add("CTRL all:\"dielectric function\"", 'all:"dielectric function"', True)
add("CTRL all:cryogenic", "all:cryogenic", True)
add("CTRL all:\"low temperature\" AND all:\"optical constants\"",
    'all:"low temperature" AND all:"optical constants"', True)
add("CTRL all:niobium", "all:niobium", True)
add("CTRL all:\"surface impedance\"", 'all:"surface impedance"', True)
add("CTRL all:\"Mattis-Bardeen\"", 'all:"Mattis-Bardeen"', True)
add("CTRL all:\"terahertz time-domain\"", 'all:"terahertz time-domain"', True)
add("CTRL all:gold AND all:\"dielectric function\"",
    'all:gold AND all:"dielectric function"', True)
add("CTRL all:Casimir", "all:Casimir", True)

# ---- Ir (iridium, the METAL) ---------------------------------------------
add("IR-1", 'all:iridium AND all:"optical constants"')
add("IR-2", 'all:iridium AND all:"dielectric function"')
add("IR-3", 'all:iridium AND all:"refractive index"')
add("IR-4", 'all:iridium AND all:"low temperature" AND all:"optical"')
add("IR-5", 'all:iridium AND all:cryogenic AND all:optical')
add("IR-6", 'all:iridium AND all:ellipsometry')
add("IR-7", 'all:iridium AND all:"4 K"')
add("IR-8", 'all:iridium AND all:Casimir')
add("IR-9", 'all:iridium AND all:"optical conductivity"')

# ---- Au -------------------------------------------------------------------
add("AU-1", 'all:gold AND all:"optical constants" AND all:"low temperature"')
add("AU-2", 'all:gold AND all:"dielectric function" AND all:cryogenic')
add("AU-3", 'all:gold AND all:ellipsometry AND all:cryogenic')
add("AU-4", 'all:gold AND all:"optical constants" AND all:"4 K"')
add("AU-5", 'all:gold AND all:Casimir AND all:"low temperature"')
add("AU-6", 'all:"gold film" AND all:"Drude" AND all:"low temperature"')
add("AU-7", 'all:gold AND all:"relaxation rate" AND all:"residual resistivity"')

# ---- Nb -------------------------------------------------------------------
add("NB-1", 'all:niobium AND all:"optical constants"')
add("NB-2", 'all:niobium AND all:"dielectric function" AND all:superconduct*')
add("NB-3", 'all:niobium AND all:"surface impedance"')
add("NB-4", 'all:niobium AND all:"Mattis-Bardeen"')
add("NB-5", 'all:NbN AND all:"terahertz"')
add("NB-6", 'all:niobium AND all:"optical conductivity" AND all:terahertz')
add("NB-7", 'all:niobium AND all:Casimir')

# ---- Ta -------------------------------------------------------------------
add("TA-1", 'all:tantalum AND all:"optical constants"')
add("TA-2", 'all:tantalum AND all:"dielectric function"')
add("TA-3", 'all:tantalum AND all:"surface impedance"')
add("TA-4", 'all:tantalum AND all:"optical conductivity" AND all:terahertz')
add("TA-5", 'all:tantalum AND all:Casimir')

# ---- V --------------------------------------------------------------------
add("V-1", 'all:vanadium AND all:"optical constants"')
add("V-2", 'all:vanadium AND all:"dielectric function" AND all:superconduct*')
add("V-3", 'all:vanadium AND all:"surface impedance"')
add("V-4", 'all:vanadium AND all:"optical conductivity" AND all:terahertz')
add("V-5", 'all:vanadium AND all:Casimir')

# ---- cross-cutting: does anyone claim a cryogenic Casimir ENHANCEMENT? ----
add("X-1", 'all:Casimir AND all:superconduct* AND all:"critical temperature"')
add("X-2", 'all:Casimir AND all:"superconducting transition"')
add("X-3", 'all:Casimir AND all:"temperature dependence" AND all:"dielectric '
           'function"')
add("X-4", 'all:Lifshitz AND all:cryogenic')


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
