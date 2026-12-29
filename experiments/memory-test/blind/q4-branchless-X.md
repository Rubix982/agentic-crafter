**Why it flipped**

The deciding factor is almost certainly **branch predictability**, which depends on your data.

- **Your benchmark** probably used uniformly random values, so `x < threshold` was close to a coin flip. The predictor misses about half the time, and each miss costs roughly 15–20 cycles. Branchless code avoids that cost, so it wins easily.
- **Production data** is rarely random. Values are often mostly below the threshold, mostly above it, partly sorted, or arrive in long runs. A modern predictor then guesses right more than 99% of the time. A correctly predicted branch is nearly free, and the CPU keeps speculating ahead. The branchless version always does the compare, select, and add for every element, so its extra work is pure overhead.

Branchless code makes your cost independent of the data. That helps when the branch is unpredictable and hurts when it is predictable.

**Check the assembly before theorizing**

In scalar code the gap between a well-predicted branch and a `cmov` is usually small. A large slowdown often means something else changed:

- **Vectorization.** Compilers can vectorize this loop as a compare, a mask, and an add, handling 8 or 16 elements per instruction. Clang and GCC often if-convert the plain `if` version themselves. A "clever" rewrite like `sum += x * (x < t)`, or sign-extension tricks, can block that or produce worse code. Check both versions on Compiler Explorer with your real flags.
- **Floats.** With `float` or `double`, the reduction won't vectorize without reassociation (`-ffast-math` or `-fassociative-math`). That changes which version wins.
- **Source isn't machine code.** "Branchless" source can compile to a branch, and an `if` can compile to `cmov`. Verify what you're actually comparing.

**How to decide**

1. **Benchmark with production-shaped data.** Sample real arrays, or at least match the selectivity (what fraction pass) and the ordering (runs, sortedness). Also match array size so cache behavior is the same. Test a few distributions, including random and sorted, to see where the crossover is.
2. **Measure the mechanism, not just the time.** Run `perf stat -e cycles,instructions,branches,branch-misses` on production-like runs. A low miss rate means the branchy version is fine. Also check whether the loop is memory-bound: if you're streaming a huge array from DRAM, both versions may stall on bandwidth and the difference is noise.
3. **Try to get it vectorized.** A SIMD compare-mask-add loop, from the auto-vectorizer or written with intrinsics or `std::experimental::simd`, is branchless *and* processes many elements per instruction. It typically beats both scalar versions regardless of the data. If you can get this, the predictability question mostly goes away.
4. **Consider PGO** (`-fprofile-use`). With real profiles, the compiler chooses between a branch and `cmov` based on observed taken rates. That's exactly the decision you're trying to make by hand. Note that `[[likely]]` and `__builtin_expect` mainly affect code layout, not the predictor, so they won't fix this.
5. **Weigh worst case against typical case.** If production data is predictable today but could become random, for example from an adversarial input or a different customer's workload, the branchless or SIMD version gives you stable performance. Sometimes a few percent slower but predictable is the better engineering choice.

**Bottom line:** keep whichever wins on representative data, and prefer a vectorized version if you can get one. Don't trust a microbenchmark whose input distribution differs from production. This is one of the most common ways they mislead.