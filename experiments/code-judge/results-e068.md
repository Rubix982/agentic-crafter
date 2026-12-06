# E-068 · Results (run 2026-12-06)

**Run.** 12 answers under D (`skill-d.md`, $2.55) and 24 judgments of (A, P, D) against E-050's saved A and P answers ($1.79); all succeeded, no verdict unparsed. $4.34 in all. Design, `skill-d.md`, `run.py` and `judge.py` were hashed in `frozen-e068.sha256` and pushed (8921d4e) before any call; the hashes were checked again before writing this.

| over 24 judgments | mean score | picked best |
|---|---|---|
| A, plain | 8.21 | 12 of 24 |
| P, placebo | 7.08 | 3 of 24 |
| **D, revised workflow + keep-behaviour line** | **8.08** | **9 of 24** |

D − A per request (mean of four judgments), with E-050's C − A beside it:

| request | C − A | D − A |
|---|---|---|
| t1-functional | −2.75 | **+0.75** |
| t2-review | −0.75 | −1.00 |
| t3-split | +1.25 | +0.50 |
| t4-test | +0.25 | +1.00 |
| t5-ai-code | +0.25 | −1.25 |
| t6-simplify | −0.25 | −0.75 |
| other five | +0.15 | −0.30 |
| all six | −0.33 | −0.12 |

**Predictions.**
1. Refactoring request: D − A = +0.75 on t1, above −0.5, so the line **closes the refactoring gap**. D was picked best in 3 of t1's 4 judgments, and every judge's reason names behaviour kept and the bugs listed separately.
2. Other five: D − A = −0.30, below the −0.25 bar, so by the frozen rule the line **costs elsewhere**.
3. Overall: −0.12 against C's −0.33.
4. Behaviour kept, counted by hand: **2 of 2** D answers keep `monthly_summary(orders, customers, month)`, its returned dict, the `o['total']` write-back and the print, and list the year and float-money bugs as separate changes. Both also keep first-match on duplicate customer ids and identical float sums. C: **0 of 2** (both return a NamedTuple; one also moves money to Decimal).

**What ships.** Prediction 2 failed, so under the frozen rule the line does not go into the Workflow in coding-styles-brain/SKILL.md; the result goes into its Limits.

**The bar sat inside the noise** (a finding about the design, made after the run). Grouping the judgments by request and sample gives 10 groups for the other five requests. The standard error of the other-five mean is 0.37 for D and 0.41 for C, and 0.55 on the D − C difference of −0.45. A −0.25 bar cannot be told apart from zero at this size; seeing a 0.25 drop would take roughly 18 samples per request. The judges' reasons for D's lower scores on t2, t5 and t6 name idempotency-key reuse, the order of fixes, a long preamble and closing citations ("page numbers look made up"), the same faults E-050 found under C; none names behaviour kept or a bug listed separately. That is a reading after the fact, not a test.

**Plain sentence.** Told that a refactor keeps what callers see and lists bugs separately, the coding brain's two answers to "make this more functional" both kept the function's behaviour (before, neither did), and a blind judge moved from preferring plain answers by 2.75 points to preferring these by 0.75. On the other five requests the answers scored 0.3 below plain, a drop this test is too small to tell from chance.

**Limits.**
- The line was written by the card author after reading E-050's t1 answers, and t1 is the request it targets.
- One judge model, of the answerers' family; two samples per request; the judge reads the code but does not run it.
