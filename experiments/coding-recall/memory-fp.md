# E-029b · What six functional sources say, from memory

Written 2026-11-28 by Claude from memory, before fetching or opening any of them.

Hughes, "Why Functional Programming Matters" (1990)
- H1 Functional programming's value is not what it leaves out (assignment, side effects, flow of control) but better modularity, through two new kinds of glue: higher-order functions and lazy evaluation.
- H2 Examples: foldr ("reduce") over lists and trees; Newton-Raphson square roots as a lazy list of approximations with a separate stopping rule; numerical differentiation and integration; alpha-beta game-tree search built from gametree, prune and maximise.
- H3 Analogy: structured programming's value was modularity, not the absence of goto.

Moseley & Marks, "Out of the Tar Pit" (2006)
- T1 Complexity is the root cause of most problems in software; its main sources are state, control (order of evaluation) and code volume.
- T2 Essential versus accidental complexity (after Brooks); state is classified as essential input, essential derived and accidental, and accidental state should be avoided.
- T3 Proposes functional relational programming: essential state as relations, essential logic as pure functions and relational algebra, accidental state and control specified separately; feeders and observers connect to the outside world.
- T4 Two ways to understand a system are testing and informal reasoning; testing can show the presence of bugs, not their absence; object orientation couples state with identity and makes reasoning harder.

King, "Parse, don't validate" (2019)
- K1 Validation checks input and throws the knowledge away; parsing turns less-structured input into a more-structured type that keeps the proof (for example a non-empty list type instead of a check before calling head).
- K2 Parse at the boundary of the program; "shotgun parsing", validation scattered through processing code, is a security problem (from the LangSec literature).
- K3 Prefer data structures that make illegal states unrepresentable; be suspicious of functions that return nothing (m ()) after checking.

Minsky, "Effective ML" (Jane Street)
- M1 "Make illegal states unrepresentable": replace a record whose optional fields are valid only in some states (a connection's state) with a variant type, one case per state, each carrying only its own fields.
- M2 Use the type system to catch errors early, and write code so the compiler checks exhaustiveness.

Wlaschin, railway-oriented programming and "Against Railway-Oriented Programming"
- W1 Railway-oriented programming: model results as a two-track Result type and compose steps with bind and map, so errors flow on the failure track.
- W2 "Against" lists when not to use it: don't reinvent exceptions; use Result for expected domain errors and exceptions for panics and unrecoverable infrastructure faults; for validation that should report every error, use applicative composition rather than bind.

Seemann, "Impureim sandwich" and "Functional architecture is Ports and Adapters"
- S1 The impureim sandwich: gather data impurely, compute the decision in a pure function, then act on it impurely.
- S2 Pure functions cannot call impure ones, so functional architecture enforces ports and adapters by construction.
