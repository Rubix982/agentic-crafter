# R-072 · Expand, migrate, contract, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Danilo Sato, "Parallel Change" (martinfowler.com bliki, 2014)
- PC1 Also called expand and contract; three phases: expand (add the new alongside the old), migrate (move every client to the new), contract (remove the old once nothing uses it).
- PC2 Applies to interfaces and to database refactorings; keeps each step backward compatible so the system works between deploys.

Stripe, "Online migrations at scale" (Jacqueline Xu, 2017)
- ST1 Four steps: dual-write to the old and new stores; change all read paths to read from the new; change all write paths to write only to the new; remove the old data.
- ST2 Existing records are backfilled offline in batches (they used Hadoop/MapReduce) between dual-writing and switching reads.
- ST3 Reads were compared old against new before switching (they used GitHub's Scientist library).
- ST4 The example was moving subscriptions out of the customer object into their own table, for hundreds of millions of records, done without downtime.
