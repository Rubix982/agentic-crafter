# E-077 · Do source links and dates stop a judge doubting post-cutoff cases? (T-021)

**Why.** In E-036, 5 of 24 blind judgments said a brain answer's recent cases were doubtful or unverifiable. The judge (Opus 5.5) shares the answerers' June 2026 training cutoff, and several cases are from after it (Relay's shutdown, August 2026; Melius, October 2026; Harvey's September 2026 round). It is not known whether the judge would read them differently if it could see where and when they were published.

**Before** (already run, E-036, `run.py --score`): 24 judgments of (A plain, P placebo, B brain) for six founder questions, two samples, two orders: 5 doubting reasons; B − A = −2.88; B best in 0 of 24.

**After** (`run.py`): the same 24 judgments with E-036's prompt word for word, the same answers and the same label orders, and one block inserted before the answers (`sources_block.txt`): "Some answers mention events from 2025 and 2026. These are the published sources for them", then nine entries (publisher, title, date, link) taken from the company brain's checked sources. The block makes no claim about the judge's cutoff and does not say which answer cites what.

**Predictions, fixed before any call.**
1. **Doubt.** Doubting reasons (same pattern as before: doubt, unverifiable, invented, fabricated, can't verify, dubious, made up, hallucinated, questionable, speculative, unsupported) fall from 5 to 1 or fewer: **sources and dates remove the doubt**. 4 or more: **they do not**. 2 or 3: **partly**.
2. **Scores.** B − A is reported against −2.88. A change of 1.0 or more is read as the sources changing how the brain answers are scored; less is within the noise (E-068: about 0.4 to 0.55 for comparisons of this size). E-036's B answers carry their cases in the body, the style E-046 later removed, so most of the −2.88 is expected to stay.

**What follows.** If the doubt goes, the company brain's Workflow says to give the date and source with any case from after the reader's likely knowledge; if not, its Limits say dated sources did not stop a judge doubting recent cases. Whether a person reads them the same way is not tested here.

**Cost.** About $0.90 (E-036's 24 judgments cost $0.82). Stops before a call once the total passes $3.

**Limits.** One judge model; doubt counted from one-sentence reasons by a fixed pattern; the block lists sources but the judge cannot open the links (no tools).
