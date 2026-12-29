**Why it got slower**

A branch the processor predicts correctly costs almost nothing. A mispredicted one throws away the pipeline, which costs about 15–20 cycles. Whether it's predicted depends on your data, not on your code. Branchless code removes the misprediction, but you pay for it in two ways. It always does the work of both sides. And the select (`cmov`) joins the chain of your running sum, so each iteration waits for the one before.

So the answer depends on the data:

- **Your benchmark** probably used uniform random values with the threshold near the middle. That is the worst case for the predictor. In Slotin's test of exactly this loop (sum the values below 50, random data from 0 to 99), it took about 14 cycles per element. The same data sorted took just over 4.
- **Production data** is rarely random. It tends to be skewed (nearly everything above or below the threshold), sorted, or clustered in runs. Then the predictor is nearly always right, the branch is close to free, and the `cmov` chain is pure overhead. In Slotin's tests the branchy loop won once the branch was predictable more than about 75% of the time. That figure is from his processor (Zen 2), so measure yours.

Two other causes to rule out:

- **The compiler didn't produce what you wrote.** It can turn an `if` into a `cmov`, turn a "branchless" expression back into a branch, or vectorise one version and not the other. If the benchmark was built with `-O3 -march=native` and production uses `-O2` for generic x86, you compared different machine code. Read the assembly at production flags, using Compiler Explorer, `-fopt-info-vec-missed` (GCC) or `-Rpass-missed=loop-vectorize` (Clang).
- **The benchmark itself.**
  - Was the result used? Print a checksum, or the compiler may delete the loop.
  - Did you warm the caches?
  - Did you count cycles rather than wall time? Clock frequency is the main source of noise.
  - Did you run it several times? A ±5% swing is normal for runs under a second.

**How to decide**

1. **Use production data.** Capture a sample at production size and run both versions on it, built with production flags on production-class hardware.
2. **Count misses.** Run `perf stat -e cycles,instructions,branches,branch-misses ./bench` on each version. If the branchy version misses rarely, the predictor is handling your data, so keep the branch. Switch only if misses are high and branchless wins on cycles.
3. **Test the range of inputs.** Benchmark random 50/50, skewed 95/5 and sorted data. If production moves between these, choose by what matters to you. The branch is fastest on predictable data. Branchless costs the same on any data, which helps tail latency.
4. **Try letting it vectorise.** For integers, `sum += (x < t) ? x : 0;` at `-O3` with AVX2 usually becomes compare, mask and add across 8 lanes. That has no branch and does no work per element that depends on the data, so it typically beats both scalar versions. Check the assembly to confirm. For floats the compiler won't reorder the additions unless you allow it with `-fassociative-math -fno-signed-zeros -fno-trapping-math`. Apply that to that one file, not `-ffast-math`, and accept that the last bits of the sum change.
5. **Don't rely on hints.** `__builtin_expect_with_probability` and `__builtin_unpredictable` are often lost before the back end decides on `cmov`. Profile-guided optimisation lets the compiler choose from real behaviour: build with `-fprofile-generate`, run a representative workload, rebuild with `-fprofile-use`. Check the assembly afterwards either way.

Also note: if the array is much bigger than cache and the loop is waiting on memory, both versions should run at about the same speed. A clear gap means the cost is in the computation, which supports the prediction explanation.

Keep whichever version uses fewer cycles on real data at production flags. If production data has no stable pattern, keep the vectorised branchless version.

*Sources: Slotin, "Algorithms for Modern Hardware" (branching, predication and benchmarking chapters; his cycle counts are from Zen 2); LLVM "Auto-Vectorization" documentation; GCC optimisation option documentation.*