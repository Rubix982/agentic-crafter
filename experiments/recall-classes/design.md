# E-063 · Are recall misses concentrated in attributions, terms and figures? (T-025)

**Why.** T-025: in early recall tests the general rules came back right almost every time, while the misses seemed to cluster in who said what, the source's own terms, and exact figures. That impression came from reading misses after scoring. If it holds, cards should quote attributions and figures from the page rather than restate them, and recall can be trusted for the rules.

**Claims** (`tally.py`, fixed here before any tag is joined to an outcome). Every line in `experiments/*-recall/memory*.md` that starts with a claim ID (letters then digits, optionally after "- "), excluding `coding-recall` (scored per book in `check.md`, a different scheme).

**Tags, mechanical and blind to outcomes** (a claim can carry several):
- **figure**: the claim text, after its ID, contains a digit.
- **term**: it contains a quoted phrase (straight or curly double quotes).
- **attribution**: it credits a named source: a capitalised name followed by 's or ’s, or one of "says", "argues", "coined", "credits", "according to", "attributed", "wrote", "calls".
- **rule**: none of the three.

**Outcomes, mechanical.** For each recall file, its result line in `agents/researcher/tickets.md` (the line naming the file's path). Mapping:
- "N of N supported", "N of N fully supported", "N of N found" or "N of N supported" with no other qualifier: every claim supported.
- A line naming claim IDs with "partly", "wrong", "unchecked", "not checkable" or "not counted": those IDs take that outcome; the others are supported only if the line's own counts add up to the file's number of claims; otherwise the file is excluded.
- Any other line (descriptions without IDs, totals without names): the file is excluded, not mapped by judgment.
Rates use checked claims only (unchecked, not checkable and not counted are dropped). "Supported" means fully supported; partly and wrong count as misses.

**Prediction** (frozen with this file). The full-support rate of claims tagged figure, term or attribution (any of the three) is at least 10 points below that of rule-only claims: the misses cluster as T-025 suggests, and cards should keep quoting attributions and figures from the page. A gap under 5 points: no clustering; 5 to 10: weak. Rates by single class are reported with their counts, no bar.

**Limits.** The tags are crude (a year in a source's name makes a claim a "figure"); the outcomes were marked by the card author at the time, not blind; excluded files may differ from mapped ones; the earlier impression came partly from the same files.
