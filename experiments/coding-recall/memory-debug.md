# R-112 · Debugging, from memory

Written 2026-12-04 by Claude from memory, before opening the debugging pages of either book.

The Pragmatic Programmer (Hunt and Thomas, 1999), "Debugging"
- DB1 "Fix the Problem, Not the Blame": a bug is a problem to solve, not someone's fault.
- DB2 "Don't Panic": step back and think about what could cause the symptoms instead of reacting to the first one.
- DB3 Reproduce the bug first, ideally with a single command (or test), before trying to fix it.
- DB4 "'select' Isn't Broken": the bug is far more likely in your own code than in the OS, compiler or a widely used library.
- DB5 "Don't Assume It — Prove It": check every assumption in the actual environment with real data rather than believing a routine works.
- DB6 Rubber ducking: explaining the code line by line to someone (or a rubber duck) often reveals the bug.
- DB7 Process of elimination / binary chop: narrow down where the fault lies (e.g. by halving the input or the changes).
- DB8 Visualise data and use tracing/logging statements when a debugger is unsuitable.
- DB9 After the fix, add a test that catches the bug, and ask whether the same mistake exists elsewhere (and why it was not caught earlier).

Pressman (Software Engineering: A Practitioner's Approach), debugging
- PR1 Debugging is not testing; it is what happens after a test finds an error: matching a symptom to its cause.
- PR2 Three strategies: brute force (memory dumps, print statements; least efficient), backtracking (trace back from the symptom; fine for small programs), and cause elimination (induction/deduction, binary partitioning; form a hypothesis and test it).
- PR3 The symptom and the cause may be far apart, the symptom may disappear when another error is fixed, and it may be intermittent or timing-related.
- PR4 Before fixing, ask: is the cause reproduced elsewhere in the program; what new bug might the fix introduce; what could have prevented this bug.
