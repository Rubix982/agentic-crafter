# Memory brain, batch 1: RAM and CPU in large data jobs, stale data in memory, low-level layout

Sources, fetched 2026-12-29 with plain curl, saved in the skill's sources/ folder (not shipped), cited as whole documents; quotes checked by `agents/researcher/findings/cite-audit/memory_audit.py`, results in `verified.tsv`:
- gregg-use: Brendan Gregg, "The USE Method", https://www.brendangregg.com/usemethod.html
- gregg-cpu: Brendan Gregg, "CPU Utilization is Wrong" (2017), https://www.brendangregg.com/blog/2017-05-09/cpu-utilization-is-wrong.html
- gregg-memflame: Brendan Gregg, "Memory Leak (and Growth) Flame Graphs" (updated 2017), https://www.brendangregg.com/FlameGraphs/memoryflamegraphs.html
- cost: Frank McSherry, Michael Isard, Derek G. Murray, "Scalability! But at what COST?", HotOS 2015, https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf
- drepper: Ulrich Drepper, "What Every Programmer Should Know About Memory", version 1.0 (2007), https://www.akkadia.org/drepper/cpumemory.pdf
- slotin-cache-lines, slotin-aos-soa, slotin-associativity, slotin-prefetching: Sergey Slotin, Algorithms for Modern Hardware, chapter "RAM & CPU Caches", https://en.algorithmica.org/hpc/cpu-cache/ (pages cache-lines, aos-soa, associativity, prefetching)
- esr-packing: Eric S. Raymond, "The Lost Art of Structure Packing", http://www.catb.org/esr/structure-packing/
- kernel-false-sharing: The Linux kernel documentation, "False Sharing", https://docs.kernel.org/kernel-hacking/false-sharing.html
- kernel-cgroup-v2: The Linux kernel documentation, "Control Group v2", memory controller, https://docs.kernel.org/admin-guide/cgroup-v2.html
- go-gc-guide: The Go project, "A Guide to the Go Garbage Collector", https://go.dev/doc/gc-guide
- duckdb-memory: DuckDB, "Memory Management in DuckDB" (2024-07-09), https://duckdb.org/2024/07/09/memory-management.html
- spark-tuning: Apache Spark, "Tuning Spark" (latest docs), https://spark.apache.org/docs/latest/tuning.html
- pg-resource: PostgreSQL documentation (current), "Resource Consumption", https://www.postgresql.org/docs/current/runtime-config-resource.html
- memcache-fb: Rajesh Nishtala et al., "Scaling Memcache at Facebook", NSDI 2013, https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf
- py-datamodel: Python documentation, "Data model", `__slots__`, https://docs.python.org/3/reference/datamodel.html

Recall before reading: experiments/memory-recall/memory.md (M1–M17). Points marked [inferred] are the card author's, not the sources'. Related cards in other brains: style.measure-first (coding), ddia.in-memory-data, ddia.source-of-truth, ddia.stale-reads, sdi.how-stale, bl.cache-modes, kur.requests-and-limits, releaseit.what-piles-up (system design).

### mem.which-resource
- ask: Before tuning anything for speed or memory, which resource is actually the bottleneck (CPU, memory capacity, disk, network), and when %CPU is high, is the processor computing or stalled waiting on memory?
- drives: What to measure first; whether to cut work (instructions) or cut memory traffic (layout, caching, locality); whether autoscaling on %CPU is scaling on the right signal.
- branches:
  - before any tuning -> walk every resource and check its utilisation (time busy), saturation (queued work it cannot serve) and errors; start with the easy ones (CPU saturation, memory capacity saturation, network and disk utilisation) (gregg-use).
  - if utilisation looks low -> it may be an average hiding bursts; a burst can saturate a resource while the long-interval average stays low (gregg-use).
  - for memory capacity -> saturation shows up as anonymous paging or swapping, even while the classic page scanner is idle; in a container, utilisation is usage against the container's cap (gregg-use).
  - if %CPU is high -> it counts cycles stalled on memory as busy; measure instructions per cycle (IPC) with the processor's counters (perf stat); below about 1.0 suggests memory-bound (reduce memory traffic, improve locality), above about 1.0 instruction-bound (cut work); with hyperthreads the stalled cycles may even be usable by another thread (gregg-cpu).
  - when using the 1.0 split -> it is Gregg's rule of thumb, made up from experience; calibrate it for your machine by measuring a known CPU-bound and a known memory-bound workload and taking the midpoint (gregg-cpu).
  - if the machine is a VM -> the counters needed for IPC may not be exposed to guests (gregg-cpu).
- skip when: [inferred] The job already finishes well inside its deadline and budget.
- story: Gregg contrasts what 90% CPU utilisation seems to mean (busy) with what it may really mean (mostly stalled), and says the stalled share he drew is what he typically sees in production; his perf example shows an IPC of 0.78 on a processor that can retire 4 instructions per cycle, about a fifth of its top speed (gregg-cpu).
- source: Brendan Gregg, "The USE Method" and "CPU Utilization is Wrong" [gregg-use, gregg-cpu]
- evidence:
  - "For every resource, check utilization, saturation, and errors." [gregg-use]
  - "A burst of high utilization can cause saturation and performance issues, even though utilization is low when averaged over a long interval." [gregg-use]
  - "can be seen by anonymous paging activity, even though the traditional Unix page scanner may be idle" [gregg-use]
  - "Stalled means the processor was not making forward progress with instructions, and usually happens because it is waiting on memory I/O." [gregg-cpu]
  - "For my above rules, I split on an IPC of 1.0. Where did I get that from? I made it up, based on my prior work with PMCs." [gregg-cpu]
  - "Anyone looking at CPU performance, especially on clouds that auto scale based on CPU, would benefit from knowing the stalled component of their %CPU." [gregg-cpu]

### mem.one-machine-first
- ask: Does this large data job really need a cluster, or would one machine with a good single-threaded or embedded engine (one that streams and spills to disk when the data exceeds RAM) finish it faster and cheaper?
- drives: Cluster or single machine; which engine; whether a scaling result is a real speed-up or overhead that parallelises well; what happens when the data does not fit in memory.
- branches:
  - before adopting a distributed system -> compare it with a competent single-threaded implementation on the same data; COST is the hardware configuration a system needs before it beats that one thread, and many published graph systems never beat it (unbounded COST); some single threads on a 2014 laptop were more than ten times faster than systems on hundreds of cores (cost).
  - when reading a scaling chart -> scaling is not efficiency: a system with heavy but parallelisable overheads scales well and still loses; the programming model (Map-Reduce gives up memory-resident state, Pregel's "think like a vertex"), slower cluster cores and memory, and implementation overheads (garbage collection, bounds checks, copies) all raise COST (cost).
  - if the data is larger than RAM but the result is small (a filter, a group-by with few groups) -> a streaming engine processes it in one pass in little memory (duckdb-memory).
  - if intermediates are large (big joins, sorts, wide aggregations, windows) -> the engine must spill to disk; spilling works but costs I/O, so it is used only when needed (duckdb-memory).
  - when sizing an embedded engine -> DuckDB's memory_limit defaults to 80% of physical RAM and its spill directory to 90% of the free disk; if spilling is disabled, the spill directory is full, or the query cannot spill, the query fails with an out-of-memory error, so size both (duckdb-memory).
  - in every case -> [inferred] a cluster may still be right for availability, an existing ecosystem or data that truly exceeds one machine's disk; the COST authors list these reasons themselves (cost).
- skip when: [inferred] The data is already in a warehouse or cluster that the team runs well, and the job meets its deadline there.
- story: McSherry, Isard and Murray took graph-processing results from SOSP and OSDI papers and reran PageRank and connected components on one laptop thread: for several systems no configuration of any size beat the laptop (cost).
- source: McSherry, Isard and Murray, "Scalability! But at what COST?" [cost]; DuckDB, "Memory Management in DuckDB" [duckdb-memory]
- evidence:
  - "hardware configuration required before the platform outperforms a competent single-threaded implementation" [cost]
  - "many published systems have unbounded COST—i.e., no configuration outperforms the best single-threaded implementation" [cost]
  - "Map-Reduce intentionally precludes memory-resident state in the interest of scalability, leading to substantial overhead for algorithms that would benefit from it." [cost]
  - "it is important to distinguish “scalability” from “efficient use of resources”" [cost]
  - "By default, this is set to 80% of the physical RAM of your system" [duckdb-memory]
  - "While powerful, disk spilling reduces performance – as additional I/O must be performed." [duckdb-memory]
  - "If the memory limit is exceeded and disk spilling cannot be used, either because disk spilling is explicitly disabled, the temporary directory size exceeds the provided limit, or a system limitation means that disk spilling cannot be used for a given query – an out-of-memory error is reported and the query is canceled." [duckdb-memory]

### mem.engine-memory-settings
- ask: For each memory setting in the database or processing engine, is it per operation, per session or per process, and what does the total come to when many queries or tasks run at once?
- drives: work_mem and shared_buffers in PostgreSQL; executor heap and memory fraction in Spark; how records are represented in the JVM; whether a job spills, is evicted or runs out of memory under load.
- branches:
  - PostgreSQL work_mem -> the limit applies to each sort or hash operation, a complex query runs several at once, and several sessions run queries at once, so the total can be many times work_mem; size it against the number of concurrent operations, not against RAM (pg-resource).
  - PostgreSQL hash operations -> may use work_mem times hash_mem_multiplier (default 2.0); if spills are routine and raising work_mem causes memory pressure, raise the multiplier instead (pg-resource).
  - PostgreSQL shared_buffers -> a reasonable start on a dedicated server is 25% of RAM; above 40% is unlikely to help, because PostgreSQL also relies on the operating system's cache (pg-resource).
  - Spark executors -> execution and storage share one region, spark.memory.fraction of (heap − 300 MiB), default 0.6; execution can evict cached blocks down to spark.memory.storageFraction but storage cannot evict execution; the remaining 40% holds user data structures and guards against out-of-memory errors on large records (spark-tuning).
  - JVM records (Spark and any JVM job) -> objects take 2-5x the raw data: about 16 bytes of header per object, about 40 bytes of overhead per String (a 10-character string can take 60 bytes), a wrapper object and pointers per HashMap or LinkedList entry, boxed primitives; prefer arrays of primitives, avoid nested small objects, use numeric IDs instead of string keys, and store cached data serialised (Kryo) when memory is short (spark-tuning).
- skip when: [inferred] A single small database or job whose peak memory is far below the machine's.
- story: [inferred] The common failure is a work_mem raised to make one report fast, which is then multiplied by every hash join of every concurrent session at peak; PostgreSQL's documentation warns of exactly this multiplication (pg-resource).
- source: PostgreSQL documentation, "Resource Consumption" [pg-resource]; Apache Spark, "Tuning Spark" [spark-tuning]
- evidence:
  - "Therefore, the total memory used could be many times the value of work_mem; it is necessary to keep this fact in mind when choosing the value." [pg-resource]
  - "The default value is 2.0, which makes hash-based operations use twice the usual work_mem base amount." [pg-resource]
  - "a reasonable starting value for shared_buffers is 25% of the memory in your system" [pg-resource]
  - "spark.memory.fraction expresses the size of M as a fraction of the (JVM heap space - 300MiB) (default 0.6)." [spark-tuning]
  - "Storage may not evict execution due to complexities in implementation." [spark-tuning]
  - "Thus a 10-character string can easily consume 60 bytes." [spark-tuning]
  - "Consider using numeric IDs or enumeration objects instead of strings for keys." [spark-tuning]

### mem.access-pattern
- ask: Does the hot loop read memory in the order it is laid out, using every byte of each 64-byte cache line it pulls in, or does it jump around (pointer chasing, column-wise walks, power-of-two strides) so that most of the time is spent waiting on memory?
- drives: Loop order; array layout (rows or columns, structure of arrays or array of structures); whether to transpose or block a computation; array sizes and strides; whether a pointer-based structure should become an array.
- branches:
  - in every case -> memory moves in cache lines, 64 bytes on most machines; touching one byte fetches its 63 neighbours, so a loop that uses one value per line pays for the whole line (slotin-cache-lines, drepper).
  - if access is sequential or a simple stride -> the hardware prefetcher hides most of the latency; it only detects simple patterns, so random or pointer-chasing access pays the full trip to memory each time (slotin-prefetching).
  - for the cost of a miss -> on Drepper's Pentium M figures, an L1 hit is about 3 cycles, L2 about 14 and main memory about 240; the numbers differ on today's chips, the ratios are the point (drepper).
  - if a loop walks a matrix against its layout -> reorder the loops, or transpose one operand first: in Drepper's matrix multiplication, transposing cut the time to 23.4% of the original (a 76.6% speed-up) even counting the copy; working in cache-sized blocks and then SIMD brought it to under 10% (drepper).
  - choosing structure of arrays or array of structures -> group the data that is read at the same time: if a loop reads one or two fields of many records, separate arrays per field win; if it needs all fields of each record, keeping each record together wins, and Slotin's benchmark shows the field-per-array layout losing badly there (slotin-aos-soa).
  - if array dimensions or strides are large powers of two -> many addresses map to the same cache sets and the cache behaves as if it were a fraction of its size; Slotin's binary search over 2^20 elements took about 360 ns per query against about 300 ns for 2^20 + 123; avoid iterating in powers of two, or make the last dimension slightly different in size (slotin-associativity).
- skip when: [inferred] The data fits in the L1 or L2 cache, or the code is not on the hot path (measure first: mem.which-resource).
- story: Drepper's matrix multiplication: the arithmetic never changed, and the time fell to about a tenth through memory layout alone, from 318 MFLOPS to 3.35 GFLOPS (drepper).
- source: Ulrich Drepper, "What Every Programmer Should Know About Memory" [drepper]; Sergey Slotin, Algorithms for Modern Hardware [slotin-cache-lines, slotin-aos-soa, slotin-associativity, slotin-prefetching]
- evidence:
  - "On most architectures, the size of a cache line is 64 bytes, meaning that all memory is divided in blocks of 64 bytes, and whenever you request (read or write) a single byte, you are also fetching all its 63 cache line neighbors whether your want them or not." [slotin-cache-lines]
  - "Hardware prefetching is smart enough for most use cases, but it only detects simple patterns." [slotin-prefetching]
  - "Through the simple transformation of the matrix we can achieve a 76.6% speed-up!" [drepper]
  - "The 1000 non-sequential accesses really hurt." [drepper]
  - "The solution is usually simple: avoid iterating in powers of two, make the last dimensions of multi-dimensional arrays a slightly different size" [slotin-associativity]
  - "It is often beneficial to group together the data you need to fetch at the same time: preferably, on the same or, if that isn’t possible, neighboring cache lines." [slotin-aos-soa]
  - "programmers just love using powers of two when indexing arrays" [slotin-associativity]
  - "binary searching over arrays of size $2^{20}$ takes about ~360ns per query while searching over arrays of size $(2^{20} + 123)$ takes ~300ns" [slotin-associativity]

### mem.struct-layout
- ask: When millions of records sit in memory, how much of each one is padding, object header or per-object overhead, and does the language let you (or its compiler) reorder fields to remove it?
- drives: Field order in C, C++, Go and Swift structs; whether to trust Rust's layout; per-instance overhead in Python and the JVM; tooling to see the layout; how many records fit in RAM or cache.
- branches:
  - in C-like languages -> the compiler aligns each field to its own size and pads after smaller fields; reorder by decreasing alignment (pointers and 8-byte fields first, then 4-, 2- and 1-byte fields): Raymond's char, pointer, short struct drops from 24 to 16 bytes; reordering does not always save space, so check (esr-packing).
  - when reordering -> keep related and co-accessed fields together, for readability and because fields read together should share a cache line; a mechanical sort by size can hurt both (esr-packing).
  - by language -> Go and Swift follow C and do not reorder fields; Rust may reorder fields and leaves padding unspecified unless the struct is marked repr(C), so let its compiler optimise; JVM object layout is implementation-defined (esr-packing).
  - to see the layout -> clang's -Wpadded reports padding, pahole (shipped with gdb) shows holes and cache-line boundaries, and a static_assert on sizeof catches a struct that grew (esr-packing).
  - in Python -> many small instances each carry a __dict__; __slots__ removes it and can save significant space and speed up attribute access (py-datamodel).
  - on the JVM -> each object has a header of about 16 bytes and collections add a wrapper object per entry, so arrays of primitives beat collections of small objects (spark-tuning).
- skip when: [inferred] Few instances (thousands, not millions), or a struct that must match an external binary format exactly.
- story: Raymond's cvs-fast-export held hundreds of thousands of C struct instances and died with out-of-memory errors on large repositories; reordering struct members cut its working set by about 40%, and he wrote the essay because the technique had been "more than half forgotten" (esr-packing).
- source: Eric S. Raymond, "The Lost Art of Structure Packing" [esr-packing]; Python "Data model" [py-datamodel]
- evidence:
  - "The simplest way to eliminate slop is to reorder the structure members by decreasing alignment." [esr-packing]
  - "Our repack transformation drops the size from 24 to 16 bytes." [esr-packing]
  - "in my case I was able to cut the working-set size by around 40%" [esr-packing]
  - "Note that reordering is not guaranteed to produce savings." [esr-packing]
  - "A clumsy, mechanical reordering of your structure can harm readability." [esr-packing]
  - "Go hews to the C philosophy and does not reorder fields. Rust makes the opposite choice; by default, its compiler may reorder structure fields." [esr-packing]
  - "The clang compiler has a -Wpadded option that causes it to generate messages about alignment holes and padding." [esr-packing]
  - "The space saved over using __dict__ can be significant." [py-datamodel]

### mem.false-sharing
- ask: Do threads write to data that sits on the same cache line as data other threads read or write, so that adding threads or cores makes the program slower instead of faster?
- drives: Where hot counters, locks and flags live; padding and alignment of shared structures; per-thread or per-CPU counters; which profiler to run when scaling stalls.
- branches:
  - when it hurts -> two conditions: data shared by many CPUs, and at least one writer (write/write or write/read); the variables need not be related, any two that share a line will do (kernel-false-sharing).
  - common patterns -> a lock in the same line as the data it protects (once a deliberate optimisation on small machines, now harmful under contention), small global variables grouped together, and fields of a big structure that happen to sit together (kernel-false-sharing).
  - mitigations -> put hot written data on its own cache line (costs memory); re-lay out the structure (may create new sharing elsewhere); read before writing (test the bit, then set it) so unchanged values are not written; keep per-CPU or per-thread counters and fold them into the global value less often (kernel-false-sharing).
  - in your own structs -> arrange data so tight loops read from one cache line and write to another; this can contradict grouping related fields, and the access pattern decides (esr-packing).
  - to find it -> perf c2c reports the cache lines with the most contended hits and the code touching them; pahole maps offsets to fields (kernel-false-sharing).
  - in every case -> it does not always need fixing; it grows with core count, so check hot paths on the largest machines you deploy to (kernel-false-sharing).
- skip when: [inferred] Single-threaded code, or data written only at start-up; the kernel docs add rarely used structures and cold paths (kernel-false-sharing).
- story: A layout change to the mmap_lock semaphore inside the kernel's mm_struct caused a performance regression that Linus Torvalds analysed; many kernel patches since have separated hot fields (kernel-false-sharing).
- source: Linux kernel documentation, "False Sharing" [kernel-false-sharing]
- evidence:
  - "In the concurrent accesses to the data, there is at least one write operation: write/write or write/read cases." [kernel-false-sharing]
  - "lock (spinlock/mutex/semaphore) and data protected by it are purposely put in one cache line." [kernel-false-sharing]
  - "Replace ‘write’ with ‘read’ when possible, especially in loops." [kernel-false-sharing]
  - "False sharing does not always need to be mitigated." [kernel-false-sharing]
  - "False sharing hurting performance cases are seen more frequently with core count increasing." [kernel-false-sharing]
  - "you should arrange your data so that reads come from one cache line and writes go to another in your tighter loops." [esr-packing]

### mem.runtime-and-container-limits
- ask: Does the language runtime (its garbage collector) know the container's memory limit, and when memory runs short, what happens: throttling, an OOM kill, or a collector that runs constantly and stalls the program?
- drives: GOGC and GOMEMLIMIT for Go services; memory.high versus memory.max in cgroups; headroom between the runtime's limit and the container's; how to tell whether a service needs more memory.
- branches:
  - Go's GOGC -> it trades CPU for memory: doubling GOGC doubles heap overhead and roughly halves GC CPU cost; a rare transient heap spike forces GOGC low for the whole run if the container is tight (go-gc-guide).
  - Go's memory limit (GOMEMLIMIT, since 1.19) -> use it when the program owns a fixed memory reservation such as a container limit, leaving 5-10% headroom for memory the runtime does not see; it is soft, and near it the GC is capped at about 50% of CPU, so a limit set too low slows the program by up to about 2x instead of stalling it (go-gc-guide).
  - when not to use it -> not in environments you do not control (a CLI or desktop tool whose memory grows with its input), not with GOGC off when sharing memory with other programs, and not to avoid out-of-memory when already near the limit, which swaps an OOM risk for a severe slowdown; raise the limit or lower GOGC instead (go-gc-guide).
  - cgroup v2 memory.max -> the hard limit; when usage cannot be reduced below it, the OOM killer runs in the cgroup (kernel-cgroup-v2).
  - cgroup v2 memory.high -> a throttle: over it the group is slowed and reclaimed, the OOM killer is never invoked, and a management agent can react; the kernel docs call it the main mechanism for controlling memory use (kernel-cgroup-v2).
  - judging whether a workload needs more memory -> usage alone does not say (a job streaming network data to files can fill memory with cache and run as well with little); the docs say a measure of memory pressure is needed, and the memory.pressure file reports pressure stall information (kernel-cgroup-v2).
- skip when: [inferred] A process with ample memory on a machine it has to itself.
- story: The Go guide's example workload: rare transient heap spikes meant GOGC could not go above 100 in a container with a bit over 60 MiB, wasting memory between spikes, and the spikes could still cause out-of-memory failures; Go 1.19 added a memory limit for this case (go-gc-guide).
- source: The Go project, "A Guide to the Go Garbage Collector" [go-gc-guide]; Linux kernel documentation, "Control Group v2" [kernel-cgroup-v2]
- evidence:
  - "The key takeaway is that doubling GOGC will double heap memory overheads and roughly halve GC CPU cost, and vice versa." [go-gc-guide]
  - "In this case, a good rule of thumb is to leave an additional 5-10% of headroom to account for memory sources the Go runtime is unaware of." [go-gc-guide]
  - "This limit is currently set at roughly 50%, with a 2 * GOMAXPROCS CPU-second window." [go-gc-guide]
  - "In many cases, an indefinite stall is worse than an out-of-memory condition, which tends to result in a much faster failure." [go-gc-guide]
  - "This effectively replaces an out-of-memory risk with a risk of severe application slowdown" [go-gc-guide]
  - "Going over the high limit never invokes the OOM killer and under extreme conditions the limit may be breached." [kernel-cgroup-v2]
  - "Determining whether a cgroup has enough memory is not trivial as memory usage doesn’t indicate whether the workload can benefit from more memory." [kernel-cgroup-v2]

### mem.stale-cache-entries
- ask: When the source of truth changes, how does every cached copy find out, and what stops a slow reader from writing an old value back into the cache after the invalidation?
- drives: Delete or update on write; how invalidations reach every cache (and every process with its own in-memory copy); leases or tokens on cache fills; whether readers may get a value marked stale; protecting the database from a herd of misses on one hot key.
- branches:
  - on write -> update the database, then delete the cache entry rather than writing the new value into it; deletes are idempotent and the cache is not the source of truth (memcache-fb).
  - if two fills can race (a reader fetched the old row before the write, and sets it after the delete) -> a stale set; give each miss a lease token bound to the key, invalidate the token on delete, and refuse a set whose token is no longer valid (memcache-fb).
  - if one key is read and written heavily -> a thundering herd of misses hits the database; hand out at most one lease per key per interval (10 seconds at Facebook) and tell other readers to wait briefly; peak database load on such keys fell from 17K to 1.3K queries per second (memcache-fb).
  - if a reader can tolerate slightly old data -> return the recently deleted value marked as stale instead of making it wait (memcache-fb).
  - if invalidations must reach many caches -> derive them from the database's commit log (Facebook's mcsqueal daemons) rather than from each application server (memcache-fb).
  - if each process keeps its own in-memory cache -> [inferred] a write invalidates at most the copy in the process that handled it; the others serve the old value until their TTL ends, so either broadcast invalidations to every process or keep TTLs as short as the staleness the product allows (sdi.how-stale).
- skip when: [inferred] Data that never changes after it is written (content-addressed or versioned keys), or a single process with a single cache.
- story: Facebook's look-aside memcache, handling billions of requests per second, added leases to memcached to stop stale sets and thundering herds, and deploys an invalidation daemon on every database that reads committed SQL and broadcasts the deletes to every frontend cluster in the region (memcache-fb).
- source: Nishtala et al., "Scaling Memcache at Facebook" [memcache-fb]
- evidence:
  - "We choose to delete cached data instead of updating it because deletes are idempotent." [memcache-fb]
  - "Each daemon inspects the SQL statements that its database commits, extracts any deletes, and broadcasts these deletes to the memcache deployment in every frontend cluster in that region." [memcache-fb]
  - "A stale set occurs when a web server sets a value in memcache that does not reflect the latest value that should be cached." [memcache-fb]
  - "Without leases, all of the cache misses resulted in a peak database query rate of 17K/s. With leases, the peak database query rate was 1.3K/s." [memcache-fb]
  - "Applications that can continue to make forward progress with stale data do not need to wait for the latest value to be fetched from the databases." [memcache-fb]

### mem.growth-or-leak
- ask: When a running process's memory keeps growing, is it growth (a cache, buffer or setting that is too large) or a leak (memory never released), and how do you find the code path on a production process without stopping or slowing it badly?
- drives: Which tool to reach for; whether to restart and instrument or trace live; what to look at first (configuration before code).
- branches:
  - first -> rule out growth by configuration (cache sizes, buffers, pool sizes) from the application's and the system's own figures; leaks are harder (gregg-memflame).
  - if the process can be restarted under instrumentation -> Valgrind memcheck finds leaks precisely but runs 20-30 times slower or more; tcmalloc's heap profiler is faster but can still be over 5 times slower (gregg-memflame).
  - if it must stay up -> trace live with low-overhead events: brk() and mmap() calls and page faults show which code paths grow the heap or touch new memory; allocator tracing (malloc and free) is more direct but costly at millions of calls per second (gregg-memflame).
  - reading the result -> the brk, mmap and page-fault views show growth of any cause, including leaks, but cannot separate leaks on their own; follow up on the paths they point to (gregg-memflame).
  - in garbage-collected runtimes -> [inferred] a "leak" is usually a reference kept alive (an unbounded cache or map, a listener never removed); compare heap profiles taken some time apart (pprof in Go, tracemalloc in Python) and look at what grew; as the heap grows the GC also burns more CPU (gregg-memflame).
- skip when: [inferred] Memory that rises and then flattens at a stable plateau under steady load.
- story: Gregg's opening: memory is steadily growing, GC is working harder, and the process is heading for paging or the OOM killer; you want a look before either happens, on the live process (gregg-memflame).
- source: Brendan Gregg, "Memory Leak (and Growth) Flame Graphs" [gregg-memflame]
- evidence:
  - "This could either be memory growth due to a misconfig, or a memory leak due to a software bug." [gregg-memflame]
  - "For some applications, performance can begin to degrade as garbage collection works harder, consuming CPU." [gregg-memflame]
  - "This can cause the application to run 20-30 times slower, or more." [gregg-memflame]
  - "The brk(), mmap(), and page fault approaches can't separate out leaks directly, which require further analysis. However, their advantage is that their overhead should be very low, making them suitable for live production application analysis." [gregg-memflame]
