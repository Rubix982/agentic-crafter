# E-036 · Is the brain's advice better, judged blind?

**Why.** E-035 showed that consulting the company brain puts the cards' points and recent cases into answers (card-only points 3.17 of 4 against 1.67 plain and 1.33 placebo, after a hand pass). But the rubric was drawn from the cards and the hand pass was done by their author, so it measured delivery, not quality.

**Second sample.** `run.py --sample 2` for A, P and B: 18 more answers to the same six briefs, same prompts, budget cap $1.50 per call. Gives a second answer per cell, so variation within a condition can be seen. The regex rubric (`score.py`) is applied unchanged.

**Blind judging.** `judge.py`: for each brief and sample, a fresh `claude -p --bare` session (Opus 5.5, no tools, cap $0.50) sees the founder's question and the three answers labelled X, Y, Z. The order is a seeded random shuffle; a second judgment uses the same answers rotated by one position. The judge scores each answer 1–10 for how much it would help this founder (correct, specific, actionable, leading to a better decision), picks the best, and is told not to reward citations, book titles, page numbers or named companies for their own sake. 6 briefs × 2 samples × 2 orders = 24 judgments, each scoring all three conditions.

**Prediction, fixed before any call.** The brain improves the advice as judged blind if B's mean score exceeds both A's and P's by at least 1.0 (of 10), and B is picked best in at least 12 of 24 judgments (chance would give 8). Otherwise: "no quality advantage detected at this size". Separately, on sample 2 alone, the E-035 delivery result replicates if B's regex card-only points exceed both A's and P's by at least 1.0.

**Limits.**
- The judge is the same model family as the answerers; any self-preference applies to all three conditions alike, but a shared taste (for example for longer or more confident answers) does not cancel.
- Brain answers cite books and cases. The judge is told not to reward that for its own sake, but may still be swayed by it.
- Brain answers are about 16% longer (E-035).
- Twelve brief-samples is small; the judge's scores are one model's opinion, not a founder's outcome.
