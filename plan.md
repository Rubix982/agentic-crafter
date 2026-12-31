# Project: agentic-crafter

_Last updated: 2026-12-29_

## Objective

Turn the software-engineering books in `~/code/books` into an asset (skills,
cards, reviewers) that measurably changes the code and designs agents produce —
starting by measuring whether it does at all.

## Current Phase

Phase 5: test the brains on real readers and keep what survives. As of
2026-12-06 there are four brains (system design 433 cards, coding styles 38,
company 55, diagrams 6), the crafter router with the round trip, and the
software-diagrams skill, all in the public repo
https://github.com/Rubix982/agentic-crafter. Books, saved web pages and
company-specific material stay local and are never published.

## Active Tickets

| ID | Agent | Title | Status |
| -- | ----- | ----- | ------ |
| —  | —     | none open | — |

## Blocked

| ID | Blocked By |
| -- | ---------- |
| E-022 | The user's 10-15 design points for an AI system of their choice (Card 26, parked) |

## Completed 2026-11-28

- R-017 to R-025: DDD finish, Accelerate, Advanced Microservices, cite audit, multi-tenant SaaS, local-first, Builders' Library, OWASP LLM + Anthropic agents, DORA 2024, Google AIPs
- R-026 to R-029: enterprise AI sources (applied-llms, Huyen, Azure AI, AWS Generative AI Lens)
- R-030: search ranking evaluation; R-031 to R-034: GPU serving, provider limits, batching
- E-018, E-019, E-024, E-025: search tests; search now returns 20
- E-020, E-021, E-023: the brain on AI-service designs and reruns
- E-026 to E-028: skill and experiments at the repo top level, README, works without books, `show` bug fixed

## Next Orchestrator Action

2026-12-31: a sixth brain, writing-brain/ (14 cards on writing for a reader,
from seven open sources; R-198, T-050), built at the user's request, then 8 cards from classic papers and math books that explain hard problems simply (R-199; 118 quotes, all exact character for character), Turing and Watson and Crick from the user's copies (R-200), 28 reference passages cut by code, 11 published (E-085), check.py calibrated on the sources' bad examples (E-086: two checks warn, one notes, two dropped), a blind test the user judged (E-087: plain preferred in 7 of 8 pairs, the brain in 0, so the brain is now a reference, not a drafting recipe), and a second (E-088, 2027-01-01: one story instruction preferred in 8 of 8, now the standing rule). tools/check.py runs every check before each commit (E-089; replay: it would have stopped two past slips and found three stale counts); recall
19 of 20 right before reading, so the cards add the sources' disagreements
and limits. Not yet tested on what Claude writes. No live card (CARD.md);
the user chooses the next thread.

Resume points (threads.md):
- Active: T-006 (other brains); T-050 (writing brain: batch 1 built; next
  a test of whether it changes Claude's writing, or the six code checks).
- Parked 2026-12-31: T-051 (distributed systems at the seams between teams;
  the user is asking what the suggestion meant). Open: T-052 (one check
  command for every brain).
- Answered 2026-12-29: T-016 (28 runnable examples for the coding cards,
  E-083; shown to Claude they made no visible difference to its code, E-084;
  they stay for human readers). T-028 shipped.
- Parked: T-003 (needs the user's own checklist for the clinic brief).
- Settled by the user on 2026-12-29: T-004 answered (engineers would use the
  write-up), T-014 answered (in use, pays off), T-038 dropped (not needed).
- Still blocked: E-022 (needs the user's design points).
- Before any judged comparison, size it with experiments/noise/noise.py and
  size caps from a pilot reply; prefer counts graded against a frozen key,
  and get questions or grading from someone other than the card author
  where possible (E-082's limit).
