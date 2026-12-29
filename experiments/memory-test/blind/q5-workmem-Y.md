**Your colleague is wrong.** "1 GB out of 64 GB" assumes PostgreSQL uses work_mem once for the whole server. It doesn't.

**Why 1 GB is too much**

work_mem is the limit for **each sort or hash step in a query**, not for each server or each connection:

- One complex query can run several sorts and hash joins at the same time, and each one can use up to work_mem.
- Hash steps can use work_mem × `hash_mem_multiplier`. The default multiplier is 2.0, so each hash join can now take **2 GB**.
- Every parallel worker gets its own allowance too.
- Across 200 connections the PostgreSQL docs warn that "the total memory used could be many times the value of work_mem."

Some rough peak-hour arithmetic: 40 active queries × 2 hash joins × 2 GB = 160 GB on a 64 GB machine. Even 60 concurrent queries with one large sort each would fill the box.

work_mem is a ceiling, not memory set aside up front. That's why things looked fine off-peak and only broke when many large sorts and hashes happened at once.

Each OOM kill was also worse than one failed query. When the kernel kills a backend, the postmaster restarts every connection and runs crash recovery, so the whole server goes down briefly.

**What to set**

1. **Size the global value for concurrency, not total RAM:**
   ```
   work_mem ≈ (RAM − shared_buffers − OS cache/overhead) / (peak active queries × ~3 operations × 2 for hash)
            ≈ (64 − 16 − 16) GB / (50 × 3 × 2) ≈ 100 MB
   ```
   Round down and start at **`work_mem = 32MB`–`64MB`**. Keep `shared_buffers` at about 16 GB: the docs suggest 25% of RAM as a starting point and say more than 40% rarely helps. Don't forget `maintenance_work_mem` × the number of autovacuum workers.

2. **Give the report its own setting:**
   ```sql
   ALTER ROLE reporting SET work_mem = '1GB';
   -- or inside the report's transaction:
   SET LOCAL work_mem = '1GB';
   ```
   That way one session gets the big allowance, not 200. Check that it's actually needed: run `EXPLAIN (ANALYZE, BUFFERS)` on the report and look for `Sort Method: external merge  Disk: …kB`. Size the setting to that disk figure; it may well be under 1 GB.

3. **Make running out of memory fail safely.** The PostgreSQL docs recommend `vm.overcommit_memory = 2` with a suitable `vm.overcommit_ratio`. Then a request for too much memory makes one query fail with an error, instead of the OOM killer taking down the server. Also protect the postmaster with `oom_score_adj`, as the docs describe.

4. **Reduce how many queries run at once.** With 200 connections, a pooler such as PgBouncer in transaction mode usually cuts the number of active backends to a few dozen. That shrinks the multiplier directly.

**Checks you can run**

- `dmesg -T | grep -i oom`: confirms the killed processes were postgres backends, and how big they were.
- At peak: `SELECT count(*) FROM pg_stat_activity WHERE state = 'active';`. This is the real concurrency figure for the formula above.
- `log_temp_files = 0`: logs every query that spills to disk. If spills become frequent after lowering work_mem, raise it step by step. If the spills are mostly hash joins, raise `hash_mem_multiplier` rather than work_mem.
- `SHOW work_mem;` from both a normal session and the reporting role, to confirm each gets the value you meant.

Sources: PostgreSQL 16 docs, "Resource Consumption" (work_mem, hash_mem_multiplier, shared_buffers) and "Managing Kernel Resources" (overcommit, OOM handling).