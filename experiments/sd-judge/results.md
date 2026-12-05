# E-047 · Results (run 2026-12-05)

**Run.** Stage 1: 36 answers (plain A $1.26, placebo P $1.57, brain B $6.88) and 24 judgments of (A, P, B) ($1.20). Stage 1 gave B − A = −2.46, so stage 2 ran: 12 answers under the revised workflow C ($7.16) and 24 judgments of (A, P, C) ($1.22). All 48 answers and 48 judgments succeeded. $19.29 in all. Design and predictions in `design.md`, frozen in `frozen.sha256` and pushed (098e63a) before any call; the frozen hashes were checked again before shipping.

**Judgments** (`runs/judge-B`, `runs/judge-C`):

| | mean score | picked best | below plain |
|---|---|---|---|
| judgments of (A, P, B): A, plain | 8.46 | 16 of 24 | |
| P, placebo | 8.04 | 7 of 24 | |
| **B, brain, current workflow** | **6.00** | **1 of 24** | **23 of 24** |
| judgments of (A, P, C): A, plain | 7.62 | 1 of 24 | |
| P, placebo | 7.21 | 2 of 24 | |
| **C, brain, revised workflow** | **8.58** | **21 of 24** | **1 of 24** |

Per brief, mean of four judgments. B − A: clinic −1.5, drop −2.75, fleet −2.75, waitlist −2.0, food bank −3.25, notifications −2.5. C − A: +1.25, +1.25, +0.75, +0.75, +0.75, +1.0.

**Citations and length** (`score.py`, mean per answer over 12): page citations B 11.75, C 2.58, A and P 0; the brain's books named B 7.2, C 4.7, A and P 0; words A 659, P 722, B 776, C 759. Every B and C answer cites a page or names one of the brain's books; no C answer mentions the brain or its cards. (The script's "name brain/cards" column also counts "card on file" and payment cards, so it is not used.)

**Predictions.**
1. Crowd-out: B − A = −2.46, at or below −1.0, so the brain **crowds out answers** as the company brain did (E-036: −2.87).
2. Revision: C − A = +0.96, above −0.5, so the gap is **closed**; (C − A) − (B − A) = 3.42, so the revision is **credited**.
3. Still using the cards: 12 of 12 C answers cite a page or name a brain book (bar: 10).

The ship rule is met: system-design-brain/SKILL.md now carries the revised Workflow and Output.

**From the judge's reasons.** B lost when plain answers spent their words on the team's own hard cases (late cancellations charged like no-shows, a verifiable draw seed, an OBD odometer for payroll, the SIS export's timing). C won by adding checked specifics to the same core design: time off in the same overlap rule as appointments, why "check, then save" fails, Stripe's live rate limits and SMS-pumping fraud on drop day, duplicate-safe sequence numbers for offline positions, an outbox so no event is lost or sent for a rolled-back order, opt-outs checked at send time.

**Plain sentence.** On six design briefs, a blind judge scored the system-design brain's answers 2.5 points below plain answers out of 10 when they cited their sources in the body, and 1.0 point above plain answers, picked best in 21 of 24 comparisons, when the design was written first and then checked against the cards with sources in one closing line.

**Limits.**
- One judge model, of the answerers' family, which sees each answer next to two others: plain scored 8.46 beside B and 7.62 beside C, so compare only within a judgment set.
- C answers are about 15% longer than plain (759 against 659 words); B was as long as C and lost, so length alone does not explain C's lead, but it may add to it.
- The briefs (2026-11-27), the revised workflow and the design are by the card author; the revision copies E-046's, which was fitted to the company judge's complaints, not to this judge.
- Six briefs, none involving a language model, so the brain's LLM cards were not exercised; 600-word answers, where real use has no cap and runs over several turns.
- Every brain answer (24 of 24) and one plain answer record shell commands the CLI denied: 88 in all (B 39, C 48, A 1), mostly `cd` or a shell variable set before `python3`, which the allowed pattern `Bash(python3:*)` does not match. The sessions then ran `python3` directly and every answer was produced. It affected B and C alike, and the company test's brain conditions the same way (B 36, C 32, B2 35 across two samples). Seven saved logs had the home folder in denied paths (the session's own saved tool output); it was replaced by `~` after the run, and nothing else in the logs was changed.
