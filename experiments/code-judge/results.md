# E-050 · Results (run 2026-12-05)

**Run.** Stage 1: 36 answers (A $1.08, P $1.14, B $2.47) and 24 judgments of (A, P, B) ($1.71). Stage 1 gave B − A = −2.08, so stage 2 ran: 12 answers under C ($2.56) and 24 judgments of (A, P, C) ($1.67). All succeeded. $10.64 in all. Design and predictions in `design.md`, frozen in `frozen.sha256` and pushed (38a32ce) before any call; the hashes were checked again before shipping.

| | mean score | picked best | below plain |
|---|---|---|---|
| judgments of (A, P, B): A, plain | 8.62 | 20 of 24 | |
| P, placebo | 7.62 | 4 of 24 | |
| **B, brain, current workflow** | **6.54** | **0 of 24** | **23 of 24** |
| judgments of (A, P, C): A, plain | 8.04 | 14 of 24 | |
| P, placebo | 7.00 | 2 of 24 | |
| **C, brain, revised workflow** | **7.71** | **8 of 24** | **13 of 24** |

Per request, mean of four judgments. B − A: functional −2.5, review −2.5, split −2.0, test −0.75, AI code −2.0, simplify −2.75. C − A: −2.75, −0.75, +1.25, +0.25, +0.25, −0.25.

**Sources and length** (`score.py`, mean per answer over 12): brain sources named B 4.5, C 4.1, A and P 0; page or chapter citations B 2.5, C 1.6; words A 611, P 652, B 662, C 635. Every B and C answer names a brain source; no C answer mentions the brain or the cards.

**Predictions.**
1. Crowd-out: B − A = −2.08, so the brain **crowds out answers**, as the other two did.
2. Revision: C − A = −0.33, above −0.5, so the gap counts as **closed** under the frozen bar; (C − A) − (B − A) = 1.75, so the revision is **credited**.
3. Still using the cards: 12 of 12 C answers name a brain source (bar: 10).

The ship rule is met: coding-styles-brain/SKILL.md now carries the revised Workflow.

**Level, not better.** Unlike the system-design brain (+0.96), the revised coding answers stayed slightly below plain and were picked best less often (8 against 14). Most of the remaining gap is one request: asked to make a function "more functional", the revised answers changed its behaviour (a new `year` argument, a NamedTuple return, Decimal money that fails on float prices, last-wins on duplicate customer ids), and the judge preferred plain answers that kept behaviour exactly and flagged the year and float bugs as separate changes, in all four judgments. The revised workflow's first step asks what is wrong with the code; on a refactoring request that pushed fixes into the refactor. Over the other five requests C − A averages +0.15 (a reading after the fact, not a prediction).

**Refused commands (E-049).** Allowing `cd` did not stop them: B 22 and C 20 refusals in 12 answers each, nearly all `cd`, probably Claude Code's rule against leaving the working folder. Both conditions were affected alike. No saved log contains the home folder (run.py now replaces it).

**Plain sentence.** On six coding requests, a blind judge scored answers that named the school and book behind each change 2.1 points below plain answers out of 10; written first and then checked against the cards, with sources in one closing line, they scored 0.3 below plain, and lost mainly where they changed the code's behaviour during a refactor.

**Limits.**
- The requests, their code, the revised workflow and the design are by the card author; one judge model, which reads the code but does not run it.
- Six requests, two samples, 600 words with code.
