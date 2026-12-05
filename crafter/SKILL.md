---
name: crafter
description: One entry point to every brain in this project (system design, coding styles, company and product). Use when a task touches several areas at once, for example building a product end to end (what to build, how to architect it, how to write and test the code, how to find customers), or when it is not clear which brain applies. Searches all brains together and reports the best cards from each, then shows any card from the brain that owns it, with its checked quotes.
---

# Crafter

One lookup across all brains. Each brain keeps its own cards, rules and checked quotes; this skill only finds and opens them.

Tool: `python3 <this skill's folder>/lookup.py`
- `brains`: each brain, how many cards it has, what it covers.
- `search TEXT...`: the top cards in each brain for the task, ranked within each brain so the large system-design brain does not drown the small ones. A question that mixes several concerns is also searched clause by clause.
- `show ID...`: the full card from the brain that owns it, with its `checked:` lines.

## Workflow

1. Run `search` with the whole task as you would describe it.
2. **For the system-design brain, do not rely on search alone.** In a check fixed before running (E-034), search found the expected card from the two small brains every time, but missed the expected system-design card in two of three mixed questions, because the question's words differed from the cards' ("customer's data separate" against "tenant isolation", "retry" against "retries"). Either rephrase each clause in that brain's vocabulary (tenant, isolation, retries, idempotent, quota) and search again, or read its index, as that brain's own skill requires for design work.
3. `show` the cards that bear on the task, then follow the owning brain's own workflow and limits (its SKILL.md): coding cards give schools and tune lines; company cards are for checking an answer written from the founder's situation, not for writing it (answers written from the cards were judged worse, E-036/E-046); system-design cards ask you to brainstorm first.
4. Say which brain each point came from.

## Limits

- Three brains as of 2026-12-05: system design (430 cards), coding styles (38), company (53); `search` prints each brain's current count. The map of planned branches is BRANCHES.md in the repository.
- Search is word-based; it does not know synonyms or word forms (thread T-018).
