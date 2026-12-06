# E-069 · Results (run 2026-12-06)

**Run.** 8 answers under S ($2.73), 16 Opus 5.5 judgments ($1.45) and 16 Sonnet 5.5 judgments ($0.32) of (A, P, S), against E-051's saved A and P answers. $4.50 in all. Design, `skill-s.md`, `run.py` and `judge.py` were hashed in `frozen-e069.sha256` and pushed (c38f262) before any call, and checked again before writing this. Answers are local (gitignored); their hashes are in `answers-e069.sha256`.

**Deviation.** Two Sonnet verdicts (301234, both orders) did not parse, and `judge.py` does not keep the raw text. They were re-run once with the same prompt and labels by `rejudge-e069.py`, which keeps the raw text; both parsed and both picked the plain answer.

| judge | C − A (E-051) | S − A (this run) | best A / P / brain, C → S |
|---|---|---|---|
| Opus 5.5 | +0.44 (se 0.36) | +0.06 (se 0.49) | 3/2/11 → 6/1/9 |
| Sonnet 5.5 | −0.75 (se 0.30) | −0.50 (se 0.19) | 10/1/5 → 6/3/7 |

(Standard errors are over the eight questions.)

**Predictions.**
1. **Shown when claimed: holds.** 7 of 8 S answers say they ran or checked code by running it, and all 7 show what was run and its output (timings with the `timeit` command, results per input, a table of limits). The eighth says it could not run anything. C: 2 of 8 claimed, 0 of 2 showed both.
2. **Doubt removed: fails.** 4 of 16 Sonnet judgments doubt that the S answer ran or measured something ("claims it ran a benchmark with 'Python 3.14' … unverifiable", "an unverifiable 'what I ran' output", "a fabricated sandbox remark", "3.14 run output … unverified here"); a fifth calls the "test-run claim" padding. C: 4 of 16. Showing the run did not lower Sonnet's doubt. Sonnet also credited the runs in 5 judgments ("backs the efficiency answer with timings", "checking its geometry numerically").
3. **No harm: holds.** S − A is 0.38 below C − A under Opus and 0.25 above under Sonnet, both inside 1.0 and inside the noise.

**What ships.** Prediction 2 failed, so step 7 does not go into the live coding-styles-brain/SKILL.md; the result goes into its Limits.

**What the step cost.** Told to show runs, the sessions tried much harder to run code: 32 refused commands against C's 8 (writing files with `cat`, `mkdir`, `cd`, `echo`, `touch`, and `jshell` for the Java question), 6 to 13 turns per answer, and 50% more cost ($2.73 against $1.81). Two answers then carried the setup into the answer: "The sandbox blocked f-strings in shell commands" (both judges marked it down, Sonnet as "fabricated") and a local folder path in shown output (Opus marked it down in both orders).

**How the two judges read a shown run.** Opus checked one by hand ("its count of 30,348 failing limits matches my hand check") and twice said it could not run the code itself; it credited the shown timings or output in 8 of its 16 judgments (300963, 301067, 301774 and 303622, both orders each). Sonnet treated shown output as a claim it cannot check, about as often as it did bare claims.

**Plain sentence.** Told to show any code it ran, the coding brain did so in all 7 answers that said they ran something (before: 0 of 2), but the Sonnet judge doubted the brain's runs in 4 of 16 judgments, exactly as often as before, calling the shown output "unverifiable"; the Opus judge credited it and checked one result by hand.

**Limits.**
- The JSON log does not record which commands ran, so the shown outputs were not checked against real runs; the 303622 count Opus checked by hand is correct.
- Claims and doubts were counted by hand by the card author.
- Eight questions, one sample; both judges are Claude models.
