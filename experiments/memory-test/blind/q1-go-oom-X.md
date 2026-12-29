**What's going on**

The heap profile isn't measuring what the OOM killer measures.

1. **GC headroom is the most likely cause.** pprof `inuse_space` shows *live* heap as of the last GC. With the default `GOGC=100`, the runtime lets the heap grow to about 2× live before collecting. So 1.1 GB live can mean about 2.2 GB of heap just before a GC, which exceeds 2 GiB (2.147 GB). Nothing is leaking; Go just doesn't know there's a ceiling.
2. **Non-heap memory isn't in the profile.** That includes goroutine stacks (traffic spikes create many goroutines), runtime metadata, fragmentation, freed pages not yet returned to the OS, cgo/C allocations, and tmpfs/`emptyDir: Memory` volumes. All of it counts against the cgroup.
3. **Sampling timing.** You see profiles from when you happened to look, not from the moment of the kill. Peak live heap during a spike may be well above 1.1 GB.
4. **Go ignores the container memory limit unless told.** Recent Go versions read the cgroup CPU limit for `GOMAXPROCS`, but not the memory limit.

The real problem is that memory scales with in-flight work, and nothing bounds in-flight work.

**What I'd do**

1. **Confirm where the gap is.** Export runtime metrics (`/memory/classes/...` or Prometheus `go_memstats_*`): heap in-use, idle-minus-released, stack in-use, total `sys`, goroutine count. Graph them against `container_memory_working_set_bytes`. You'll likely see total heap sawtoothing up to about 2× live right before kills. Check `kubectl describe pod` and node `dmesg` to confirm it's your Go process being killed.
2. **Set `GOMEMLIMIT`** to about 80–90% of the limit, e.g. `GOMEMLIMIT=1750MiB`. You can derive it from the downward API or use `KimMachineGun/automemlimit`. The GC then works harder as it nears the ceiling instead of overshooting it. This is nearly free and probably stops most kills.
3. **Bound concurrency.** `GOMEMLIMIT` is a soft limit. If live heap genuinely approaches it, the GC will thrash and you'll OOM anyway, just more slowly. So:
   - Cap in-flight requests with a semaphore middleware, and shed load (429/503) when saturated.
   - Cap body sizes with `http.MaxBytesReader`.
   - Stream large payloads instead of buffering them.
   - Set server and client timeouts so slow requests don't pile up goroutines.
4. **Reduce per-request allocation.** Look at the `alloc_space` profile, not just `inuse`. The biggest allocators drive both peak live heap and GC frequency. `sync.Pool` and avoiding `io.ReadAll` on large bodies are typical wins.
5. **Get profiles from the spike itself.** Use continuous profiling (Pyroscope, Parca, or a cron that grabs heap and goroutine profiles when RSS crosses a threshold).

**On raising the limit to 4 GiB**

It's an acceptable stopgap, but not a fix:

- Without `GOMEMLIMIT`, Go still doesn't know about the limit.
- If memory scales with traffic, a bigger spike just hits the new ceiling.
- You'd pay double memory per pod for headroom that's mostly uncollected garbage.

I'd ship `GOMEMLIMIT` plus a concurrency limiter first. That's an env var and a small middleware, and it will very likely make 2 GiB sufficient. For capacity beyond that, scale out with an HPA rather than growing pods. Set memory request equal to limit so the scheduler reserves what you actually use.