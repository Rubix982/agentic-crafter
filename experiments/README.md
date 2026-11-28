# Experiments

Each folder is one test of whether, or how well, the system-design brain helps. Tickets are in [`agents/engineer/tickets.md`](../agents/engineer/tickets.md), results with numbers in [`agents/shared/findings.md`](../agents/shared/findings.md), and the question each test was set up to answer, with both outcomes written down in advance, in [`CARD.md`](../CARD.md).

In order of when they were run:

| Folder | Tickets | Question | Result |
|---|---|---|---|
| [`greenfield-cue-test/`](greenfield-cue-test/) | E-001 to E-004 (Card 1) | Does giving Claude a list of design questions, or the cards, improve one-shot design answers? 6 briefs × 3 conditions × 2 samples, graded blind against rubrics written beforehand. | Not beyond noise. Weighted rubric recall 0.816 with no help, 0.824 with the list, 0.848 with list and cards; two runs of the same prompt differ by 0.069 on average. |
| [`framed-chat-test/`](framed-chat-test/) | E-005 to E-012 (Card 2) | When the user opens with their own plan, does Claude still ask whether an existing product would do? | Stopped early on token cost, so it is a pilot reading, graded inline: 0 of 8 first replies asked, against 4 of 4 one-shot answers. Giving Claude the question ledger did not bring it back. `analyze.py` needs a key file that the stopped run never produced, so it cannot be rerun. |
| [`crowdout/`](crowdout/) | E-013 (Card 3) | Does the question list push "build or buy" out of answers? Reuses the two folders above. | No. All 30 one-shot answers named something to buy, and earlier with the list (7–8% into the answer against 14%). The user's framing is what removes it. |
| [`xu-rubric/`](xu-rubric/) | E-014 (Card 4) | Scored against a checklist the model did not write (Xu, *System Design Interview*, ch. 10). | Answers with no help covered 0.75 of Xu's 16 points. Every point they missed but one had already been marked down by the model-written rubric, so it found no hidden weak spot. One brief only. |
| [`handout/`](handout/) | E-015 (Card 5) | Can a write-up for engineers, built from the cards, be trusted to cite correctly? | 120 of 120 cited sources matched the verified index. Whether engineers would use it needs people to read it. |
| [`brainstorm/`](brainstorm/) | E-016 | Brainstorm two designs first, then look each point up in the books. | 35 of 41 points found a source, 22 were sharpened, 1 decision changed, and the books added 11 points. |
| [`retrieval-test/`](retrieval-test/) | E-018, E-019, E-024, E-025 | Does `search` find the right cards as the brain grows? Gold sets were written and hashed before each run. | At 327 cards, whole-point queries put 39% of the original test links and 69% of links to the 45 newest cards in the top 20. Whole points beat three keywords (43% against 24% at 282 cards). |
| [`ai-rerun/`](ai-rerun/) | E-021, E-023 | Re-check two earlier answers (an enterprise-search design and a ChatGPT-at-scale answer) after the AI and GPU cards were added. | Enterprise search gained 13 points, with 0 decisions changed. ChatGPT: 1 claim corrected, 4 sharpened, 4 added. Not blind: Claude wrote the answers, the cards and the marks. |
| [`coding-recall/`](coding-recall/) | E-029, R-037, R-038 | How accurately does Claude already know what coding-style books say, before any cards exist? Claims written from memory and frozen by hash, then checked. | SICP, Clean Code, Refactoring: 34 of 36 accurate, 0 invented. Six functional sources: 14 of 16 accurate, 2 partly, 0 invented. Five simplicity essays: 15 of 15. So the coding-styles brain centres on disagreements and less-known points. |

Scripts that only read saved data were rerun after the move here on 2026-11-28 and gave identical output: `crowdout.py`, `xu.py`, `greenfield-cue-test/analyze.py`, `retrieval-test/rtest3.py`. Scripts that call a model were not rerun.

The folders moved here from `agents/engineer/workspace/` on 2026-11-28 (E-027). Notes inside them, and older tickets and findings, still give the old paths.

On 2026-11-28 the absolute path of the author's checkout (`/Users/<name>/code/agentic-crafter/`) was removed from 67 saved files, mostly the prompts sent to the model, leaving repo-relative paths. Nothing else in those files changed, and no file covered by a `.sha256` manifest contained the path. Two entries in `framed-chat-test/frozen-before-runs.sha256` (`blind.py`, `build_chats.py`) fail their original hash because both were amended before the runs; the manifest records the amended hashes on its "amended" lines.
