# R-081 · Static or dynamic types, from memory

Written 2026-12-04 by Claude from memory, before reading any source.

Cardelli, "Type Systems" (1996; revised 2004)
- TY1 "The fundamental purpose of a type system is to prevent the occurrence of execution errors during the running of a program."
- TY2 Distinguishes trapped errors (computation stops at once) from untrapped errors (go unnoticed for a while); a safe language rules out untrapped errors; checking can be static (before running) or dynamic (at run time).

Gao, Bird & Barr, "To Type or Not to Type: Quantifying Detectable Bugs in JavaScript" (ICSE 2017)
- TY3 Of 400 fixed bugs sampled from public JavaScript projects, about 15% would have been detected by Flow 0.30 or TypeScript 2.0 with annotations added.
- TY4 Flow and TypeScript detected similar numbers (both around 15%).

Hickey, "Effective Programs" (Clojure/conj 2017)
- TY5 Most programs are "situated" information systems that deal with open, changing information from the outside world; static types that fix the shape of that information make programs brittle and couple parts together ("parochial" types).
- TY6 Hickey does not reject types in general; he argues they are not the main source of difficulty in such programs, where most problems are misconceptions about the domain.
