# Memory brain, batch 4: SIMD, branches, dependency chains, and checking what the compiler did

Sources, fetched 2026-12-29 with plain curl, saved in the skill's sources/ folder (not shipped), cited as whole documents; quotes checked by `agents/researcher/findings/cite-audit/memory_audit.py`, results in `verified.tsv`:
- slotin-simd, slotin-simd-auto-vectorization, slotin-simd-intrinsics, slotin-simd-masking, slotin-simd-reduction, slotin-pipelining-branching, slotin-pipelining-branchless, slotin-pipelining-throughput, slotin-compilation-flags, slotin-compilation-contracts, slotin-compilation-situational, slotin-compilation-precalc, slotin-profiling-noise: Sergey Slotin, Algorithms for Modern Hardware, https://en.algorithmica.org/hpc/ (chapters "SIMD Parallelism", "Instruction-Level Parallelism", "Compilation", "Profiling"; the key names the page)
- llvm-vectorizers: LLVM documentation, "Auto-Vectorization in LLVM", https://llvm.org/docs/Vectorizers.html
- gcc-optimize-options, gcc-developer-options: GCC manual, "Options That Control Optimization" and "GCC Developer Options", https://gcc.gnu.org/onlinedocs/gcc/
- agner-cpp: Agner Fog, "Optimizing software in C++" (updated 2026-09-10), https://www.agner.org/optimize/optimizing_cpp.pdf

Recall before reading: experiments/memory-recall/lowlevel.md (L1–L16). Points marked [inferred] are the card author's. Related cards: mem.which-resource and mem.access-pattern (this brain), style.measure-first (coding brain). Everything here is for hot loops found by measuring first; elsewhere, plain code wins.

### lowlevel.read-what-the-compiler-did
- ask: Before hand-optimising a hot loop, has anyone checked what the compiler actually produced: at which optimisation level and for which processor, whether the loop was vectorised, and if not, what the compiler said stopped it?
- drives: Build flags (-O level, -march); whether to read vectorizer remarks or the assembly; whether any hand optimisation is needed at all.
- branches:
  - optimisation level -> -O2 is what most projects ship; in current GCC it already includes loop and straight-line vectorisation with a "very cheap" cost model, while -O3 uses a dynamic cost model and more loop transformations; -Ofast adds -ffast-math, which can give wrong results (gcc-optimize-options, slotin-compilation-flags).
  - target processor -> by default the compiler targets any x86 processor from about 2000 and assumes nothing past 128-bit SSE2, so AVX2's 256-bit instructions go unused; -march=native targets the build machine and is right only when that is the machine that runs the binary (slotin-compilation-flags, slotin-simd).
  - ask the compiler -> Clang's -Rpass=loop-vectorize lists loops it vectorised, -Rpass-missed=loop-vectorize those it did not, and -Rpass-analysis=loop-vectorize the statement that stopped it (llvm-vectorizers); GCC's -fopt-info-vec-optimized and -fopt-info-vec-missed do the same (slotin-simd-auto-vectorization, gcc-developer-options).
  - read the assembly -> vectorised x86 code uses instructions starting with "v" (slotin-simd-auto-vectorization). [inferred] Compiler Explorer (godbolt.org) shows it side by side with the source.
- skip when: [inferred] The loop is not where the time goes (mem.which-resource first).
- story: LLVM's documentation shows a loop the programmer asked to be vectorised; -Rpass-analysis answers "loop not vectorized: loop contains a switch statement", a one-line answer to what would otherwise take an afternoon of reading assembly (llvm-vectorizers).
- source: LLVM, "Auto-Vectorization in LLVM" [llvm-vectorizers]; Slotin, "Compilation" and "SIMD Parallelism" [slotin-compilation-flags, slotin-simd, slotin-simd-auto-vectorization]
- evidence:
  - "-O2 enables all optimizations that are known to have little to no negative side effects and take a reasonable time to complete (this is what most projects use for production builds)." [slotin-compilation-flags]
  - "In particular, AVX2 has instructions for working with 256-bit registers, while by default, GCC assumes that nothing past the 128-bit SSE2 is enabled." [slotin-simd]
  - "If you are compiling on the same computer that will run the binary, you can use -march=native for auto-detection." [slotin-compilation-flags]
  - "-Rpass-missed=loop-vectorize identifies loops that failed vectorization and" [llvm-vectorizers]
  - "remark: loop not vectorized: loop contains a switch statement" [llvm-vectorizers]
  - "Print information about missed optimizations." [gcc-developer-options]

### lowlevel.help-the-vectorizer
- ask: When a loop that looks parallel is not vectorised, which of the compiler's doubts is stopping it (unknown length, overlapping pointers, alignment, the order of floating-point additions, branches or calls in the body), and how can the code answer that doubt without changing what it computes?
- drives: restrict qualifiers and pragmas; array sizes and padding; alignment hints; which floating-point flags, if any; whether to restructure the loop body.
- branches:
  - unknown length -> the compiler adds a scalar loop for the remainder, and the array may be too short to gain; use compile-time sizes where possible and pad arrays to a multiple of the vector width (slotin-simd-auto-vectorization).
  - possible overlap between arrays -> the compiler either gives up or builds two versions with a run-time check between them (LLVM does the latter); __restrict__ or a pragma that ignores loop dependencies removes the check (slotin-simd-auto-vectorization, llvm-vectorizers).
  - alignment -> alignas on static arrays and std::assume_aligned on pointers (slotin-simd-auto-vectorization).
  - floating-point sums -> vectorising reorders additions, and floating-point addition is not associative, so LLVM vectorises float reductions only with the -fassociative-math -fno-signed-zeros -fno-trapping-math subset of fast-math; integer sums, products, XOR, AND and OR vectorise freely; on AArch64 and RISC-V it can keep the exact order at lower speed (llvm-vectorizers).
  - before reaching for -ffast-math -> it includes -ffinite-math-only, which assumes no NaNs or infinities and can give incorrect output for code that relies on IEEE rules; no -O level except -Ofast turns it on (gcc-optimize-options). [inferred] Prefer the narrow reassociation subset, applied to the one file or function that needs it.
  - many branches or calls in the body -> it is usually easier to vectorise by hand (lowlevel.simd-by-hand) (slotin-simd-auto-vectorization).
- skip when: [inferred] The remark says the loop was vectorised; or the loop is memory-bound and wider arithmetic will not help (mem.access-pattern).
- story: The aliasing case in LLVM's documentation: A[i] *= B[i] + K cannot be vectorised blindly because A and B might overlap by one element, so LLVM emits both versions and picks at run time (llvm-vectorizers).
- source: LLVM, "Auto-Vectorization in LLVM" [llvm-vectorizers]; Slotin, "Auto-Vectorization" [slotin-simd-auto-vectorization]; GCC, "Options That Control Optimization" [gcc-optimize-options]
- evidence:
  - "To eliminate these runtime checks, use array sizes that are compile-time constants, and preferably pad arrays to the nearest multiple of the SIMD block size." [slotin-simd-auto-vectorization]
  - "When the compiler can’t prove that the function may be used for intersecting arrays, it has to generate two implementation variants — a vectorized and a “safe” one — and insert runtime checks to choose between the two." [slotin-simd-auto-vectorization]
  - "The Loop Vectorizer handles this loop by placing code that checks, at runtime, if the arrays A and B point to disjointed memory locations." [llvm-vectorizers]
  - "LLVM supports vectorizing floating point reductions only when at least the -fassociative-math -fno-signed-zeros -fno-trapping-math subset of -ffast-math is used on most targets." [llvm-vectorizers]
  - "Allow optimizations for floating-point arithmetic that assume that arguments and results are not NaNs or +-Infs." [gcc-optimize-options]
  - "-Ofast since it can result in incorrect output for programs that depend on an exact implementation of IEEE or ISO rules/specifications for math functions." [gcc-optimize-options]

### lowlevel.simd-by-hand
- ask: When the compiler will not vectorise a hot loop, is hand-written SIMD (intrinsics or vector types) worth its cost in readability, and how are the parts the compiler would have handled taken care of: checking the processor supports it, conditionals, the remainder, and the final sum across lanes?
- drives: Whether to write intrinsics at all; which instruction set to target; masks instead of branches; accumulators and where the horizontal sum goes.
- branches:
  - first -> relying on auto-vectorisation is the most common way to use SIMD, and plain scalar code is often the better choice for maintenance (slotin-simd-auto-vectorization).
  - which width -> AVX2 (256-bit registers, eight 32-bit values) is on about 95% of desktops and servers; AVX-512 comes in many incompatible flavours (slotin-simd-intrinsics, slotin-simd). Check at run time with __builtin_cpu_supports (slotin-simd-intrinsics).
  - conditionals -> compare to build a mask and blend, which is the SIMD form of a conditional move; when one side is zero, AND with the mask is cheaper (slotin-simd-masking).
  - sums -> one vector accumulator waits on the add's latency each iteration; several independent accumulators reach the add's throughput, twice as fast in Slotin's test; summing the lanes of a register (horizontal summation) takes several steps, so do it once after the loop (slotin-simd-reduction).
  - a middle way -> "single program, multiple data" compilers let you write scalar-looking code that runs in SIMD lanes (slotin-simd-auto-vectorization).
- skip when: [inferred] The compiler already vectorises the loop, or the loop is not hot enough to justify code few people can maintain.
- story: Slotin's reduction example: his hand-written AVX2 sum matched what the compiler produced, and was still half as fast as it could be until he split it across several accumulators (slotin-simd-reduction).
- source: Slotin, "SIMD Parallelism" [slotin-simd-intrinsics, slotin-simd-masking, slotin-simd-reduction, slotin-simd-auto-vectorization]
- evidence:
  - "Doing nothing and relying on auto-vectorization is actually the most popular way of using SIMD." [slotin-simd-auto-vectorization]
  - "which should be available on 95% of all desktop and server computers" [slotin-simd-intrinsics]
  - "By masking and blending the elements of a vector so that only the selected subset of them is affected by computation, we can perform predication in a manner similar to the conditional move" [slotin-simd-masking]
  - "If we again divide the array in $B \geq 2$ parts and use a separate accumulator for each, we can saturate the throughput of vector addition and increase the performance twofold" [slotin-simd-reduction]
  - "This is the only horizontal reduction that works in one go: all others are computed in multiple steps." [slotin-simd-reduction]

### lowlevel.branch-or-branchless
- ask: Does a hot loop branch on data the processor cannot predict, and would branchless code (a conditional move, a mask, a table) be faster here, or slower because it always does the work of both sides?
- drives: Whether to rewrite a branch; whether to sort or group data first; which hints or profile data to give the compiler.
- branches:
  - the cost -> a mispredicted branch throws away the pipeline, 15-20 cycles to refill; a well-predicted branch costs almost nothing (slotin-pipelining-branching).
  - the evidence -> summing elements below 50 in random data from 0 to 99 took about 14 cycles per element, worst at a 50-55% split; sorting the same data first brought it to just over 4 (slotin-pipelining-branching).
  - beware small benchmarks -> on an unsorted array of 1,000 elements the predictor memorised the whole pattern and the branch looked free; test with realistic sizes (slotin-pipelining-branching).
  - branchless code -> predication (cmov, masks) trades the misprediction for a data dependency and always evaluates both sides; in Slotin's example the branch wins once it is predictable more than about 75% of the time, which is also the compilers' usual heuristic (slotin-pipelining-branchless).
  - telling the compiler -> it rarely knows the probability: profile-guided optimisation decides for itself; __builtin_expect_with_probability (GCC) and __builtin_unpredictable (Clang) are hints, but such hints are often lost before the back end chooses cmov (slotin-pipelining-branchless). Check the assembly (lowlevel.read-what-the-compiler-did).
  - a table instead -> a poorly predictable branch can sometimes be replaced by a table lookup (agner-cpp).
- skip when: [inferred] Branches that go the same way almost always (error checks, loop exits).
- story: Slotin's sorted-array experiment: the same elements, the same comparisons, a different order, and the loop runs three times faster because the predictor can follow it (slotin-pipelining-branching).
- source: Slotin, "Instruction-Level Parallelism" [slotin-pipelining-branching, slotin-pipelining-branchless]; Agner Fog, "Optimizing software in C++" [agner-cpp]
- evidence:
  - "If it is a pure 50/50 coin toss, you have to suffer a control hazard and discard the entire pipeline, taking another 15-20 cycles to build up again." [slotin-pipelining-branching]
  - "We are still processing the same elements, but in a different order, and instead of 14 cycles, it now runs in a little bit more than 4" [slotin-pipelining-branching]
  - "then the branch predictor memorizes the entire sequence of comparisons" [slotin-pipelining-branching]
  - "Using predication eliminates a control hazard but introduces a data hazard." [slotin-pipelining-branchless]
  - "In our example, the branchy code wins when the branch can be predicted with a probability of more than ~75%." [slotin-pipelining-branchless]
  - "Right now these hints seem to be lost by the time the compiler back-end decides whether a cmov is more beneficial." [slotin-pipelining-branchless]
  - "In some cases it is possible to replace a poorly predictable branch by a table lookup." [agner-cpp]

### lowlevel.dependency-chains
- ask: In the hot loop, does each iteration wait for the previous one's result (a running sum, a value carried forward, a slow operation such as division), so the loop runs at one instruction's latency instead of the processor's throughput?
- drives: Number of accumulators; reordering independent work; replacing division; accepting a slightly different floating-point result.
- branches:
  - latency or throughput -> they are optimised differently; if iterations depend on each other, the loop runs at the latency of the dependent instruction, however many execution units are free (slotin-pipelining-throughput).
  - the fix -> split the work across independent accumulators (odd and even elements, or more) and combine them at the end; an instruction with latency x and throughput y needs x·y accumulators to keep its units busy; Slotin's SIMD sum doubled this way (slotin-pipelining-throughput, slotin-simd-reduction).
  - floating point -> splitting a float sum changes the order of additions and so the result's last bits; compilers will not do it without reassociation flags (llvm-vectorizers). [inferred] Do it by hand only where that difference is acceptable.
  - division -> integer division takes tens of cycles (Fog gives 40-80 on older processors); compilers turn division by a constant into a multiplication and shift, fastest for powers of two and unsigned dividends, so make divisors compile-time constants where possible (agner-cpp).
  - pointer chasing -> each load waits for the last (mem.access-pattern).
- skip when: [inferred] Loops whose iterations are already independent, or that are memory-bound.
- story: Slotin's plain sum runs at exactly one cycle per element, because each addition waits for the one before, although his processor can do two additions per cycle; two accumulators remove the wait (slotin-pipelining-throughput).
- source: Slotin, "Throughput Computing" [slotin-pipelining-throughput]; Agner Fog, "Optimizing software in C++" [agner-cpp]
- evidence:
  - "Optimizing for latency is usually quite different from optimizing for throughput" [slotin-pipelining-throughput]
  - "The solution is to use two accumulators and just sum up odd and and even elements separately" [slotin-pipelining-throughput]
  - "If an instruction has a latency of $x$ and a throughput of $y$, then you would need to use $x \cdot y$ accumulators to saturate it." [slotin-pipelining-throughput]
  - "Integer division takes 40 - 80 clock cycles, depending on the microprocessor." [agner-cpp]
  - "Integer division by a constant is faster if the dividend is unsigned" [agner-cpp]
  - "We support a number of different reduction operations, such as addition, multiplication, XOR, AND and OR." [llvm-vectorizers]

### lowlevel.benchmark-honestly
- ask: Does the benchmark measure what it claims (the code not optimised away, caches warmed, the clock frequency steady, enough repetitions), so that a change of a few percent can be told from noise?
- drives: Benchmark harness; whether to count cycles or time; how many runs; when a measured gain is real.
- branches:
  - code optimised away -> the compiler can delete work whose result is unused; compute a checksum and print it, or store it to a volatile (slotin-profiling-noise).
  - cold caches -> the first run pays for loading data; do a warm-up run before measuring (slotin-profiling-noise).
  - clock frequency -> the main source of noise; for compute-bound code count cycles with perf stat, or fix the frequency (cpupower on Linux) (slotin-profiling-noise).
  - how sure -> a ±5% swing is normal for a sub-second run on a laptop; to keep or revert a 1% change, repeat until the difference is statistically significant (slotin-profiling-noise).
  - invisible causes -> even the program's name changes the stack's alignment and so its speed; one fast run proves little (slotin-profiling-noise).
- skip when: [inferred] The effect is large (2x or more) and stable across runs.
- story: Slotin's example of noise nobody would suspect: the executable's name ends up in an environment variable on the stack, so renaming the binary shifts alignment and changes the timing (slotin-profiling-noise).
- source: Slotin, "Getting Accurate Results" [slotin-profiling-noise]
- evidence:
  - "Over-optimization. Sometimes the benchmark is outright erroneous because the compiler just optimized the benchmarked code away." [slotin-profiling-noise]
  - "Cold cache. Another source of bias is the cold cache effect, when memory reads initially take longer time because the required data is not in cache yet." [slotin-profiling-noise]
  - "If you benchmark a compute-bound algorithm, measure its performance in cycles using perf stat: this way it will be independent of clock frequency, fluctuations of which is usually the main source of noise." [slotin-profiling-noise]
  - "When you run a program on a laptop for under a second, a ±5% fluctuation in performance is completely normal." [slotin-profiling-noise]
  - "Even a program’s name can affect its speed" [slotin-profiling-noise]

### lowlevel.give-the-compiler-facts
- ask: What does the programmer know that the compiler cannot prove (a value's range, that a branch is rare, which paths are hot, that a value is a compile-time constant), and how is it passed on without making the program wrong if the fact turns out false?
- drives: Assumptions and unreachable markers; likeliness hints; profile-guided builds; constexpr and lookup tables; sanitizer runs in testing.
- branches:
  - assumptions -> Clang's __builtin_assume and GCC's __builtin_unreachable let the compiler drop checks for cases you know cannot happen; if the assumption is false the behaviour is undefined, so run tests with -fsanitize=undefined (slotin-compilation-contracts).
  - integer types -> signed overflow is undefined, so the compiler may assume a signed loop counter never wraps; with a 32-bit unsigned counter it must allow for wrap-around, which can block optimisations (slotin-compilation-contracts).
  - hot paths -> profile-guided optimisation: build with -fprofile-generate, run a representative workload, rebuild with -fprofile-use; [[likely]] and __builtin_expect give the same hint by hand (slotin-compilation-situational).
  - constants -> a constexpr function called with constant arguments is guaranteed to run at compile time; otherwise the compiler may skip heavy precomputation (slotin-compilation-precalc).
  - lookup tables -> reading a cached table takes a few cycles, but a table evicted from the cache between calls costs more than computing (agner-cpp).
- skip when: [inferred] The fact is not certain; a wrong assumption is a silent bug.
- story: Slotin's loop-counter example: with an unsigned 32-bit counter, a loop to n could in principle run forever if n exceeds 2^32, and the compiler has to allow for it; with a signed counter, undefined overflow lets it assume the loop ends (slotin-compilation-contracts).
- source: Slotin, "Compilation" [slotin-compilation-contracts, slotin-compilation-situational, slotin-compilation-precalc]; Agner Fog [agner-cpp]
- evidence:
  - "Clang has a helpful __builtin_assume function where you can put a statement that is guaranteed to be true, and the compiler will use this assumption in optimization." [slotin-compilation-contracts]
  - "Designating something as undefined instead of implementation-defined behavior also helps compilers in optimization." [slotin-compilation-contracts]
  - "In GCC and Clang, you can use the -fsanitize=undefined flag" [slotin-compilation-contracts]
  - "For example, the -fprofile-generate flag will let GCC instrument the program with profiling code" [slotin-compilation-situational]
  - "if it is called by passing constants its value is guaranteed to be computed during compile time" [slotin-compilation-precalc]
  - "It is not advantageous to use a lookup table if you expect the table to be evicted from the cache between each call" [agner-cpp]
