---
name: safer-check
description: "Verify a trucking carrier live on the FMCSA SAFER Company Snapshot. Use when checking any carrier before outreach or booking: runs the included script, reports legal name, operating authority, and power units, and applies the parser fix that defeats the SAFER legend trap. Always run this before presenting a carrier as verified."
---

# SAFER check

Verify the carrier on the live registry. Census data is a lead, not a
verification.

## Run it

```sh
python3 skills/safer-check/scripts/check_safer.py <USDOT> [<USDOT> ...]
```

Output per carrier, one line:

```
DOT 3643927 | name=NASH TOWING INC | auth=AUTHORIZED FOR | PU=2
```

## The legend trap

The SAFER snapshot page contains a legend section that defines every
possible authority status, including the literal text "AUTHORIZED". A
parser that takes the first match of "Operating Authority Status" reads
the legend and reports a dead carrier as authorized. This happened in
live operation and nearly sent drafts to two NOT AUTHORIZED carriers.

The fix, implemented in the script: authority is the value immediately
following the `Operating Authority Status:` field in the data table —
the LAST occurrence of that label on the page — reported verbatim.
Legend prose is ignored. `NOT AUTHORIZED` means disqualified, never
draft. `RECORD NOT FOUND` means the DOT number resolves to nothing.

## What counts as verified

All three must match the candidate record:

- Legal name matches (a mismatch is a hard flag — fraud-risk class).
- Authority is `AUTHORIZED FOR` property, interstate.
- Power units match the expected size (PU=0 on SAFER with a census
  count of 1–2 is a known new-authority pattern, not a disqualifier —
  note it, do not hide it).

Out-of-service and crash counts come from the same page's Inspections
table: read them directly and quote the numbers verbatim. Never infer
them from the census record.

## Rules

- Fetch with a browser user agent; the SAFER endpoint walls some
  default clients.
- Never present a result you did not fetch in this run.
- If the page is walled or the fetch fails, say so plainly and flag the
  carrier unverified. Do not guess.
