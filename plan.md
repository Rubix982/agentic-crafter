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

2026-12-29: a fifth brain, memory-brain/ (32 cards: CPU and RAM, GPU memory,
agent memory, low-level code; R-194 to R-197), built at the user's request;
tested once on answers (E-082): 32 of 32 frozen specifics with it against
28 of 32 without, no errors either way, 2.3x the cost ($1.70 billed). No
live card (CARD.md); the user chooses the next thread.

Resume points (threads.md):
- Waiting on the user: T-028, whether to ship the keep-behaviour line for
  refactoring (its miss was inside the noise, so the test says nothing).
- Active: T-006 (other brains).
- Open: T-016, before-and-after examples on each coding card (the user: nice
  to do; writing is free, testing about $5).
- Parked: T-003 (needs the user's own checklist for the clinic brief).
- Settled by the user on 2026-12-29: T-004 answered (engineers would use the
  write-up), T-014 answered (in use, pays off), T-038 dropped (not needed).
- Still blocked: E-022 (needs the user's design points).
- Before any judged comparison, size it with experiments/noise/noise.py and
  size caps from a pilot reply; prefer counts graded against a frozen key,
  and get questions or grading from someone other than the card author
  where possible (E-082's limit).
