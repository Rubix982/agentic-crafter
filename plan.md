# Project: agentic-crafter

_Last updated: 2026-11-28 (session closed)_

## Objective

Turn the software-engineering books in `~/code/books` into an asset (skills,
cards, reviewers) that measurably changes the code and designs agents produce —
starting by measuring whether it does at all.

## Current Phase

Phase 4: grow and harden the brain. As of 2026-11-28 it has 327 cards from
13 books and 48 public web sources, lives at `system-design-brain/` at the
top of the public repo https://github.com/Rubix982/agentic-crafter, and works
without the books: check results ship in `verified.tsv`, source URLs in
`source-urls.tsv`. The user builds and maintains it; books and saved web
pages stay local and are never published.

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

Session closed 2026-11-28 (second close). State: two brains, system-design
(327 cards) and coding-styles (13 cards, 39 quotes); change-cost benchmark
built with two tasks (pricing, sync) and two pilots run ($3.50 and $11.19,
both approved by the user). Both pilots hit a ceiling: every run correct, and
on sync every run's own tests caught all 20 seeded bugs.

Resume points:
- Next proposed: a third benchmark task that combines a library the code
  calls directly (tests must patch it), time and clocks (TTL cache), and a
  multi-step flow with partial failure; dry-run first, then a pilot with the
  user's approval (T-014, T-017).
- Then: project style profile plus review pass (T-015); before/after
  examples on cards (T-016).
- Still open: E-022 blind test (needs the user's design points); T-011 to
  T-013; T-003 to T-007.
- After adding system-design cards, rerun the audit with the record path; after
  adding coding-styles cards, run agents/researcher/findings/cite-audit/style_audit.py
  coding-styles-brain/verified.tsv.
