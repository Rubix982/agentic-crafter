The heap profile is accurate, but it only shows part of the picture. Going to 4 GiB would probably stop the kills, but it's mostly paying for garbage-collector headroom you can control instead.

**What's going on**

- **pprof shows only live heap.** Its in-use figure is the memory still in use after the last completed garbage collection (GC). With the default `GOGC=100`, Go lets the heap grow to about twice that (plus stacks and globals) before it collects again. So 1.1 GB live means the heap is allowed to reach about 2.2 GB. That is already over 2 GiB (2.15 GB), before you count goroutine stacks, runtime metadata, fragmentation and any cgo memory.
- **Go doesn't know about the container limit** unless you tell it. When the cgroup's hard limit (`memory.max`) is hit and the kernel can't reclaim enough, it OOM-kills the pod. There's no warning and no extra GC effort first.
- **Your profiles probably weren't taken at the peak.** During a spike there are more requests in flight, more buffered request bodies and more goroutines. The live heap then is likely above 1.1 GB.

**What I'd do**

1. **Confirm it during a spike:**
   - Run with `GODEBUG=gctrace=1`. Each line reads `X->Y->Z MB, N MB goal`. If the goal gets close to 2,000 MB, that's your answer.
   - Export these from `runtime/metrics`: `/gc/heap/goal:bytes`, `/memory/classes/total:bytes`, stack memory and goroutine count. Chart them next to the container's working set.
2. **Set `GOMEMLIMIT` to about 1.8 GiB** (needs Go 1.19 or later). The Go GC guide advises 5–10% headroom for memory the runtime can't see. Leave `GOGC` at 100. Near the limit the GC then collects more often, instead of aiming for a 2.2 GB heap. To keep it in step with the pod spec, pass `limits.memory` in through the downward API and call `debug.SetMemoryLimit(0.9 * limit)` at startup.
3. **Remember the limit is soft.** If the live heap itself gets near 1.8 GiB, the GC runs almost constantly (it's capped at about 50% of CPU). You'd swap an OOM kill for a slowdown of up to about 2x. So also cap the peak live heap. In an API it grows with concurrency, which is why spikes are where it breaks:
   - Limit requests in flight with a semaphore, and return 429 or 503 when it's full.
   - Cap request body sizes.
   - Stream large payloads instead of buffering them.
4. **Rule out a leak.** "Every few days" could mean spikes, or memory slowly creeping up. Plot the live heap after each GC, and the goroutine count, over a week. If the floor rises between spikes:
   - Compare two heap profiles taken a day apart with `go tool pprof -diff_base`.
   - Check the goroutine profile.
   - The usual causes are leaked goroutines and maps or caches with no size limit.

**On going to 4 GiB**

It's a reasonable stopgap while you do the above, but not a fix:
- It doubles the memory reserved for every pod, mostly to cover GC headroom.
- Go still won't know the limit, so the heap target stays at twice live. A bigger spike or a slow leak brings the kills back.
- More memory use alone doesn't show the pod needs more. The kernel docs say to judge by memory pressure (cgroup v2's `memory.pressure` file), not by how much is used.

With `GOMEMLIMIT` set and a cap on concurrent requests, 2 GiB is quite likely enough. The `gctrace` output from one spike will tell you.

Sources: the Go project's "A Guide to the Go Garbage Collector" (GOGC and GOMEMLIMIT trade-offs, 5–10% headroom, the 50% GC cap); the Linux kernel's Control Group v2 docs (`memory.max` and the OOM killer, memory pressure); Brendan Gregg, "Memory Leak (and Growth) Flame Graphs".