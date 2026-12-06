# E-080 · Results (run 2026-12-06)

**Run.** Eight answers under V (pilot $0.15, cap then $1.00; $0.13–0.27 each, one refused command in all) and 16 Sonnet 5.5 judgments; $2.03 in all. Design, harness and `skill-v.md` hashed in `frozen-e080.sha256` and pushed (dcfb5fb) before any call, and checked again before writing this. One verdict carried a second nested object ("notes") that the harness's parser skipped; it was read by hand (placebo 8, brain 7, plain 7; no doubt) and is counted below. Answers are local, as E-051's are.

| | C: bare claims (E-051) | S: shown runs (E-069) | **V: a check the reader can do** |
|---|---|---|---|
| Sonnet reasons doubting the brain answer | 4 of 16 | 4 of 16 | **0 of 16** |
| reasons crediting its check or example | not counted | 5 | **6** |
| brain minus plain (Sonnet) | −0.75 | −0.50 | −0.50 |
| brain answer picked best | 5 | 7 | 4 |

**Predictions.**
1. **Compliance: holds.** 8 of 8 V answers contain a reader-checkable case: asserts with their values in seven (1 to 4 each), and in the turtle answer "Check it yourself: … You should see about `(25.00,141.78) 0.0`". None says code was run, tested or timed.
2. **Doubt: reader checks avoid it.** 0 of 16 reasons doubt the V answer (bar: 1 or fewer).
3. **Credit** (no bar): 6 of 16 reasons credit the check by name: "its asserts and walk-through are concrete", "adds a worked trace and asserts", "a runnable check", "a concrete way to reproduce the bug". Sonnet also checked one claim itself ("the 'fibo(1000)' RecursionError claim is slightly off").
4. **Scores: no readable change.** −0.50, inside the 1.1 points this design can detect (E-079). The citations at the end of the brain answers are still marked down as padding in several reasons.

**What ships.** Step 7 goes into the live coding-styles-brain Workflow.

**Plain sentence.** Asked for a check the reader can do themselves instead of saying it ran the code, the coding brain put asserts or an expected output in all eight answers, and the Sonnet judge, which had doubted the brain's runs in 4 of 16 judgments whether they were claimed or shown, doubted none and credited the checks in 6.

**Limits.** Eight questions, one sample, one judge model; doubt and credit read by the card author, who knew which answer was V; the cap on detectable score differences is about 1.1 points.
