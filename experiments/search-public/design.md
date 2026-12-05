# E-064 · Does system-design search find the right cards for questions someone else wrote? (T-024)

**Why.** E-038's 20 questions were written by the author of most expected cards, and search found 23 of 24 expected links in the top 20. Questions in other people's words, with the expected cards fixed before searching, show whether that holds; T-013 (rewording the cards search finds worst) depends on the answer.

**Questions.** The 8 Software Engineering Stack Exchange questions of E-051 (selected by the frozen rule in experiments/public-briefs), verbatim, title and body; the texts stay local (third-party). **Expected cards** (`expected.tsv`, 21 links, 17 distinct cards): chosen by the card author from the index and the question before any search, as the cards a designer answering it should consult.

**Measure** (`run.py`, reusing E-038's harness: BM25 as in `lookup.py search`, plus its light-stemming (S) and stemming-plus-synonyms (SY) variants unchanged). Expected links found in the top 20 and top 5, for the query "title + body" (primary) and the title alone (secondary).

**Predictions** (frozen with this file). Primary, base search: at least 17 of 21 in the top 20 (0.80): search holds near its ceiling on others' wording, and T-013 is a polish. Fewer than 13 (0.60): search is weak on others' wording, and rewording the worst-found cards (T-013) is worth doing. Stemming or synonyms "help" if either finds 2 or more extra links over base.

**Limits.** Eight questions; the expected cards are the card author's choice; long question bodies make long queries, unlike E-038's one-line questions.

**Correction (before any search).** expected.tsv holds 21 links to 19 distinct cards, not 17 as written above.
