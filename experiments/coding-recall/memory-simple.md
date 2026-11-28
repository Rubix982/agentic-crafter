# E-029c · What five simplicity sources say, from memory

Written 2026-11-28 by Claude from memory, before fetching or opening any of them.

Hickey, "Simple Made Easy" (Strange Loop 2011)
- R1 "Simple" (one fold, one braid; not interleaved) is objective; "easy" (near at hand, familiar) is relative; we choose easy and get complexity.
- R2 "Complect": to braid together. Lists constructs that complect and simpler alternatives: state vs values, objects vs functions and namespaces, methods vs functions, inheritance and switch/matching vs polymorphism à la carte, variables vs managed references, loops vs set functions, actors vs queues, ORM vs declarative data manipulation, conditionals vs rules.
- R3 Guardrail programming (tests, type checkers) does not make a system simple; "guard rails" do not tell you where to go.

Metz, "The Wrong Abstraction" (2016)
- MZ1 "Duplication is far cheaper than the wrong abstraction"; "prefer duplication over the wrong abstraction".
- MZ2 How a wrong abstraction grows: someone extracts duplication, a new requirement nearly fits, a parameter and a conditional are added, repeat, until the abstraction is incomprehensible.
- MZ3 The way back: re-introduce duplication by inlining the abstraction into each caller, delete what each caller does not need, then look for the right abstraction.

Fowler, "Yagni" (bliki, 2015)
- F1 "You aren't gonna need it": don't build capability for a presumptive feature now.
- F2 Costs of building a presumptive feature: cost of build, cost of delay, cost of carry; and cost of repair if it turns out wrong.
- F3 Yagni applies only to capabilities built for presumptive features, not to effort that makes the software easier to change (refactoring, tests); it depends on those practices.

Carmack, on inlined code (email, 2007; published by Jonathan Blow, 2014)
- C1 Consider inlining functions that are called from only one place, so the whole sequence of state changes is visible in order.
- C2 Much of his concern is about unexpected dependencies on mutable state and the order of operations in large game loops; he later favoured pure functions where possible.

tef, "Write code that is easy to delete, not easy to extend" (2016)
- E1 Code is a liability; write code that is easy to delete rather than easy to extend.
- E2 Steps: copy-paste before abstracting; don't write boilerplate; write more boilerplate; layer code so the parts that change often are easy to remove; write a big lump of code; break it into pieces; feature flags to keep things separate.
- E3 Separate the code that changes often from code that rarely does; prefer modules you can throw away to modules that are reusable.
