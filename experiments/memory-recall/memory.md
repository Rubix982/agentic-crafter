# R-194 · Memory and CPU in large data jobs, from memory

Written 2026-12-29 by Claude from memory, before fetching or reading any source. Each claim is scored against the sources after the cards are written (supported, partly, wrong, not checkable).

M1 Brendan Gregg's USE method: for every resource (CPUs, memory, disks, network), check its utilisation, saturation and errors, to find the bottleneck before tuning anything.
M2 Gregg, "CPU Utilization is Wrong": the %CPU that top reports counts cycles stalled waiting on memory as busy; instructions per cycle (IPC) tells them apart, and an IPC below about 1.0 suggests the work is memory-bound, above about 1.0 instruction-bound.
M3 McSherry, Isard and Murray (COST, HotOS 2015): several published big-data graph systems running on 100 or more cores did not beat a competent single-threaded implementation on a laptop; COST is the number of cores a system needs before it outperforms one thread, and for some systems it was unbounded.
M4 Drepper: access cost rises steeply down the hierarchy, roughly 3-4 cycles for L1, 10-15 for L2, about 40 for L3 and 200 or more for main memory; cache lines are 64 bytes; sequential access lets the hardware prefetcher hide latency and random access does not.
M5 Drepper's matrix multiplication example: transposing the second matrix, and then working in cache-line-sized blocks, made the multiplication several times faster without changing the arithmetic.
M6 Structure of arrays versus array of structures: when a loop reads one or two fields of many records, storing each field in its own array puts only the needed bytes in each cache line.
M7 Raymond, "The Lost Art of Structure Packing": C compilers pad each member to its alignment, so a struct of char, pointer, char takes 24 bytes on a 64-bit machine; ordering members from largest to smallest alignment removes most padding (16 bytes here).
M8 False sharing: two threads writing different variables that share a cache line make the line bounce between cores, so adding threads makes the program slower; the fix is to put each hot variable on its own cache line (padding or alignment to 64 bytes).
M9 Go's garbage collector: GOGC=100 lets the heap grow to twice the live heap before a collection; GOMEMLIMIT (Go 1.19) sets a soft memory limit so the collector works harder near it, which suits containers; to avoid a death spiral the runtime limits GC CPU use near the limit to about 50%.
M10 Linux cgroup v2: memory.max is a hard limit whose breach invokes the OOM killer; memory.high is a throttle that forces reclaim and slows the group down without killing it.
M11 PostgreSQL's work_mem applies to each sort or hash operation, not to each query or connection, so a complex query across many connections can use many multiples of it; shared_buffers is usually set to about 25% of RAM.
M12 Spark: execution and storage share one unified memory region (spark.memory.fraction, default 0.6 of the heap minus 300 MB); execution spills to disk when it runs out; Kryo serialisation and serialised caching cut memory; prefer arrays of primitives to pointer-heavy collections of small objects.
M13 DuckDB processes larger-than-memory data by spilling intermediate results to disk; its default memory_limit is 80% of RAM; some operators could not spill in older versions.
M14 Nishtala et al., Scaling Memcache at Facebook (NSDI 2013): the cache is invalidated by deleting keys, not updating them; leases stop stale sets (a delayed set writing old data after a delete) and thundering herds; a daemon (mcsqueal) tails the MySQL commit log to broadcast deletes.
M15 Per-instance in-process caches diverge: an update invalidates the cache in one instance while the others keep serving the old value until their TTL expires, unless invalidations are broadcast or TTLs are short.
M16 Memory growth versus leaks: in garbage-collected languages, "leaks" are usually references kept alive (unbounded caches, listeners, global maps); find them by comparing heap profiles over time (pprof, tracemalloc); Gregg's memory flame graphs trace allocations, brk, mmap and page faults.
M17 Python: __slots__ removes the per-instance __dict__ and cuts memory for many small objects; NumPy arrays store values unboxed and contiguous, so a million floats take about 8 MB instead of tens of MB as Python objects.

## Scored 2026-12-29, after the cards were written

| Claim | Result | Against |
|---|---|---|
| M1 USE method | supported | gregg-use |
| M2 %CPU includes stalls; IPC split at 1.0 | supported; missed that Gregg made the 1.0 up and says to calibrate it, and that hyperthreads make %CPU count usable cycles | gregg-cpu |
| M3 COST | supported | cost |
| M4 latencies, 64-byte lines, prefetching | partly: Drepper's table (Pentium M) gives L1d ~3, L2 ~14, memory ~240 cycles and no L3 figure; 64-byte lines and prefetching of simple patterns supported | drepper, slotin-cache-lines, slotin-prefetching |
| M5 matrix transpose and blocking | supported: 23.4% of the original time after transposing, 9.47% with blocking and SIMD | drepper |
| M6 structure of arrays | partly: right when a loop reads a few fields, but Slotin's benchmark shows it losing badly when every field is read; power-of-two dimensions add a cache-set effect | slotin-aos-soa, slotin-associativity |
| M7 struct padding and reordering | supported (Raymond's example is char, pointer, short: 24 to 16 bytes) | esr-packing |
| M8 false sharing | supported; missed read-before-write and per-CPU counters as fixes, and perf c2c to find it | kernel-false-sharing |
| M9 Go GOGC, GOMEMLIMIT, 50% cap | supported; missed the 5-10% headroom rule and when not to set a limit | go-gc-guide |
| M10 cgroup memory.max and memory.high | supported | kernel-cgroup-v2 |
| M11 work_mem per operation; shared_buffers 25% | supported; missed hash_mem_multiplier (default 2.0) | pg-resource |
| M12 Spark unified memory, Kryo, primitives | supported | spark-tuning |
| M13 DuckDB spilling, 80% default | supported; "older versions could not spill some operators" not checkable here | duckdb-memory |
| M14 memcache delete, leases, mcsqueal | supported | memcache-fb |
| M15 per-process caches diverge | not checkable in these sources (kept in the card as [inferred]) | — |
| M16 growth versus leak | partly: Gregg's four tracing approaches and growth versus leak supported; the garbage-collected-language part is not in these sources | gregg-memflame |
| M17 __slots__, NumPy | partly: __slots__ supported; NumPy not checked | py-datamodel |

Totals: 12 supported, 4 partly, 1 not checkable, 0 wrong.
