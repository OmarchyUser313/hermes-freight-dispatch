---
name: carrier-vetting
description: "Hunt and vet small power-only trucking carriers for a dispatch pilot. Use when finding carriers to contact: pulls candidates from FMCSA census data, excludes every carrier already contacted, verifies each pick live on SAFER, and writes a vetting table with email and text drafts. Drafts only — nothing is ever sent by this skill."
---

# Carrier vetting

Hunt small carriers, verify them live, draft the outreach. One round of
work, one output file. Never contact anyone: drafts wait for the human to
approve the exact words.

## The standard

- 1–2 power units preferred (3–4 only if a strong fit).
- ACTIVE on live SAFER, AUTHORIZED FOR property, interstate.
- 0 vehicle out-of-service, 0 crashes preferred. Any vehicle OOS breaks
  the standard unless the human explicitly approves the carrier.
- Published email required. Never guess an address.
- Live SAFER is required on every pick. Census data alone is NOT
  verification — census authority records go stale. A carrier the census
  calls authorized can be NOT AUTHORIZED on live SAFER.

## Exclusions — check before drafting

Exclude every USDOT, MC number, and phone number in:

- All prior hunt files and draft files.
- All prior batch vetting files.
- The disqualified list (NOT AUTHORIZED carriers are never re-drafted,
  and a reply from one is never acted on).

A candidate whose MC number or phone matches an already-contacted
carrier is the SAME carrier even if the legal name differs. Exclude it.
Duplicate outreach to the same carrier is a trust failure.

## Procedure

1. Pull candidates from FMCSA census data (the `az4n-8mr2` dataset or a
   local pool file). Home metros first, then the wider corridor. Rank by
   MCS-150 recency and authority grant date.
2. For each candidate, verify live on SAFER with the `safer-check`
   skill. Record the authority value verbatim from the data table.
3. Disqualify on: NOT AUTHORIZED, OUT-OF-SERVICE, INACTIVE, intrastate-only
   authority, vehicle OOS, or a legal-name mismatch against the source
   listing (fraud-risk class — flag, never draft).
4. Write the vetting file: full table (company, DOT/MC, SAFER legal name,
   PU, authority verbatim, OOS counts, crashes, email, phone, city,
   verdict), counts (verified / disqualified / unresolved), and drafts
   for the verified picks only.
5. Report: what changed, what is verified, what is left. Never present a
   census-only pick as verified. If SAFER is walled, flag the pick
   "SAFER unverified — needs live check."

## Output

One file per round, e.g. `carrier-vetting-batch-N.md`, with the table,
the counts, and the drafts. The send log is the source of truth for what
went out; drafts do not count.
