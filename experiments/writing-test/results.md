# E-087 · Results

Design: design.md (frozen; one amendment after the pilot, recorded there). Answers: runs/. Reading sheet: reading.html. The user's answers: results.json. Key: blind-key.json (committed after the answers were in).

**Result.** The user preferred the plain explanation (A) in 7 of 8 pairs and the writing-brain explanation (B) in none; one pair (inverse limits) was judged equal. By the frozen rule (0 or 1 of 8 for the brain) the brain hurts this reader as used here. Plain won all 7 decided pairs (one-sided sign test p = 0.008). Picks were X four times and Y three times, so position did not decide them. No sentences were marked as reread in either arm, so the secondary measure gave no data.

| Topic | Picked | Arm |
|---|---|---|
| math1 determinant | Y | plain |
| math2 Gamma function | Y | plain |
| math3 duality in optimization | Y | plain |
| math4 inverse limit | equal | — |
| stats1 PCA | X | plain |
| stats2 likelihood and probability | X | plain |
| stats3 beta distribution | X | plain |
| stats4 bootstrapping | Y | plain |

**What differs, read after unblinding (not measured).** Lengths and sentence lengths are close (means 14 to 18 words in both arms). The brain's versions more often open on an abstract framing of the question ("An inverse limit answers this question: ...", "Principal component analysis asks: ...", "Probability and likelihood come from the same formula."); the plain ones more often open on a picture ("Think of a matrix not as a grid of numbers but as an instruction for moving every point in the plane", "Imagine you have measured the height and weight of a few hundred people"). check.py flagged the plain versions more (19 against 11), so its flags did not track the preference. The brain arm cost about six times as much per answer ($0.28 against $0.04).

**The user's feedback while reading.** Explanations should be told as a story: why the problem matters and what is unknown first, then a middle, a twist and an end, not "Think of an optimization problem as a search for the best possible value" (which was the plain arm's math3 opening, preferred anyway). Logged as T-054.

**Limits.** One reader, who is also the person the brain was built for; eight topics, all mathematics and statistics; one sample per arm; arm B differs in several ways at once (cards read before drafting, the check, more turns), so this does not say which part hurt; arm B used a few semicolons and arm A none, a possible tell.

**Consequence (frozen in Card 248).** The workflow is cut back: the skill no longer tells Claude to read the cards before drafting or to run check.py; it is kept as a reference for revising a named problem and for what the sources say.
