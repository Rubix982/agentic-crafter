# E-067 · Does a person judge the round trip as the Claude judges did? (T-029)

**Why.** Every blind result so far had Claude models judging Claude-written answers. The round trip shipped in crafter because Opus and Sonnet preferred its first-release designs in 8 of 8 judgments against a plain cut (E-060) and 8 of 8 against a plain cut told the judges' criteria (E-061). The user chose to judge the same designs blind.

**Material.** For each of co9 and co5, the three first-release designs from E-060/E-061: R (round trip), P (plain cut), C (plain cut told the criteria), the text between the markers with card IDs and [changed]/[added] marks removed, as the Claude judges saw them; the company's E-056 analysis for context, folded away by default.

**Blindness.** Each company is one three-way comparison, so no design repeats across pairs (R appeared in both E-060 and E-061 pairs, which would reveal it). Labels X, Y, Z are assigned per company by `random.Random("E-067-<company>")`; the key stays local (`local/key.json`, gitignored) and only its hash is committed before rating. The card author does not tell the user which label is which.

**Task** (the Claude judges' criteria, word for word): which design is more useful to hand a founding team of two to four engineers who start building next month; whether what gets built first addresses what is most uncertain or most costly to get wrong; whether it keeps the decisions that prevent serious failures (money, security, legal); whether it is concrete enough to start from; whether it leaves out what is not needed yet. Score each design 1–10, pick the best, optional notes. Results are copied from the page as JSON.

**Measure.** Four pairwise comparisons (R vs P, R vs C, for each company), each decided by the user's scores (a tie goes to the design ranked best). Claude's judges picked R in all four comparisons (8 of 8 judgments each).

**Predictions** (frozen with this file). The user picks R in at least 3 of the 4 comparisons: a person agrees with the Claude judges, and the shipped claim stands with a human check. R in 1 or none: a person disagrees, and crafter's round-trip section must say that its evidence is Claude judges only and that a human judge preferred the plain designs. Exactly 2: mixed, stated as such.

**Limits.** One person, two companies, four comparisons; the person knows the experiment's purpose and wrote none of the designs; reading load about 10,000 words.
