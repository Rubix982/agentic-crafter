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

None this session. Resume points: E-022 (blind test, needs the user's
points); T-012 (cost of the `show` bug); T-013 (reword the two cards search
finds worst); T-011 (fetch command); T-003 to T-007. After adding cards,
rerun `agents/researcher/findings/cite-audit/audit.py <cache>
system-design-brain/verified.tsv`. Pending user decision: the first three
commits still contain the old absolute home paths in git history; removing
them needs a history rewrite and force push.
