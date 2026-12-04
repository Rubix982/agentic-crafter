# E-035 · Does the company brain change founder advice?

**Question.** Recall checks found that Claude already knows the main claims of the company brain's books (77 of 80 frozen claims fully supported and 3 partly, across four recall checks). So the brain can only help by adding what Claude does not bring unaided: the cards' niche points and dated 2025–2026 cases and studies. Does consulting it put those into answers, without crowding out the basics?

**Briefs.** Six founder questions in `briefs.json`, written for this test and not used to build any card: pricing an AI legal tool, a weak-traction pivot with an angel offer, launching a vibe-coded clinic app, competing with Zapier, a four-week MVP estimate plus a big-company sales hire, and a VC offer to a profitable bootstrapped company. Each lists its gold cards and a rubric:
- 3 **classic** points per brief: what any good advisor would raise (narrow segment, talk to users, compliance, dilution…).
- 4 **brain** points per brief: niche points or 2025–2026 evidence from the cards (variable model cost under flat pricing, runway counted in pivots, row-level security and the Moltbook leak, platforms absorbing features, the METR trial, the power law…).
- A point counts if any of its regexes matches (`score.py`).

**Part 1, retrieval (free, run 2026-12-04).** `retrieval.py` runs the brain's `search` on each brief. Prediction (CARD.md, written before the run): a gold card in the top 3 for at least 5 of 6 briefs means search is adequate for this brain. Note: briefs.json was hashed just after this run; it was not edited between the run and the hash.

**Part 2, answers (billed, needs the user's approval).** `run.py`, one answer per brief and condition, each from a fresh `claude -p --bare` session (no CLAUDE.md, memory or skills) in an empty temporary folder, capped at 400 words:
- **A, plain:** the brief only.
- **P, placebo:** told to list the decisions and trade-offs first. Controls for B's longer, more deliberate prompt.
- **B, brain:** told to run the company brain's `index` and `show` the relevant cards, with its SKILL.md appended to the system prompt.
- Size: 6 briefs × 3 conditions = 18 calls, `--max-budget-usd 1.5` each, so at most $27.

**Prediction, fixed before any billed run.** The brain adds something if B's mean brain points per brief exceed both A's and P's by at least 1.0 (of 4), and B's mean classic points are no more than 0.5 below A's. Otherwise: "no effect detected at this size", and the company brain is reference material, not an answer improver. One sample per cell, so a difference below 1 point is not claimed.

**Validity checks done (no model calls).**
- `score.py` on two hand-written answers to brief 1: a plain advisor answer scored classic 3/3, brain 0/4; an answer using the pricing card scored classic 0/3, brain 4/4.
- `run.py --dry-run` for A, P and B wrote all 18 stubs; the B prompt names the lookup path.

**Limits.**
- Regex scoring credits a mention, not good advice; a hand pass on the answers will flag hits that are mentions without substance.
- The rubric's brain points come from the cards, so B is advantaged by design: the test asks whether the cards' content reaches the answer, not whether the answer is better overall.
- The author of the briefs and rubric also wrote the cards. One model, one sample per cell.
