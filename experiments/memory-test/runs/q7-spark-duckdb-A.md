**Short answer: very plausible, but verify with a test rather than assume.**

## Why it's plausible

- **300 GB of Parquet is often less work than it sounds.** An aggregation usually reads only a few columns, so the bytes actually scanned may be far smaller.
- **A large single machine scans fast.** Think 64–128 cores, 0.5–1 TB RAM, local NVMe or a fast network link. DuckDB's engine can read Parquet at several GB/s on hardware like that. A rough estimate is minutes, not tens of minutes.
- **Spark has overheads DuckDB doesn't.** These include cluster startup, task scheduling, JVM serialization and, above all, shuffling data across the network.
- **Your current job is slow for its size.** 40 minutes for 300 GB on 20 nodes is about 125 MB/s in total. Either the job does more than "an aggregation," or something is wrong, such as uneven data distribution (skew), spilling to disk, many small files, or cluster boot time counted in the 40 minutes.

## What I'd check

1. **Where the 40 minutes go.** Use the Spark UI or event logs to split the time into startup, scan, shuffle, spill, slow straggler tasks and output write. If 15 minutes is cluster boot or one skewed task, Spark tuning may fix it without a rewrite.
2. **What's actually read.**
   - Which columns the query touches, and whether partition pruning and row-group statistics are used.
   - File sizes; thousands of tiny files hurt both engines.
   - Whether you really must reprocess all 300 GB daily. Incremental processing might beat either engine.
3. **Query shape.** The number of distinct groups and any joins matter more than input size.
   - A summary over a few thousand groups is trivial.
   - Millions of groups, large joins or COUNT DISTINCT can exceed RAM. DuckDB can spill to disk, but it slows down. Measure peak memory.
4. **Storage and network.** If the data sits in S3, the machine's network bandwidth becomes the ceiling. 300 GB at about 10 Gbps effective takes roughly 4 minutes. Check what the instance actually achieves.
5. **Code portability.** Plain SQL ports easily. These need rewriting and validation:
   - Scala or Python UDFs and Spark-specific functions.
   - Behavior differences: nulls, decimal precision, timezones, floating-point sum order.
6. **Ecosystem fit.**
   - Support for your table format (Delta/Iceberg) for both reading and writing.
   - Catalog, access control, lineage, orchestration and retries.
   - A single machine is a single point of failure. That's usually fine for a daily batch if reruns are cheap and safe to repeat.
7. **Growth.** If data triples each year, how long before you outgrow the largest sensible machine? Keep a fallback.
8. **Real cost.** Compare 20 nodes × 40 minutes (about 13 node-hours per day) with one big instance for perhaps 10–15 minutes. Add migration effort and ongoing ownership. Compare like with like: on-demand vs on-demand, and note if the Spark cluster is always on.

## How I'd decide

**Run a time-boxed bake-off:**
- Spin up a candidate instance and run the real query on a real day's data.
- Compare outputs against Spark: row counts, plus per-group checksums with a small tolerance for floats.
- Record runtime, peak memory, disk spill and cost.
- Rerun on 2–3× the data to check headroom.

**Tune Spark in parallel.** Spend a day on the cheap fixes: adaptive query execution, skew handling, file compaction, fewer but larger nodes. That way you compare DuckDB against a tuned Spark job, not a neglected one.

**Then decide.** If DuckDB still wins clearly and has room to grow, switch. At this data size it often does, and the result is a simpler system.