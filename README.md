# System-design brain

A [Claude Code](https://claude.com/claude-code) skill that checks design thinking against software-architecture books and public engineering sources. It holds 327 cards. Each card is one question worth asking about a design, for example *"If a request times out and is sent again, can it charge the customer twice?"*, with:

- what the answer drives (which parts of the design change),
- if → then branches,
- when the question can be skipped,
- a real failure story where the source has one,
- the source, with a page number or section, and a quote of at most 20 words that has been checked against that page.

The skill does not write the design. Claude brainstorms its own design points first, then uses the cards to confirm, sharpen or change them, and lists the questions it skipped on purpose.

## Install

```sh
git clone https://github.com/Rubix982/agentic-crafter
cp -R agentic-crafter/system-design-brain ~/.claude/skills/system-design-brain
```

Needs `python3`. The `page` command also needs `pdftotext` (poppler) and the source documents, which are not in this repository (see below).

## Use

In Claude Code, ask a design question ("how should I architect…", "review this design…"). The skill loads by itself, or type `/system-design-brain`.

The command-line tool works on its own too:

```sh
B=~/.claude/skills/system-design-brain/lookup.py
python3 $B index                                   # one line per card: id | question
python3 $B search per-tenant limits on shared GPUs # top 20 cards for a design point (pass the whole point)
python3 $B show gpu.overload-admission             # the full card
python3 $B page ddia 311                           # the cited book page
python3 $B page gpu-mooncake 12                    # a saved web source, by page or section words
```

## What the cards cover

| Cards | Source |
|---|---|
| sre 61 | *The Site Reliability Workbook* (Google) |
| ddia 34 | Kleppmann, *Designing Data-Intensive Applications* |
| sdi 31 | Xu, *System Design Interview* |
| ddd 27 | Evans, *Domain-Driven Design* |
| bsrs 22 | Adkins et al., *Building Secure and Reliable Systems* |
| releaseit 15 | Nygard, *Release It!* |
| cleanarch 14 | Martin, *Clean Architecture* |
| microservices 11, accelerate 11, mmm 5 | Hunter, *Advanced Microservices*; Forsgren, Humble & Kim, *Accelerate*; Brooks, *The Mythical Man-Month* (1975) |
| pragprog 10, goos 5 | Hunt & Thomas, *The Pragmatic Programmer*; Freeman & Pryce, *Growing Object-Oriented Software, Guided by Tests* |
| saas 7, localfirst 6 | AWS and Azure multi-tenant SaaS guidance; Kleppmann et al., "Local-First Software" (2019) |
| bl 8, aip 5, dora 3 | AWS Builders' Library; Google API Improvement Proposals; DORA 2024 report |
| llm 7, applied 8, genai 5 | OWASP Top 10 for LLM Applications (2025) and Anthropic's agents article; "What We've Learned From A Year of Building with LLMs" (2024); Huyen, "Building A Generative AI Platform" (2024) |
| azai 7, awsai 8 | Azure Architecture Center AI guidance (2026); AWS Well-Architected Generative AI Lens (2025) |
| ir 5 | Manning, Raghavan & Schütze, *Introduction to Information Retrieval*, ch. 8; Joachims et al. (2005) on clicks; Thomas et al. (2024) on model-written relevance labels |
| gpu 12 | Mooncake (Kimi's serving system), DeepSeek's V3/R1 inference overview, Orca, vLLM, and two model providers' docs on rate limits, prompt caching and batch processing |

Each file in `system-design-brain/cards/` lists its sources, with URLs and fetch dates for the web ones.

## What is not in this repository

The books and the downloaded web documents. They are copyrighted by their owners and kept locally for reference only. The cards quote at most 20 words from each.

Without them, `index`, `search` and `show` work, and `page` does not. To use `page`:
- put the book PDFs under `~/code/books` (or set `SD_BOOKS_DIR`), with the file names listed in `BOOKS` in `lookup.py`;
- save the web documents into `system-design-brain/sources/` under the file names listed in `WEB` in `lookup.py`.

## How it was checked

- **Quotes.** An audit script opens the cited page or section for every card and looks for the quote. Latest run: 324 on the cited page, 2 starting there and running onto the next page, 1 confirmed by eye (a pull-quote that both PDF extractions scramble).
- **On designs.** On two brainstorms ([`experiments/brainstorm/`](experiments/brainstorm/)), 35 of 41 design points found a card, 22 were sharpened, 1 decision changed, and the index added 11 points. On three AI-service designs (given in conversation, tallied in [`agents/shared/findings.md`](agents/shared/findings.md) under E-020), 41 of 57 points were sharpened, 2 changed, and 9 were added. Reruns after the AI and GPU cards were added ([`experiments/ai-rerun/`](experiments/ai-rerun/)): an enterprise-search design gained 13 points, and of the 3 gaps it had admitted, 2 are now covered and 1 partly; a ChatGPT-at-scale answer had 1 claim corrected, 4 sharpened, 4 added.
- **Search** ([`experiments/retrieval-test/`](experiments/retrieval-test/)). At 327 cards, searching with a whole design point puts 39% of the right cards from the original test set in the top 20, and 69% of the right cards from the 45 newest. That is under half for the older cards, so the skill reads the full index first and uses search as a check.

- **Earlier tests** of whether the cards help at all, including one where they did not beat noise, are listed in [`experiments/README.md`](experiments/README.md).

**Limits.** In the design tests, Claude wrote the design points, wrote the cards and judged the matches, so they are not blind. A blind test, with design points written by a person, is set up and waiting for input. Cards cover chosen chapters, not whole books, so silence is not evidence. The vendor sources (AWS, Azure, model providers) describe their own services and lean toward them.

## Repository layout

- `system-design-brain/`: the skill (`SKILL.md`, `lookup.py`, `cards/`).
- [`experiments/`](experiments/): every test of the brain, with its question, result and ticket ([index](experiments/README.md)).
- `agents/`: the records behind it. Tickets per role, `agents/shared/findings.md` (what each research step found, with numbers), `agents/shared/decisions.md`, and the citation audit (`agents/researcher/findings/cite-audit/`).
- `CARD.md`, `threads.md`, `plan.md`, `CHANGELOG.md`: the working protocol. One question open at a time, with both outcomes written down before the work.

Older records refer to `agents/engineer/workspace/` for the skill and the experiments; they moved to the top level on 2026-11-28 (tickets E-026, E-027).

Built with Claude Code.
