# R-046 · What the database books say, from memory

Written 2026-12-04 by Claude from memory, before opening them.

Schwartz, Zaitsev & Tkachenko, High Performance MySQL (3rd ed., 2012; the user's copy may differ)
- HP1 Optimise by measuring response time: profile, the slow query log, EXPLAIN; do not guess.
- HP2 Indexes: B-tree indexes use the leftmost prefix of the column list; column order matters; covering indexes avoid reading rows; redundant and duplicate indexes cost writes.
- HP3 The three-star index system (Lahdenmaki and Leach).
- HP4 InnoDB clusters rows by primary key; random primary keys such as UUIDs cause page splits, fragmentation and slower inserts; prefer an auto-increment key.
- HP5 Schema: smaller data types are usually better; avoid NULL where possible; ENUM pitfalls.
- HP6 Normalised versus denormalised schemas, summary and cache tables.
- HP7 ALTER TABLE rebuilds the table and blocks; online schema change tools (pt-online-schema-change, gh-ost) or swapping servers.
- HP8 LIMIT with a large OFFSET reads and discards rows; use a deferred join or remember the last key seen.
- HP9 Replication is not a backup; test restores; binary logs for point-in-time recovery.
- HP10 COUNT(*) on InnoDB is not free.

Molinaro, SQL Cookbook (2nd ed.)
- SC1 NOT IN with a subquery that returns a NULL returns no rows; use NOT EXISTS.
- SC2 Window functions for running totals and ranking.

Viescas, SQL Queries for Mere Mortals (3rd ed.)
- MM1 NULL is unknown, not zero or empty; comparisons with NULL are unknown, not true.
- MM2 Write queries by first stating the request in plain language, then translating.

Elmasri & Navathe, Fundamentals of Database Systems (7th ed.)
- FD1 Normal forms: 1NF, 2NF, 3NF, BCNF; functional dependencies; update anomalies motivate normalisation.
- FD2 ACID transactions; isolation levels; two-phase locking.
