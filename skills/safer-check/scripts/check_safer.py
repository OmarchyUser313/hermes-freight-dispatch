#!/usr/bin/env python3
"""Verify carriers live on the FMCSA SAFER Company Snapshot.

Usage: check_safer.py <USDOT> [<USDOT> ...]

Prints one line per carrier: legal name, operating authority, power units.

The SAFER page contains a legend that defines every possible authority
status, including the literal text "AUTHORIZED". A parser that takes the
first match reads the legend and reports dead carriers as authorized.
The fix: authority is the value following the LAST occurrence of the
"Operating Authority Status" label on the page (the data table), reported
verbatim. Legend prose is ignored.

No API key, no dependencies beyond curl. Public FMCSA pages only.
"""

import html
import re
import subprocess
import sys


def fetch(dot):
    url = (
        "https://safer.fmcsa.dot.gov/query.asp?searchtype=ANY"
        "&query_type=queryCarrierSnapshot&query_param=USDOT&query_string=" + dot
    )
    out = subprocess.run(
        ["curl", "-s", "-m", "20", "-A", "Mozilla/5.0", url],
        capture_output=True, text=True,
    ).stdout
    t = html.unescape(out)
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[ \t]+", " ", t)
    return t


def parse(dot):
    t = fetch(dot)
    if "RECORD NOT FOUND" in t.upper() or "No records found" in t:
        print(f"DOT {dot} | name=? | auth=RECORD NOT FOUND | PU=?")
        return False
    # Authority: LAST occurrence of the label = the data table, not the legend.
    occ = [m.start() for m in re.finditer(r"Operating Authority Status", t)]
    auth = "?"
    if occ:
        seg = t[occ[-1]:occ[-1] + 300]
        for val in ["AUTHORIZED FOR", "NOT AUTHORIZED", "OUT-OF-SERVICE", "INACTIVE"]:
            if val in seg:
                auth = val
                break
    pu = re.search(r"Power Units:\s*(\d+)", t)
    name = re.search(r"Legal Name:\s*(.*?)\s*(?:DBA Name|Physical Address)", t)
    print(
        f"DOT {dot} | name={name.group(1).strip()[:60] if name else '?'}"
        f" | auth={auth} | PU={pu.group(1) if pu else '?'}"
    )
    return auth == "AUTHORIZED FOR"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: check_safer.py <USDOT> [<USDOT> ...]", file=sys.stderr)
        sys.exit(2)
    ok = True
    for dot in sys.argv[1:]:
        if not parse(dot):
            ok = False
    sys.exit(0 if ok else 1)
