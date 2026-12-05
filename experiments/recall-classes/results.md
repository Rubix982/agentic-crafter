# E-063 results · recall misses by claim class (T-025)

_2026-12-06. Design: [design.md](design.md), frozen in fbc9419; tags hashed before outcomes were joined (6ffc4d9). No billed calls._

949 claims in 122 recall files were tagged mechanically (`tag.py`): 547 rule only, 402 with a figure, a quoted term or an attribution. Outcomes could be mapped by the frozen rules (`outcomes.py`) for 45 files and 281 claims (273 checked): 27 files whose results said every claim was supported, 18 that named their failing claims by ID. The other 77 files were excluded, 70 of them because their result lines gave totals or descriptions without claim IDs. One implementation bug was fixed before any rate was computed: in lines like "1 partly (IR4: ...)", the outcome before the parenthesis now goes to the IDs inside it, as the rule says; three mapped files were checked by hand against their lines.

| Claims | Fully supported |
|---|---|
| Rule only | 143 of 153 (93.5%) |
| Figure, term or attribution | 112 of 120 (93.3%) |
| Figure (any) | 64 of 71 (90.1%) |
| Term (any) | 49 of 51 (96.1%) |
| Attribution (any) | 18 of 21 (85.7%) |

**Second branch: no clustering by the frozen measure.** The gap between rule-only claims and the rest is 0.2 points, against a bar of 10. Figures and attributions score a few points lower, but on 71 and 21 claims.

**Why this does not settle T-025.**
- The tagger is crude in a way that matters here: several misses tagged "rule" are term misses whose term is not in double quotes (the name "artificially inflated traffic", 'unsafe-inline', "Vary: Origin"), so the rule class carries some of the detail misses.
- Only 30% of claims could be mapped, and the excluded files are likely the ones with more misses, because a file with every claim supported was easy to map.
- The outcomes were marked by the card author at the time, not blind.

**What follows.** The frozen rule says no clustering, so there is no new card-writing rule; the existing practice (quote attributions and figures from the page) stays, since it costs nothing. For a real answer, future recall results should name every claim's outcome by ID (a small change to how tickets record them), and tagging should be done by a reader who has not seen the outcomes.
