---
name: dispatch-briefs
description: "Run a dispatcher agent in rounds with written briefs and one output file per round. Use when operating a long-running Hermes worker: brief format, context discipline, idle-time handling, and the verification rule that files and live results must agree before anything is reported done."
---

# Dispatch briefs

Run the worker in rounds. One brief, one round, one output file. Idle
time is a bug: when the worker sits idle and a brief is queued, load
the next brief without waiting for direction. When the queue is empty,
say so loudly instead of staying silent.

## The brief

Write the brief to a file before starting the worker. Give the worker
the file path as its starting instruction. One round of work, numbered
jobs, exact file paths to read and write. Name the exact output file
path so the result can be checked later.

Every brief carries:

- The mission in one line, and what "done" means for this round.
- The hard rules: drafts only, never contact anyone without the human
  approving the exact words, never sign, spend, or promise a rate or
  load, every load needs co-founder approval, agency not broker.
- The current state: send-log count, what is already contacted, what
  is excluded.
- The job: what to hunt, verify, or draft, with the exclusion lists
  attached.
- The output file path and the report format: what changed, what is
  verified, what is left.

## Session discipline

- Verify the brief file path exists before launching. A wrong path
  launches an empty session.
- List sessions after every launch and confirm the expected session
  name appears. Treat a launcher success message as unproven until the
  session list confirms it.
- Never queue a follow-up message while the worker is compacting
  context or while a message is already queued. A queued message is
  undelivered until the worker acts on it.
- Read the context percentage before assigning new work. Start a fresh
  session at the third compression or when work starts to slip.
- Check the model endpoint again after a restart, and after the laptop
  wakes from sleep — a session can survive while its tunnel does not.

## Verify before reporting done

- Read the output files the worker claims to have written before
  reporting the round complete.
- Recheck each pick live in the registry yourself before presenting
  it. Quote the status verbatim from the record's data field; never
  trust a matching word in a page legend or a worker recap.
- Match the contact name to the record officer before addressing
  outreach to that contact. Hold the pick when the names differ.
- Report the round as done only after the files and the live result
  both agree.

## The queue

Keep an explicit queue of briefs beside the output files so the next
round is ready before the current round ends. First file wins,
alphabetical order. Delete the queue file after a verified launch.
