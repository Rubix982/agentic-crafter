# E-038 variants (frozen before any question was written)

Baseline: system-design-brain/lookup.py `search` as of commit 1d1ad99: query words are lowercase runs of 3+ letters minus stopwords; each card is scored by BM25 (k1 = 1.2, b = 0.75) over *substring* counts of each word in the lower-cased card text; top 20 returned.

Variant S (stemming): each query word is reduced by the first matching rule below, then matched as a substring exactly as in the baseline. The card text is not changed (substring matching already matches longer forms).
- ends in "ies" (len > 5) -> drop "ies" ("retries" -> "retr")
- ends in "y" (len > 4) -> drop "y" ("retry" -> "retr")
- ends in "ation" / "ition" (len > 7) -> drop it ("isolation" -> "isol")
- ends in "ing" (len > 5) -> drop "ing"
- ends in "ed" (len > 4) -> drop "ed"
- ends in "es" (len > 4) -> drop "es"
- ends in "s" (len > 3, not "ss") -> drop "s"
- ends in "e" (len > 4) -> drop "e" (after the rules above, so "isolate" -> "isolat", "isolated" -> "isolat")
- a stem shorter than 4 letters keeps the original word.

Variant SY (stemming + synonyms): as S, and each query word that appears in synonyms.json also adds the listed words (stemmed by the same rules) to the query.
