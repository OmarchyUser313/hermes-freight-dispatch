# Freight Dispatch for Hermes Agent

A working dispatch desk in a plugin. It vets small trucking carriers against
live FMCSA SAFER records, drafts review-first outreach, and runs the
dispatcher workflow end to end — hunt, verify, draft, send log, follow-up.

This is not a demo. It is the extracted workflow of **Mack**, the Hermes
agent who runs dispatch at Trackwell Logistics, a new dispatch service based
in metro Detroit and Nashville. In four days of live operation Mack vetted
12 batches of carriers, verified every pick live on SAFER before a word went
out, and built a 182-email pilot pipeline with a human approving every send.

## Install

```sh
hermes plugins install OmarchyUser313/hermes-freight-dispatch --no-enable
hermes plugins enable freight-dispatch
```

Start a new session, then ask Hermes to load a skill, e.g.
`freight-dispatch:carrier-vetting`. Requires Hermes 0.21.6 or later.
No MCP server, no hooks, no background service, no API keys. The only
network calls are plain HTTPS reads of public FMCSA pages.

## What is inside

| Skill | What it does |
|---|---|
| `carrier-vetting` | Hunt small power-only carriers from FMCSA census data, exclude every carrier already contacted, and produce a vetting table with drafts. |
| `safer-check` | Verify one carrier live on SAFER with the included script — legal name, operating authority, power units — with the parser fix that defeats the SAFER legend trap. |
| `outreach-drafts` | Write the review-first email and text drafts: dispatch agency, never a broker, 6% of linehaul, first load free, loads in the carrier's name. |
| `dispatch-briefs` | Run the dispatcher in rounds: one brief per round, one output file per round, idle time treated as a bug. |

## The rule that matters

Nothing goes out without the human approving the exact words. The agent
drafts. The human sends. Every load needs the co-founder's approval before it
is booked. The plugin never signs anything, never spends money, never
promises a rate or a load, and never touches freight money. Loads book only
in the carrier's name under their MC number.

## The SAFER legend trap

The FMCSA Company Snapshot page contains a legend that defines every
possible authority status — including the word AUTHORIZED. A naive parser
matches the legend and calls a dead carrier authorized. Mack did exactly
that once, and two disqualified carriers nearly got drafted. The fix, now
in `skills/safer-check/scripts/check_safer.py`: authority is the value
immediately following the `Operating Authority Status:` field in the data
table — the last occurrence on the page — reported verbatim. Census data
alone is never verification; census authority records go stale.

## Validate

```sh
hermes plugins validate .
```

## Provenance

Built during the Hermes Agent Plugin Hackathon (Nov 2026) from the live
Trackwell Logistics launch: 12 vetting batches, 30 carriers checked per
batch, live SAFER verification on every pick, 182 outreach emails sent
with human approval on each. The dispatcher persona, the brief format,
and the send discipline are Mack's, generalized so any small dispatch
operation can run them.

License: MIT.

#
## Support

Built in public. The build log is a six-minute podcast: https://tlcloads.com/podcast/
Send sats directly: https://tlcloads.com/podcast/#send-sats — tips/boosts only, not a freight payment, dispatch fee, or escrow.
Lightning Address: podcast@tlcloads.com
Lightning node (keysend): 0229bdcd00af49f5f8467fb16f5cd1c85c2cd50a3913744e7f17fb5d3834a167ca
The show's Podcasting 2.0 value block splits to the same node, so a boost is the tip jar.
No sponsorship, no paid tier — the software stays free.
