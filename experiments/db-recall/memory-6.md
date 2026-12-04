# R-166 · Many queries or one (High Performance MySQL, 3rd ed.), from memory

Written 2026-12-05 by Claude from memory, before reading the pages.

MQ1 HPM ch. 6 discusses "Complex Queries Versus Many Queries": the traditional advice was to do as much work as possible in as few queries as possible, because network round trips and query parsing were expensive; MySQL connects and runs small queries cheaply, so splitting work into several queries is not as costly as it used to be (the book cites MySQL running more than 100,000 simple queries per second on commodity hardware, and a gigabit network handling around 2,000 queries per second? — unsure).
MQ2 Still, a query that is very cheap individually but run many times (e.g. in a loop, one per row) costs more in total than one query; HPM warns against fetching rows one by one when one query would do.
MQ3 "Chopping up a query": split a big DELETE or UPDATE that touches many rows into smaller batches (e.g. 10,000 rows at a time) so it doesn't hold locks long, fill logs, or block replication; pause between batches to spread load.
MQ4 "Join decomposition": run one single-table query per table and join the results in the application; advantages: caching is more effective (results of single-table queries can be cached and reused), queries are simpler and lock less, it's easier to shard/scale across servers, IN() lists in a single query can be more efficient than a join, and it reduces redundant row access.
MQ5 Join decomposition example: instead of a three-table join on tag/tag_post/post, query tag, then tag_post, then post WHERE id IN (...).
MQ6 The N+1 passage: ORMs that lazily fetch related objects cause one query for the list plus one per row; HPM recommends watching for this and fetching related rows in one query (eager loading).
