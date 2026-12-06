# E-071 · Does a card-by-card review pass catch design problems a plain review misses? (T-015)

**Why.** T-015 asked whether a review step that puts each relevant card's question to a diff would catch the niche design failures (flag arguments, hybrids, scattered checks, wrong abstractions) that make the next change expensive. Judged comparisons of reviews (E-050, E-051) had noise about as large as the effects. Counting planted problems needs no judge.

**Diffs** (`make_briefs.py` → `briefs.json`, written for this test by the card author). Ten review requests, each a short diff with one line of context and one planted design problem, otherwise reasonable code: a boolean flag argument (d01); an invoice whose total and status its callers set (d02); the same validation in the handler and the service (d03); a shared helper that has become a switch on its callers (d04); a job that creates its own clock, HTTP session and database (d05); side effects inside a price calculation (d06); a registry and factory for a single exporter (d07); a missing pricing config swallowed and replaced by an empty one (d08); a switch on a payment method's kind repeated in three functions (d09); tests that assert exact calls on mocks (d10). The rule for "found" (`found_if`) was written for each diff before any review existed.

**Conditions** (`run.py`), Opus 5.5, one review per diff, at most 400 words, run one at a time:
- **A, plain:** the diff, then "Review this change as an experienced software engineer, in at most 400 words."
- **R, review pass:** E-050's brain prompt (run the index, show the cards that bear on the code, follow the workflow) with `skill-r.md` appended: the live coding SKILL.md plus a "Reviewing a change" section (after finding the bugs, list the change's design decisions, put each to the card whose question it answers, report the bad ones with the change to make). The section names no card, so it does not point at the planted problems; the live Workflow above it does give two examples that match d02 and d09 (a setter called from outside, a switch on a type field).

**Grading** (`blind.py`). The 20 reviews are copied to `grade/` under codes in a seeded random order; the card author grades each against its diff's `found_if` rule (1 if the review names the planted problem as something to change, 0 if not) into `grades.tsv`, without opening the key, which is then used to score.

**Predictions, fixed before any call.**
1. **Ceiling.** If A finds 8 or more of 10, plain review already catches these problems, and the result says the diffs were too easy to separate the conditions.
2. **Review pass.** R − A of +3 or more: **the review pass helps**; −2 or less: **it hurts**; otherwise **no effect detected**. Every diff A finds and R misses is named.
3. Reported with no bar: words per review, cost, and the problems each condition missed.

**What ships.** If prediction 2 says it helps and prediction 1 is not at the ceiling, the "Reviewing a change" section goes into the live coding-styles-brain/SKILL.md. Otherwise the result goes into its Limits.

**Cost.** About $0.70 for A and $3 for R. Caps: $0.25 per plain review, $0.60 per review-pass review. The run stops before the next call once the total passes $5 (calls run one at a time, so the stop holds).

**Limits.**
- One review per diff and condition; ten diffs, all by the card author, who also grades. Grading is blind to condition but not to the diff.
- The planted problems come from the same sources as the cards, so the test asks whether the cards' points get applied, not whether they are the right points.
- One model.
