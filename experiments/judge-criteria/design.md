# E-074 · Does telling the Claude judges to weigh readability make them agree with the user? (T-039)

**Why.** Claude judges (Opus 5.5, Sonnet 5.5) preferred the round-trip first-release design R in all 16 pairwise judgments of E-060 and E-061. Rating the same designs blind (E-067), the user agreed for co9 and preferred both other designs for co5, "simply because the language is easier to read". The judges' criteria never mention readability. It is not known whether the gap is the criteria or the judges.

**Before** (already run, `run.py --score`): E-060/E-061's judge on R vs P and R vs C, both companies, both models, both orders: R picked in 16 of 16; agreement with the user's four outcomes 8 of 16 (all of co9, none of co5).

**After** (`run.py`): the same prompt word for word, with its last criterion "and whether it leaves out what is not needed yet." replaced by "whether it leaves out what is not needed yet; and whether it is easy to read: it says what the product is and for whom before the details, in plain words, at a pace the team can follow." Same designs (`rt_test.final`), company analysis, models, orders, `--tools ""` and caps: 16 judgments. Verdicts stay local (`runs/`, gitignored); only counts are published.

**Predictions, fixed before any call.**
1. **co5** (the user preferred P and C over R): R loses in 4 or more of the 8 new judgments (before: 0 of 8): **the readability criterion moves the judges toward this reader**. 0 or 1: **it does not**; the judges' reading differs from the user's beyond what the criteria say. 2 or 3: **partly**.
2. **co9** (the user preferred R): R still wins in 6 or more of 8. Fewer means the clause penalises the round trip across the board, not readability where the user found it lacking.
3. Overall agreement with the user, out of 16 (before 8), reported with no bar.

**What follows.** If 1 and 2 hold, the readability clause is added to the judge prompts used for designs from now on (E-060's `JUDGE` is left as it was for the record), and crafter's round-trip evidence notes that judges told to weigh readability agreed with the user. Otherwise the Limits say Claude judges did not track this reader even when told what the reader values.

**Cost.** About $0.90 (Opus about $0.085, Sonnet about $0.03 per judgment, from E-060). Stops before a call once the total passes $2.

**Limits.** One reader's ratings are the reference; two companies; the clause paraphrases the user's own complaint, so it is written to match this reader.
