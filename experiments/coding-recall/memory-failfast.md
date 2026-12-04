# R-090 · Fail fast or program defensively, from memory

Written 2026-12-04 by Claude from memory, before reading the sources.

The Pragmatic Programmer (Hunt & Thomas, 1999)
- PP1 "Dead Programs Tell No Lies": a program that crashes when something impossible happens does less damage than one that carries on with bad data; tip "Crash Early".
- PP2 "Assertive Programming": if it can't happen, use assertions to ensure that it won't ("If It Can't Happen, Use Assertions to Ensure That It Won't"); do not turn assertions off in production just because the code is tested.
- PP3 "Design by Contract": routines state preconditions, postconditions and class invariants (Meyer's Eiffel); a caller that breaks a precondition has a bug, and the routine should not try to work around it ("lazy" code: strict in what you accept, promise little in return).
- PP4 Exceptions are for exceptional things, not normal flow ("Use Exceptions for Exceptional Problems").

Armstrong (2003 thesis)
- AR1 "Do not program defensively" and "Let it crash": the worker does not guard against every error; another process detects the failure and recovers.
