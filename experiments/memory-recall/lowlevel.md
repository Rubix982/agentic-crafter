# R-197 · SIMD, branches and compiler output, from memory

Written 2026-12-29 by Claude from memory, before fetching or reading any source. Scored against the sources after the cards are written.

L1 A mispredicted branch costs about 15-20 cycles on modern x86, because the pipeline is flushed and refilled; a correctly predicted branch costs almost nothing.
L2 Summing the elements above a threshold runs several times faster on sorted data than on random data, because the branch becomes predictable; the slowest case is a branch taken half the time at random.
L3 Branchless code (conditional moves, arithmetic with masks) removes mispredictions but always does the work of both sides, so it wins only when the branch is unpredictable; compilers may or may not emit a conditional move on their own.
L4 Compilers auto-vectorize simple loops: GCC at -O3 (and, since GCC 12, at -O2 with a cheap cost model), Clang at -O2; -march=native enables the build machine's AVX2 or AVX-512, but the binary may not run on other machines.
L5 Floating-point sums do not auto-vectorize without -ffast-math or -fassociative-math, because vectorizing reorders the additions and changes the result; integer sums do vectorize.
L6 Possible pointer aliasing blocks vectorization; restrict lets the compiler assume no overlap, and LLVM can insert run-time overlap checks to vectorize anyway.
L7 Clang's -Rpass=loop-vectorize, -Rpass-missed=loop-vectorize and -Rpass-analysis=loop-vectorize report which loops were vectorized and why others were not; GCC's -fopt-info-vec-missed does the same; Compiler Explorer (godbolt.org) shows the generated assembly.
L8 -ffast-math allows reassociation and assumes there are no NaNs or infinities, which can silently break code that checks for NaN (isnan may be optimized away) and changes numerical results.
L9 SIMD intrinsics (immintrin.h, such as _mm256_add_ps) give explicit control; AVX2 registers are 256 bits wide (8 floats) and AVX-512 registers 512 bits; on some Intel processors heavy AVX-512 use lowered the clock frequency.
L10 Loop tails (when the count is not a multiple of the vector width) are handled with a scalar epilogue or masked loads and stores; horizontal operations (summing the lanes of one register) are relatively slow and belong outside the hot loop.
L11 Dependency chains limit speed: a sum with one accumulator is bound by the latency of addition (about 4 cycles for a float add), and several independent accumulators let the processor overlap them, often 2-4x faster.
L12 Benchmarking pitfalls: the compiler may delete code whose result is unused (use a DoNotOptimize-style sink), frequency scaling and turbo boost add noise, warm-up matters, many repetitions with their spread should be reported, and code alignment alone can change timings.
L13 Profile-guided optimization (-fprofile-generate, then -fprofile-use) lets the compiler lay out hot paths and predict branches, often for 10-20% speedups; __builtin_expect and [[likely]] give similar hints by hand.
L14 Compiler contracts: __builtin_unreachable (std::unreachable) and [[assume]] (C++23) let the compiler drop checks; signed overflow being undefined lets compilers optimize loops that unsigned arithmetic would block.
L15 Division is slow (integer division takes roughly 20-90 cycles depending on the processor); compilers replace division by a constant with a multiplication and a shift.
L16 Lookup tables and precomputation trade memory for computation, but a table that does not fit in cache can be slower than recomputing.

## Scored 2026-12-29, after the cards were written

| Claim | Result | Against |
|---|---|---|
| L1 mispredict 15-20 cycles | supported | slotin-pipelining-branching |
| L2 sorted data, worst at 50% | supported (about 14 cycles per element at a 50-55% split, just over 4 sorted); missed that a 1,000-element array is memorised by the predictor | slotin-pipelining-branching |
| L3 branchless wins only when unpredictable | supported (branch wins above about 75% predictability; compilers use the same heuristic; hints often lost) | slotin-pipelining-branchless |
| L4 auto-vectorization levels, -march=native | supported (GCC -O2 now vectorises with a very-cheap cost model; the GCC 12 version is not stated) | gcc-optimize-options, slotin-compilation-flags, llvm-vectorizers |
| L5 float sums need reassociation | supported (LLVM needs the -fassociative-math -fno-signed-zeros -fno-trapping-math subset); missed ordered reductions on AArch64 and RISC-V | llvm-vectorizers |
| L6 aliasing, restrict, run-time checks | supported | llvm-vectorizers, slotin-simd-auto-vectorization |
| L7 -Rpass remarks, -fopt-info | supported (Compiler Explorer not in these sources) | llvm-vectorizers, gcc-developer-options, slotin-simd-auto-vectorization |
| L8 -ffast-math assumes no NaN or infinities | supported (isnan being optimised away is not stated) | gcc-optimize-options |
| L9 intrinsics, AVX2 256-bit, AVX-512 clock drop | partly: AVX2 width and 95% availability supported; AVX-512's frequency drop not in these sources | slotin-simd, slotin-simd-intrinsics |
| L10 tails and horizontal sums | supported | slotin-simd-auto-vectorization, slotin-simd-reduction |
| L11 accumulators | supported (rule: latency × throughput accumulators); the 4-cycle float-add latency not stated | slotin-pipelining-throughput, slotin-simd-reduction |
| L12 benchmark pitfalls | supported (including the program's name changing stack alignment) | slotin-profiling-noise |
| L13 PGO and likely hints | partly: mechanism supported; the 10-20% figure not stated | slotin-compilation-situational |
| L14 unreachable, assume, signed overflow | supported ([[assume]] from C++23 not in the source) | slotin-compilation-contracts |
| L15 division cost, division by a constant | supported (Fog: 40-80 cycles on older processors) | agner-cpp |
| L16 lookup tables and the cache | supported | agner-cpp |

Totals: 14 supported, 2 partly, 0 wrong.
