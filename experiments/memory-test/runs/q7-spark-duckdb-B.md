**Yes, it's plausible, and often true for a job this size.** But one rented machine and one day's real data should settle it, not an argument.

**Why it's plausible**
- 300 GB in 40 minutes is about 125 MB/s for the whole cluster. By my rough estimate, one modern machine can scan Parquet at several GB/s from local NVMe or a fast link to object storage. So the cluster probably isn't limited by reading data. The time is going somewhere else: shuffle, skew, startup, scheduling, garbage collection, Python functions.
- Parquet stores data by column and compressed. An aggregation usually reads a few columns, so far less than 300 GB may actually be scanned.
- A single-machine engine like DuckDB skips the network shuffle, serialisation and JVM object overhead. JVM objects often take 2–5× the raw data. McSherry, Isard and Murray found one laptop thread beating published systems that ran on hundreds of cores. A system can scale well and still use its hardware badly.

**What I'd check before deciding**
1. **Where Spark's 40 minutes go.** In the Spark UI, look at:
   - cluster startup time
   - time per stage
   - shuffle bytes and spill to disk
   - garbage collection time
   - skew (slowest task against the median task)
   - executor CPU time against wall-clock time

   If most of the time is startup and one slow task, tuning Spark (adaptive query execution, skew handling, partition counts, removing Python functions) may close the gap. The fair comparison is DuckDB against a *tuned* Spark job.
2. **The shape of the query.**
   - **Few output groups:** DuckDB streams through the data in one pass using little memory.
   - **Large intermediate results** (high-cardinality GROUP BY, COUNT DISTINCT, big joins, window functions, sorts): DuckDB spills to disk. That works but costs I/O. If it can't spill (spilling disabled, temp directory full, or an operation that can't spill), the query fails with out-of-memory.

   By default DuckDB uses up to 80% of RAM and spills up to 90% of free disk. Put the temp directory on local NVMe and size it on purpose.
3. **How the data is laid out.** Check file count and size, row-group size and partitioning. Tens of thousands of small files on S3 hurt any engine. On one machine, request latency and the number of parallel reads become the limit.
4. **A real trial.** Rent one large instance for an afternoon, for example 64–96 cores, 512 GB RAM, local NVMe and 50+ Gbps networking. Run the production query and watch CPU, network, disk, memory and spill size, so you know which one limits it. Compare the output row by row with Spark's. Engines differ on nulls, decimal and float rounding, and timestamp time zones.
5. **An honest cost comparison.** Weigh 20 nodes × (40 minutes + startup) against one instance × its runtime. Add the engineering time to port the job and maintain a second stack.

**What could still make Spark the right choice**
- **Growth:** 300 GB today, but how much in two years? Know the machine's limits: spill disk, and RAM for the largest join or aggregation.
- **The rest of the platform:** other Spark jobs, Delta or Iceberg tables, access control, and what the team already knows how to run.
- **Failure:** one machine is a single point of failure. For a daily batch that can simply be rerun, that's usually acceptable.

If the trial finishes in a fraction of 40 minutes with matching results and room to grow, your teammate is right. If Spark's time is mostly fixable overhead, tune it, compare again, and then decide.

Sources: McSherry, Isard & Murray, "Scalability! But at what COST?"; DuckDB, "Memory Management in DuckDB"; Gregg, "The USE Method"; Apache Spark, "Tuning Spark".