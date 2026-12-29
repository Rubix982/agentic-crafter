---
name: memory-brain
description: Memory and CPU use in large data jobs and long-running services, with the improvements that are often missed. Which resource is the bottleneck (the USE method) and why high %CPU can mean stalled on memory (instructions per cycle); whether a job needs a cluster or one machine with an engine that spills to disk (COST, DuckDB); memory settings that multiply under load (PostgreSQL work_mem and shared_buffers, Spark's unified memory, JVM object overhead); cache lines, prefetching, access order, structure of arrays versus array of structures, power-of-two strides; struct padding and field order in C, Go, Rust, the JVM and Python's __slots__; false sharing between threads; garbage collectors in containers (Go's GOGC and GOMEMLIMIT, cgroup memory.high and memory.max, the OOM killer); stale data in caches (delete on write, leases, thundering herds, invalidation from the commit log); telling memory growth from a leak on a live process. From Brendan Gregg, Drepper, Slotin, Raymond, McSherry et al., Facebook's memcache paper and the Linux, Go, PostgreSQL, Spark, DuckDB and Python docs, every quote checked. Use when a data job or service is slow, runs out of memory, is killed in its container, scales badly with more threads or machines, serves stale cached data, or keeps growing in memory, and when choosing data layouts or memory settings for large data.
---

# Memory brain

Cards on memory and CPU use, each with its question, what it drives, if → then branches, when to skip it, a story from the source, and quotes checked against the saved document. Nine cards as of 2026-12-29 (`index | wc -l` for the current count).

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables.
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top cards for a memory or CPU question.
- `show ID...`: the whole card, then where each quote was checked.
- `page DOC`: the saved source, if it is on this machine; otherwise its URL and the recorded checks.

## Workflow

1. **Answer from the user's situation first**: their job, data size, language, machine or container, and what they observed. The cards check that answer; they do not replace it.
2. **Find the bottleneck before changing anything** (mem.which-resource). If they have only a %CPU figure, ask for instructions per cycle or another measure before advising on code.
3. **Read the index and `show` the cards the symptom points to**:
   - slow, or not faster with more machines → mem.one-machine-first, mem.access-pattern;
   - slower with more threads → mem.false-sharing;
   - out of memory, killed, or slow near a limit → mem.engine-memory-settings, mem.runtime-and-container-limits;
   - too many records in RAM → mem.struct-layout, mem.engine-memory-settings;
   - wrong or old values → mem.stale-cache-entries;
   - memory that keeps rising → mem.growth-or-leak.
4. **Give numbers with their source and their age**: Drepper's latencies are for a 2007 Pentium M, and Gregg's IPC split of 1.0 is a rule of thumb he says he made up. Say so, and tell the user how to measure their own.
5. **Prefer a check the user can run** (a `perf stat` line, a `sizeof` or `static_assert`, a setting to read back) over a claim.
6. Put the sources of the points the cards changed in one closing line; do not name the brain or the cards in the answer.

## Limits

- Nine cards from web sources and papers; the user's library has no book on memory or CPU performance. Drepper's paper is from 2007 and its cycle counts are for one old processor; the ratios hold, the numbers do not.
- Recall before reading (R-194): of 17 claims written from memory, 12 were supported, 4 partly (Drepper's table has no L3 figure; structure of arrays loses when every field is read; the garbage-collected-language and NumPy parts of two claims are not in these sources) and 1 could not be checked (per-process caches); none was wrong. The cards add the sources' specifics and corrections more than new ideas.
- Not yet tested on answers: no comparison exists of answers written with and without these cards.
- Covers CPU caches and RAM, engines and runtimes. GPU memory (T-046), agent memory (T-047) and SIMD, branchless code and reading the compiler's output (T-048) are planned as later batches.
