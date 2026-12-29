**You're right. Your colleague is wrong, and the OOM kills are the expected result.**

## Why 1 GB is dangerous

`work_mem` is **not** a per-server or per-connection limit. It applies to **each sort or hash operation** in a query plan:

- One complex query can have 5–10 sort and hash nodes, each allowed up to `work_mem`.
- Hash operations can use `work_mem × hash_mem_multiplier`. The multiplier defaults to 2.0 in PG 15+, so each hash can take **2 GB**.
- **Each parallel worker** gets its own allowance. With the default of 2 workers per gather, that roughly triples the total.
- Multiply all of that by **200 connections**.

A rough peak-hour estimate: 50 active queries × 3 memory-hungry nodes × 1–2 GB is **150–300 GB** of potential demand on a 64 GB box. You'll rarely hit the theoretical maximum. But at peak, enough queries that used to spill harmlessly to disk now try to hold everything in RAM, and the kernel kills a backend. The postmaster then restarts *all* sessions and runs crash recovery, so a single OOM takes the whole server down.

## What to set

**1. Global `work_mem`: back to something modest.** A common rule of thumb:

```
work_mem ≈ (RAM − shared_buffers) / (max_connections × 2–3)
         ≈ (64 GB − 16 GB) / (200 × 3) ≈ 80 MB
```

Start at **32–64 MB**, which is still 8–16× the default of 4 MB.

```sql
ALTER SYSTEM SET work_mem = '32MB';
SELECT pg_reload_conf();
```

**2. Give the monthly report its big memory locally, not globally.** Use any of these:

```sql
-- in the report's transaction
BEGIN;
SET LOCAL work_mem = '1GB';
-- report query
COMMIT;

-- or for a dedicated reporting role
ALTER ROLE reporting SET work_mem = '1GB';
```

The report gets its speed and everyone else stays safe.

**3. Tune based on evidence, not guesses.**
- Set `log_temp_files = 0` to log queries that spill to disk, and raise `work_mem` only if real workloads spill often.
- Run `EXPLAIN (ANALYZE, BUFFERS)` on the report. `Sort Method: external merge Disk: …` tells you how much memory it actually needs. It may be 200 MB, not 1 GB.

## Hardening against future OOM kills

- **Reduce connections.** Put PgBouncer in front and lower `max_connections`. 200 mostly idle backends is a risk multiplier, and active work rarely benefits beyond about 2–4× CPU cores.
- **Disable memory overcommit**, as the PostgreSQL docs recommend: `vm.overcommit_memory = 2` with a suitable `vm.overcommit_ratio`. Postgres then gets a clean "out of memory" error in one query instead of a kernel kill that restarts the cluster.
- **Protect the postmaster.** Set `oom_score_adj = -1000` for the postmaster, and `PG_OOM_ADJUST_FILE` so child backends stay killable. The systemd unit packaged by most distributions handles this.
- **Check the rest of the memory budget:** `shared_buffers` (~25% of RAM), `maintenance_work_mem` × autovacuum workers, and the OS page cache all compete for the same 64 GB.

## Summary

`work_mem` is a per-operation budget multiplied across nodes, workers, and connections. Keep it at 32–64 MB globally, set 1 GB only for the report session, and add pooling and overcommit protection so one heavy query can't take down the server.