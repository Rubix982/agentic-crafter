# R-110 · Optimise up front or measure first, from memory

Written 2026-12-04 by Claude from memory, before reading The Pragmatic Programmer's "Algorithm Speed" pages. (Pike's five rules had already been displayed; they are excluded from this test.)

The Pragmatic Programmer, "Algorithm Speed"
- AS1 Estimate the order of your algorithms (big-O): nested loops suggest O(n²), halving suggests O(lg n), divide and conquer O(n lg n), combinatoric search explodes.
- AS2 Test your estimates: measure with a profiler, because the theory and the real constants can differ.
- AS3 The best algorithm is not always best: for small inputs a simple algorithm with a worse big-O can be faster, and the fastest one may not be worth its complexity.
- AS4 Be wary of premature optimisation: make sure something really is a bottleneck before spending time improving it.
