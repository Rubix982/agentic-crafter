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

2027-01-01 (session of 2026-12-31 to 2027-01-01, closed at the user's request): a sixth brain, writing-brain/
(23 cards: 14 from writing guides, 9 from classic papers and math books; 127 quotes, all exact character for
character; 28 reference passages cut by code, 11 published with their licences; check.py calibrated on the sources'
own bad examples). Tested blind by the user twice: drafting with the brain lost 0 to 7 (E-087), so it is now a
reference for revising a named problem and for what sources say; one story instruction won 8 to 0 (E-088) and is the
standing rule for explanations (writing-brain SKILL.md step 1, project memory). tools/check.py runs every check
before each commit (E-089; `--install` once per clone, `--fix` for stated counts). No live card (CARD.md); the user
chooses the next thread.

Resume points (threads.md):
- Parked: T-051 (distributed systems at the seams between teams; the user will come back with what the suggestion
  meant; it will take time).
- Active: T-006 (other brains; needs a subject from the user).
- Answered this session: T-050 (writing brain), T-052 (one check command), T-053 (quote policy restated), T-054
  (explanations as a story). Dropped: T-003 (the user saw no value in it).
- Still blocked: E-022 (needs the user's design points).
- Before any judged comparison: the user is the judge of readability (E-074, E-087, E-088); use experiments/
  blindpair.py (side-by-side page, seeded order, pilot first, a frozen rule); take topics from outside the
  cards (E-087's Stack Exchange rule) and size the claim to the number of pairs.
- Writing for the user: tell explanations as a story (why it matters and what is unknown first, a turn, an end),
  few symbols and worked numbers; the worked numbers did not fall under the instruction (E-088), so watch them.
