# R-082 · Keyword search inside the product, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

PostgreSQL documentation, Full Text Search
- FT1 The textual operators (LIKE, ILIKE, ~) lack linguistic support (they do not match derived forms such as satisfies and satisfy), give no ranking of results, and are slow because they cannot use an index and must scan every document.
- FT2 Full text search parses documents into tokens and normalises them into lexemes (tsvector); queries become tsquery; dictionaries remove stop words and stem; @@ is the match operator.
- FT3 GIN indexes are the preferred index type for text search; GiST is an alternative that is lossy and needs rechecks.
- FT4 Ranking (ts_rank, ts_rank_cd) can be expensive because it must read the tsvector of every matching document, and cannot use the index for this.
- FT5 Storing a precomputed tsvector column (for example a generated column) avoids recomputing it at query time.

PostgreSQL documentation, pg_trgm
- TG1 pg_trgm measures similarity by counting shared trigrams (three-character sequences), which gives typo-tolerant matching; the % operator uses a similarity threshold (default 0.3); GIN and GiST indexes support it, and also speed up LIKE and ILIKE with leading wildcards.
