---
name: crafter
description: One entry point to every brain in this project (system design, coding styles, company and product, diagrams, memory, writing). Use when a task touches several areas at once, for example building a product end to end (what to build, how to architect it, how to write and test the code, how to find customers), or when it is not clear which brain applies; and to cut a full system design for a product down to what a small team should build first (the round trip below). Searches all brains together and reports the best cards from each, then shows any card from the brain that owns it, with its checked quotes.
---

# Crafter

One lookup across all brains. Each brain keeps its own cards, rules and checked quotes; this skill only finds and opens them.

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables (E-049).
- `brains`: each brain, how many cards it has, what it covers.
- `search TEXT...`: the top cards in each brain for the task, ranked within each brain so the large system-design brain does not drown the small ones. A question that mixes several concerns is also searched clause by clause.
- `show ID...`: the full card from the brain that owns it, with its `checked:` lines.

## Workflow

1. Run `search` with the whole task as you would describe it.
2. **For the system-design brain, do not rely on search alone.** In a check fixed before running (E-034), search found the expected card from the two small brains every time, but missed the expected system-design card in two of three mixed questions, because the question's words differed from the cards' ("customer's data separate" against "tenant isolation", "retry" against "retries"). Either rephrase each clause in that brain's vocabulary (tenant, isolation, retries, idempotent, quota) and search again, or read its index, as that brain's own skill requires for design work.
3. `show` the cards that bear on the task, then follow the owning brain's own workflow and limits (its SKILL.md): in all three brains the cards are for checking an answer written from the user's situation, not for writing it: in blind tests, answers written from the cards with citations or schools in the body were judged worse than plain answers in each brain, and answers written first and then checked against the cards were judged level with or better than them (E-036, E-046, E-047, E-050). Coding cards' tune lines check a direction the user named.
4. Put the sources of the points the cards changed in one closing line; do not name the brains or the cards in the answer.

## Round trip: from a full design to a first release

When a product or company case has a full system design (or is about to get one) and a small team will build it, pass it through the brains twice. Each step reads the previous one's handoff, consults its own brain, and hands the next step at most 300 words in that brain's terms.
1. **Forward.** System design → **coding** (per module: boundaries, parsing at the edge, errors, effects, tests; hand on build effort, risk and what is hard to undo per capability) → **company** (what is unproven, testing demand first, what not to build, first customers, team, money, pricing, competition, top risks; a verdict to build, buy, do by hand or drop for each capability).
2. **Backward.** Company → **coding** (the verdict as constraints: stage, team, what is in and out of the first release, where failure would be fatal; rigour there, "build for now" elsewhere) → **system design** (keep each decision with the failure it prevents; defer the rest with its card's "skip when" line or a named company reason; leave disagreements to the user).
3. Log the points no card covers; they are candidates for new cards.
4. If the output carries a diagram, draw it with the software-diagrams skill (context diagram first, caption first, every arrow labelled, checked with its check.py and rendered to look at); and open the written design gently, with what the product is and for whom before the details. The user, rating blind, scored designs presented this way above the same text without, on both designs: diagrams 10 and 10 against 5 and 6, the opening 8 and 10 against 5 and 5 (E-073). Write what is deferred and the decisions that prevent failures as short paragraphs (what is at stake, what goes wrong, then the decision), not compressed lists; the same reader scored this 9 and 9 against 6 and 6 for following the reasons, at about two thirds more words in those parts (E-081).

In a blind test (E-060: two companies, Opus and Sonnet judges, both orders), first releases written this way beat a plain "cut this to a first release for a small team" in 8 of 8 judgments (+1.06 out of 10), mostly by aiming the first work at what is unproven. A plain session told the judges' criteria did no better: the round trip still won 8 of 8 (+1.00, E-061), so the gain is not just knowing what to aim for. Those judges were all Claude models. A person judging the same designs blind (E-067) split: the round trip won both comparisons for one company and lost both for the other, where the person preferred the plain designs as easier to read (2 of 4). In a single session, read the three indexes once (or have them in the prompt) and call `show` at most twice per brain, several IDs each; sessions that looked cards up one at a time ran out of budget before answering.

## Limits

- Six brains as of 2026-12-31: system design (433 cards), coding styles (38), company (55), diagrams (6), memory and speed (32: CPU and RAM, GPU, agent memory, low-level code), writing for a reader (22: writing guides, and how classic papers and math books explain hard problems), plus the software-diagrams skill that draws, checks and renders diagrams by the diagrams brain's cards; `search` prints each brain's current count. The map of planned branches is BRANCHES.md in the repository.
- Search is word-based; it does not know synonyms or word forms (thread T-018).
