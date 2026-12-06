# E-079 · How big a difference can the blind-judge tests see? (T-042)

**What was measured.** Every saved set of three-way blind judgments (plain, placebo and a third condition, scored 1–10) from E-036, E-046, E-047, E-050, E-051, E-068, E-069 and E-077: 16 sets, 336 judgments. For each, `noise.py` splits the per-judgment difference "condition minus plain" into three sources of noise: the judge reading the same three answers in another order, a second independent answer to the same request, and real differences between requests. The standard error is taken over requests, and the smallest detectable difference is 2.8 standard errors (80% power, two-sided 5%). No model calls. Full table: `result.txt`.

**Pooled noise** (variance per judgment, sets with two samples): requests 0.30, second answer 0.57, judge order 0.69. The judge's own noise is the largest single source, but two orders already average most of it away; what is left shrinks only with more requests.

**What a design can see** (pooled noise):

| design | judgments | condition vs plain | two conditions vs each other |
|---|---|---|---|
| 6 requests × 2 samples × 2 orders (E-047, E-050, E-068) | 24 | 1.00 | 1.41 |
| 8 requests × 1 sample × 2 orders (E-051, E-069) | 16 | 1.09 | 1.55 |
| 6 × 2 × 4 orders | 48 | 0.94 | 1.33 |
| 20 × 1 × 2 | 40 | 0.69 | 0.98 |
| 40 × 1 × 2 | 80 | 0.49 | 0.69 |
| 100 × 1 × 2 | 200 | 0.31 | 0.44 |
| 300 × 1 × 2 | 600 | 0.18 | 0.25 |

**What this says about past results.**
- The large effects stand: the crowd-out losses (−2.08 to −2.88) and the system-design revision's gain (+0.96, whose own set could see 0.28) are far outside the noise.
- "Level with plain" (E-046 −0.04, E-050 C −0.33, the six E-051 cells from −0.75 to +0.44) means no difference larger than about 1 point, not no difference.
- E-068's bar of 0.25 between two versions would have needed about 300 requests; at 6 requests it could see only differences of about 1.4. Its near miss (other five requests 0.45 lower under D than C) says nothing either way, which bears on the user's open choice about T-028.
- The count-based tests this session were decisive where the judged ones were not: brittle tests 13.7 against 0.3 per run (E-070), build-or-buy 5 of 5 against 0 of 2 (E-075), style checks 14 of 14 against 2 of 14 (E-076), judge doubt 6 of 24 against 0 (E-077).

**The rule** (added to experiments/README.md):
1. Before freezing a judged comparison, run `noise.py` (or a pilot) for its design and set no bar below the smallest difference it can detect. A bar below that is a coin toss.
2. If the effect worth knowing is smaller than about 1 point, do not run a blind-judge score comparison at our usual size: count something instead (planted faults found, checks passed, a named product present, a doubting reason), or grow to the size in the table.
3. To grow a judged test, add requests, not orders; a second sample helps less than a new request.
4. Comparing two versions in separate sets against plain costs √2 in precision; judging the two versions side by side in one prompt should avoid that (a projection, untested).

**Plain sentence.** At the sizes we have used, a blind Claude judge can tell a brain version from plain answers only when they differ by about a point out of ten, and two brain versions from each other only at about a point and a half; the counts we switched to this session separated conditions that the scores could not.

**Limits.** Variance components estimated from small sets (6 or 8 requests each) and pooled across brains and judges; the pooled numbers are rough to within a factor of about two. Assumes the noise of future tests resembles these.
