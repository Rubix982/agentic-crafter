# E-029 · What SICP, Clean Code and Refactoring say, from memory

Written 2026-11-28 by Claude from memory, before opening any of the three texts in this session.
Editions: SICP 2nd ed. (1996), cited by section; Clean Code (2008), by chapter; Refactoring 1st ed. (1999), by chapter.
"Silent" means the book has no real advice on the decision.

D1-S SICP: §3.1 introduces assignment and local state (bank account, make-withdraw); §3.1.2 assignment buys modularity (rand); §3.1.3 its cost: the substitution model fails, "sameness" and "change" become hard, referential transparency is lost. §3.5 streams model state without assignment.
D1-C Clean Code: ch. 3 "Have No Side Effects" (hidden side effects create temporal coupling; the checkPassword/session example). Ch. 13 (concurrency) advises limiting the scope of shared data and using copies of data. No general stance against mutable objects.
D1-R Refactoring: no general stance against mutation; Remove Assignments to Parameters and Split Temporary Variable (ch. 6), Change Reference to Value / Value to Reference (ch. 8), Separate Query from Modifier (ch. 10).

D2-S SICP: ch. 2 data abstraction: constructors and selectors (§2.1.1 rational numbers), abstraction barriers (§2.1.2), §2.1.3 "What is meant by data?" (data defined by its operations; pairs built from procedures). Representation hidden behind selectors, but data stays plain lists.
D2-C Clean Code: ch. 6 "Objects and Data Structures": data/object anti-symmetry; objects hide data and expose behaviour, data structures expose data; procedural code makes adding functions easy, OO makes adding classes easy; says "everything is an object" is a myth; Law of Demeter, train wrecks, avoid hybrids; DTOs.
D2-R Refactoring: "Data Class" smell (ch. 3): dumb data holders; move behaviour into them. "Primitive Obsession" smell. Encapsulate Field, Encapsulate Collection (ch. 8).

D3-S SICP: §1.1.8 procedures as black-box abstractions (decomposing sqrt into good-enough? and improve); internal definitions and block structure. No size rule.
D3-C Clean Code: ch. 3: functions should be small, then smaller; rarely 20 lines; do one thing; one level of abstraction per function; stepdown rule; few arguments.
D3-R Refactoring: "Long Method" smell (ch. 3): whenever you feel the need to comment, write a method instead; Extract Method (ch. 6).

D4-S SICP: silent on naming style; §1.1.2 treats naming as a basic means of abstraction.
D4-C Clean Code: ch. 2 "Meaningful Names": intention-revealing, avoid disinformation, pronounceable, searchable; classes nouns, methods verbs; one word per concept.
D4-R Refactoring: Rename Method (ch. 10); ch. 1: good programmers write code that humans can understand. No naming smell in this edition.

D5-S SICP: silent on error-handling style; programs signal with (error ...).
D5-C Clean Code: ch. 7 "Error Handling" (by Michael Feathers): exceptions over return codes; write try-catch-finally first; unchecked exceptions; give context; define exception classes by the caller's needs; Special Case pattern; don't return null; don't pass null.
D5-R Refactoring: Replace Error Code with Exception and Replace Exception with Test (ch. 10); Introduce Null Object (ch. 9).

D6-S SICP: silent on comments.
D6-C Clean Code: ch. 4 "Comments": comments are at best a necessary evil; don't comment bad code, rewrite it; explain yourself in code; lists good comments (legal, informative, intent, warning, TODO) and bad ones (redundant, mandated, journal, noise).
D6-R Refactoring: "Comments" smell (ch. 3): comments used as deodorant for bad code; refactor until the comment is superfluous (Extract Method, Rename Method, Introduce Assertion).

D7-S SICP: §2.4 multiple representations: explicit dispatch on type, data-directed programming with an operation-and-type table, message passing; §2.4.3 compares them for adding new types versus new operations (exercise 2.76).
D7-C Clean Code: ch. 3 "Switch Statements": bury the switch in an abstract factory and use polymorphism; ch. 6 anti-symmetry; ch. 17 heuristic "prefer polymorphism to if/else or switch/case".
D7-R Refactoring: "Switch Statements" smell (ch. 3); Replace Conditional with Polymorphism (ch. 9); Replace Type Code with Subclasses / with State/Strategy (ch. 8).

D8-S SICP: §1.3 higher-order procedures capture common patterns (sum-integers, sum-cubes, pi-sum become one sum procedure).
D8-C Clean Code: ch. 3 "Don't Repeat Yourself": duplication may be the root of all evil in software; ch. 12 simple design: no duplication.
D8-R Refactoring: "Duplicated Code" is the first smell (ch. 3); Extract Method, Pull Up Method, Form Template Method.

D9-S SICP: §2.1.2 abstraction barriers (each layer uses only the one below); §2.2.4 picture language and stratified design.
D9-C Clean Code: ch. 3 one level of abstraction per function and the stepdown rule; ch. 11 separate constructing a system from using it.
D9-R Refactoring: silent on layers as such; related smells Feature Envy, Message Chains, Middle Man (ch. 3); Hide Delegate / Remove Middle Man (ch. 7).

D10-S SICP: §1.2.1 linear recursion and iteration (factorial): a recursive procedure can generate an iterative process; tail recursion; §1.2.2 tree recursion (fib) grows exponentially.
D10-C Clean Code: silent.
D10-R Refactoring: silent.

D11-S SICP: silent.
D11-C Clean Code: ch. 3 "Command Query Separation": a function should either do something or answer something, not both (the setAttribute example).
D11-R Refactoring: Separate Query from Modifier (ch. 10).

D12-S SICP: silent.
D12-C Clean Code: ch. 9 "Unit Tests": three laws of TDD; keep tests clean; one assert per test and a single concept per test; F.I.R.S.T.
D12-R Refactoring: ch. 4 "Building Tests": self-testing code, tests are needed before refactoring; test the areas most likely to go wrong; probe boundaries.
