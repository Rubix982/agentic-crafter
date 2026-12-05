# E-046 · Does a revised workflow close the quality gap? (T-020)

**Why.** In E-036 a blind judge scored answers that followed the company brain's workflow 5.71 of 10 against 8.58 for plain answers (placebo 7.38), lowest in 22 of 24 judgments, while the same answers carried about 3.3 of 4 card-only points against about 1 for plain. The judge's reasons said citations and case stories took the place of advice specific to the founder. If that is a property of how the cards are used, a different workflow should fix it; if it comes from carrying the cards' content at all, it should not.

**Conditions.** Both new conditions use B's prompt word for word (`run.py`), the same six briefs, Opus 5.5, `claude -p --bare`, 400-word cap; only the skill file appended to the system prompt differs.
- **C, revised workflow** (`skill-c.md`): today's company-brain SKILL.md with its Workflow replaced by: answer from the founder's situation first; then check that answer against the cards; change it only where a card changes what to do, in your own words; keep books and cases out of the body unless one is the reason for a recommendation; one closing line of sources; never mention the brain. The E-036 warning in Limits is removed.
- **B2, old workflow, today's cards** (`skill-b2.md`): today's SKILL.md with only the E-036 warning removed, so the workflow is the one E-036 tested, over 53 cards instead of the 13 E-036 had. It controls for the card growth since E-036 and for any change in the model or the CLI between 2026-12-04 and today.
- **A, plain, and P, placebo:** the 12 + 12 answers saved by E-035 and E-036 (`runs/A`, `runs/A-s2`, `runs/P`, `runs/P-s2`), not regenerated.

Two samples of C and B2 (24 answers, cap $0.75 each). Judging: `judge.py --conds A,P,C` and `--conds A,P,B2`, each 6 briefs × 2 samples × 2 orders = 24 judgments (48 in all, cap $0.25 each). The judge prompt is byte for byte the one frozen in `frozen-e036.sha256` (checked against git HEAD before this file was written), and the seeded order puts C and B2 in exactly the positions B had in each of E-036's 24 judgments (checked: 24 of 24). Expected cost about $6.50; the run stops if the running total passes $12.

**Predictions, fixed before any call.**
1. **Quality.** Over the 24 (A, P, C) judgments: the gap is **closed** if C's mean score is no more than 0.5 below A's; **narrowed** if C − A is above −1.87 (at least 1.0 better than E-036's B − A of −2.87) but below −0.5; **not narrowed** otherwise.
2. **Delivery.** Kept if C's mean regex card-only points (`score.py`, unchanged) over its 12 answers exceed both A's (1.00) and P's (1.08) means over their 12 saved answers by at least 1.0.
3. **Attribution.** The workflow change is credited with the result if (C − A) exceeds (B2 − A, from the (A, P, B2) judgments) by at least 1.0. If B2 − A is itself −0.5 or better, the gap closed without the workflow, and the workflow is not credited.

**What ships.** If prediction 1 is closed or narrowed and C − A is at least as good as B2 − A, the revised workflow replaces the old one in company-brain/SKILL.md, and the Limits warning is replaced by this result. Otherwise the SKILL.md workflow stays, the warning stays, and the result is recorded.

**Limits.**
- One judge model, of the same family as the answerers, which cannot check cases dated after its training cutoff (June 2026).
- A judge scores each answer next to the other two; C and B2 are compared with A only within their own judgments, against the same saved A and P answers.
- A and P were generated on 2026-12-04, C and B2 today (Claude Code 2.1.336); B2 is the control for that.
- The revised workflow was written by the same author as the cards, the briefs, the rubric and this design, after reading E-036's judge reasons, so it is fitted to this judge's complaints. A pass here shows the workflow satisfies this judge on these briefs, not that founders get better advice.
- Twelve brief-samples per condition.
