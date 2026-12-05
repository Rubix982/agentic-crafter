# E-064 results · system-design search on questions someone else wrote (T-024)

_2026-12-06. Design and expected cards frozen in 863f684 before any search (count corrected to 19 distinct cards before searching). No billed calls. Ranks per question in [results.txt](results.txt)._

| Query | Variant | Top 20 | Top 5 |
|---|---|---|---|
| title + body (primary) | base | **13 of 21** | 8 |
| title + body | light stemming | 11 | 8 |
| title + body | stemming + synonyms | 11 | 8 |
| title only | base | 13 | 6 |
| title only | stemming / + synonyms | 11 | 5 |

**Between the frozen bands, at the edge of "weak".** Base search found 13 of 21 expected links in the top 20 (0.62): not the 17 that would mean it holds, one link above the line for "weak". On the card author's own one-line questions (E-038) it found 23 of 24. Stemming and synonyms each lost 2 links, so they do not help here either. The harness's ranking matches `lookup.py search` (checked on one question).

**Worst-found expected cards** (rank with title + body): pragprog.test-the-risky-parts-cheaply 251, pragprog.one-change-one-module 118, microservices.api-change-policy 96, ddd.rule-as-object 34, cleanarch.data-shapes-across-boundaries 32, ddia.isolation-level 28, ddia.clocks 24, cron.scheduled-jobs 22. These are the candidates for T-013.

**What follows.** Search is weaker on other people's wording than the earlier test suggested, which supports the skill's existing advice to read the index rather than rely on search, now stated with this number in system-design SKILL.md; and it gives T-013 a target list chosen by a test rather than by the author.

**Limits.** Eight questions; the expected cards are the card author's choice; long question bodies are long queries, unlike E-038's.

**Correction (2026-12-06, found in E-065).** The first version of this list swapped two ranks: pragprog.one-change-one-module was 118th and ddd.rule-as-object 34th (see results.txt, question 461291).
