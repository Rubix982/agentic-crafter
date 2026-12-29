You didn't include the function, so I'm assuming the usual shape: `float s = 0; for (size_t i = 0; i < n; ++i) s += a[i];`. If yours is different (for example it adds into `*out` or calls something in the loop), run the check below before trusting this.

**What's stopping it: permission, not effort.** Your code says `((s + a0) + a1) + a2…`, in that order. A SIMD version keeps 8 partial sums and adds them together at the end. That changes the order, and float addition isn't associative, so the result can change in the last bits. The compiler won't change your result without permission, so it won't vectorise a float sum.

That explains why -O3 does nothing. -O3 makes the compiler more willing to vectorise when it's allowed to, and here it isn't allowed. The same loop over `int` vectorises.

So the loop is one dependency chain. Each add waits for the previous one, about 3–4 cycles each on recent x86, while the core could be doing several 8-wide adds per cycle.

There's a second, smaller issue. Without `-march`, the compiler only uses 128-bit SSE2 instructions. So even once the loop vectorises you get 4 lanes, not AVX2's 8. Use `-march=native` only if the binary runs on the machine that built it.

**Is -ffast-math the fix?** It works, but it changes far more than this loop needs:
- It turns on `-ffinite-math-only`, which lets the compiler assume no NaNs or infinities. `std::isnan` checks can be removed and NaN handling elsewhere in the file can quietly break.
- With GCC on x86, linking with it can also make the whole process round tiny values (denormals) to zero.

Narrower options, in order of preference:
1. **Allow reordering for this loop only:** put `#pragma omp simd reduction(+:s)` on the loop and compile with `-fopenmp-simd`. That flag only enables the SIMD pragmas, not the OpenMP runtime.
2. **Allow it for one file:** `-fassociative-math -fno-signed-zeros -fno-trapping-math`. LLVM documents this subset as enough to vectorise float sums.
3. **Write the reordering yourself:** keep 8–16 separate partial sums (`acc[j] += a[i+j]`) and add them at the end. This needs no flags, the compiler can vectorise it, and the answer doesn't depend on the flags. With fast-math, the order (and so the result) changes with `-march`.

All three change the last bits compared with the plain loop, usually making the sum slightly more accurate. If you need the same bits every time, use option 3, or add up in `double`.

**Check, don't guess:**
- GCC: `-O3 -fopt-info-vec-missed`. Clang: `-Rpass-missed=loop-vectorize -Rpass-analysis=loop-vectorize`. Clang names the reason directly: it can't prove that reordering the floating-point additions is safe.
- In the assembly (godbolt.org), `addss` means scalar and `addps`/`vaddps` means vectorised.

**What to expect for a "large" array:** if it's much bigger than the cache, the vector loop will be limited by memory bandwidth. You'll still gain a lot over one 4-cycle chain, but not 8–16×. Data already in cache gains much more. To check, run `perf stat` and read instructions per cycle. Gregg's rough rule (his own estimate) is that below about 1.0 the loop is waiting on memory.

When you time it:
- Print the sum, or the compiler may delete the loop.
- Run once to warm the cache before measuring.
- Repeat runs: ±5% is normal noise for a short run on a laptop.

Sources: LLVM "Auto-Vectorization in LLVM"; GCC "Options That Control Optimization"; Slotin, *Algorithmica* (compilation, SIMD, throughput, benchmarking); Gregg, "CPU Utilization is Wrong". The 3–4-cycle add latency, the denormal point and the OpenMP pragma come from my general knowledge, not those sources.