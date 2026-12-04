# Core decisions: SICP, Clean Code, Refactoring

Sources (kept locally, not in this repository; quotes are checked by `agents/researcher/findings/cite-audit/style_audit.py`, results in `verified.tsv`):
- sicp: Abelson & Sussman, *Structure and Interpretation of Computer Programs*, 2nd ed. (1996); free under CC BY-SA 4.0, https://github.com/sarabander/sicp-pdf. Cited by section.
- cleancode: Robert C. Martin, *Clean Code* (2008). Cited by printed page.
- refactoring: Martin Fowler, *Refactoring: Improving the Design of Existing Code*, 1st ed. (1999). Cited by printed page.
- go: Effective Go, section "Concurrency", https://go.dev/doc/effective_go; armstrong: Joe Armstrong, "Making reliable distributed systems in the presence of software errors" (PhD thesis, Royal Institute of Technology, Stockholm, 2003), https://erlang.org/download/armstrong_thesis_2003.pdf. Cited as whole documents (added R-078, for style.concurrency).

Each card: the decision, what each school says, how to tune the code in each direction, when each choice fits, the less-known points ("niche": not among the 36 claims Claude recalled unprompted in experiments/coding-recall/memory.md), and one checked quote per school.

### style.types-vs-operations
- dial: procedural / functional ↔ object-oriented
- ask: When code handles several kinds of a thing (shapes, payment methods, message types), does each operation switch on the kind, does each kind carry its own operations, or does a table map (operation, kind) to code; and which will you add more often, new kinds or new operations?
- schools:
  - SICP (§2.4.3): sets out three organizations side by side: explicit dispatch on type inside each operation; data-directed, a table keyed by operation and type, where a new type arrives as a new package of entries; and message passing, where each data object dispatches on the operation's name. Exercise 2.76 frames the choice by what you add more often.
  - Clean Code (ch. 6, p. 97): the same trade-off as the "data/object anti-symmetry": procedural code makes new functions easy and new data types hard; objects make new types easy and new functions hard.
  - Refactoring (ch. 3, p. 68; ch. 9): defaults to Replace Conditional with Polymorphism, with a stated exception (see niche).
- tune:
  - more object-oriented -> one class per kind, each implementing the operations; a new kind touches one place, a new operation touches every class (cleancode p. 97).
  - more procedural or functional -> plain data and one function per operation that dispatches on the kind; a new operation is one new function, a new kind touches every function (cleancode p. 97).
  - more abstraction -> a dispatch table keyed by operation and kind; a new kind becomes a new package of table entries without editing existing operations (sicp §2.4.3).
  - simpler -> a few stable cases in one method: keep the conditional, or split a behaviour-selecting parameter into explicit methods (refactoring p. 68).
- choose when:
  - if new kinds arrive often (plugins, providers, file formats) -> objects, or a data-directed table.
  - if new operations arrive often over a settled set of kinds (passes over a syntax tree, reports over fixed records) -> data plus functions.
  - if an operation combines two values of different kinds -> message passing does not fit (see niche); dispatch on both kinds instead (sicp §2.4.3, §2.5).
- niche:
  - Message passing, the most object-like of SICP's three, "permits only generic procedures of one argument": an operation on two objects of different kinds has no single receiver to dispatch on (sicp §2.4.3, note 48).
  - Fowler's own exception to his default: a few cases in a single method that are not expected to change do not justify polymorphism (refactoring p. 68).
- evidence:
  - "One limitation of this organization is it permits only generic procedures of one argument." [sicp §2.4.3]
  - "Procedural code makes it hard to add new data structures because all the functions must change." [cleancode p. 97]
  - "and you don't expect them to change, then polymorphism is overkill." [refactoring p. 68]

### style.where-state-lives
- dial: functional ↔ imperative / object-oriented
- ask: After a value is created, may it change: never (compute a new value instead), only inside the object that owns it, or wherever a reference reaches; and how is the order of changes kept right?
- schools:
  - SICP (§3.1–3.1.3): the first two chapters use no assignment ("functional programming"); §3.1 adds assignment to model objects with local state, such as a bank account, then lists the costs: the substitution model no longer holds, "sameness" and "change" become hard to define, and imperative code admits bugs that functional code cannot have.
  - Clean Code (ch. 3, pp. 44–45; ch. 13, p. 181): change state only in the object that owns it: no hidden side effects, no output arguments; with threads, limit the scope of shared data and work on copies.
  - Refactoring (ch. 6, p. 105; ch. 8): keeps mutation but tames it locally: do not assign to parameters, give each variable one purpose (Split Temporary Variable), and turn small reference objects into values (Change Reference to Value).
- tune:
  - more functional -> compute new values instead of updating old ones, and keep assignment out of the core logic (sicp §3.1.3).
  - more object-oriented -> state lives in the object that owns it; a method changes its own object, never an argument passed in (cleancode p. 45).
  - simpler -> fewer moving variables: one meaning per variable, no reassigned parameters (refactoring p. 105).
- choose when:
  - if several assignments in a loop must happen in the right order -> functional updates remove that class of bug (sicp §3.1.3).
  - if threads share data -> narrow its scope and work on copies (cleancode p. 181).
  - if the thing modelled has an identity that persists while it changes (an account, a session) -> assignment inside that one object is the honest model (sicp §3.1.1–3.1.2).
- niche:
  - The order-of-assignments trap: in an iterative factorial written with assignments, swapping two lines gives a wrong answer, a bug that cannot occur in the functional version (sicp §3.1.3, "Pitfalls of imperative programming").
  - Output arguments: if a function must change something, it should change its own object rather than an argument (cleancode p. 45).
  - A variable assigned more than once usually has more than one responsibility; split it (refactoring p. 105).
- evidence:
  - "How do we decide the order of the assignments?" [sicp §3.1.3]
  - "If your function must change the state of something, have it change the state of its owning object." [cleancode p. 45]
  - "Any variable with more than one responsibility should be replaced with a temp for each responsibility." [refactoring p. 105]

### style.data-or-objects
- dial: data-oriented / functional ↔ object-oriented
- ask: Is this type plain data that functions work on, or an object that hides its data behind behaviour; and is it accidentally both?
- schools:
  - SICP (§2.1.1–2.1.2): build a data abstraction by "wishful thinking": write the operations in terms of a constructor and selectors that do not exist yet, then implement them; abstraction barriers let the representation change without touching the code that uses it.
  - Clean Code (ch. 6, pp. 97–101): choose deliberately between objects (hide data, expose behaviour) and data structures (expose data, no behaviour). The Law of Demeter is a rule for objects; for plain data structures "Demeter does not apply". Active Records are data structures, so business rules go in separate objects.
  - Refactoring (ch. 3, p. 71; ch. 8, p. 139): a data class should grow responsibilities until it behaves like an object. Inside a class, two schools on reading fields: direct access (easier to read) or accessors (a subclass can override, values can be initialised lazily).
- tune:
  - more data-oriented or functional -> plain data structures plus functions; chained navigation through plain data is fine (cleancode p. 98); hide the representation behind a constructor and selectors rather than a class hierarchy (sicp §2.1.2).
  - more object-oriented -> move behaviour onto the data class until it takes responsibility (refactoring p. 71); avoid navigating through one object to reach another (cleancode p. 98).
  - more abstraction -> write callers first against the operations you wish you had, then implement them (sicp §2.1.1).
  - simpler -> be one or the other; half-object, half-data hybrids make every change harder (cleancode p. 99).
- choose when:
  - if the type mirrors a database row or a message -> treat it as data and put the rules in separate objects (cleancode p. 101).
  - if a subclass may need to change how a field is read, or the value should be computed on first use -> use accessors inside the class; otherwise direct access reads more easily (refactoring p. 139).
- niche:
  - The Law of Demeter does not apply to plain data structures; the accessor methods are what make a data chain look like a violation (cleancode p. 98).
  - Active Records are data structures; adding business methods to them makes hybrids (cleancode p. 101).
  - "Wishful thinking" as a design technique: program against the operations before choosing the representation (sicp §2.1.1).
  - Direct versus indirect field access inside a class is a real split between schools, and Fowler gives the case for each (refactoring p. 139).
- evidence:
  - "We are using here a powerful strategy of synthesis: wishful thinking." [sicp §2.1.1]
  - "then they naturally expose their internal structure, and so Demeter does not apply." [cleancode p. 98]
  - "Data classes are like children." [refactoring p. 71]

### style.layers
- dial: simple ↔ abstract / architecture-heavy
- ask: How many layers of abstraction should this code have, what vocabulary does each layer speak, and when is a layer only indirection that costs more than it pays?
- schools:
  - SICP (§2.1.2, §2.2.4): stratified design: a system as a sequence of levels, each built from parts treated as primitive at that level, each with its own primitives, means of combination and means of abstraction, in effect a small language per level.
  - Clean Code (ch. 3, pp. 36–37; ch. 11, pp. 168–169): one level of abstraction per function, read top to bottom; at system scale, domain-specific languages raise the level above code idioms and patterns.
  - Refactoring (ch. 2, pp. 52–53, by Kent Beck): indirection cuts both ways; every split adds things to manage and can make code harder to read. It pays when it lets logic be shared, separates intention from implementation, isolates change or encodes conditional logic; indirection that pays for none of these is "parasitic" and should go.
- tune:
  - more abstraction or architecture-heavy -> define levels with their own vocabulary and build each from the one below (sicp §2.2.4); give the domain its own small language (cleancode p. 169).
  - simpler -> remove layers that do not pay: a delegate used in one place, a "flexible" interface that never varied (refactoring pp. 52–53).
- choose when:
  - if changes come at different levels of detail (how an element looks versus how elements are arranged) -> stratify, so each kind of change lands in one level (sicp §2.2.4).
  - if a layer was added for flexibility that never arrived -> take it out (refactoring p. 53).
- niche:
  - The payoff SICP names for stratification is robustness: small changes in the specification need only small changes in the program (sicp §2.2.4).
  - Kent Beck's list of what indirection buys, and its opposite, "parasitic indirection" (refactoring pp. 52–53).
  - Clean Code's DSL section and SICP's levels of language describe the same move from two schools (cleancode p. 169; sicp §2.2.4).
- evidence:
  - "Stratified design helps make programs robust" [sicp §2.2.4]
  - "DSLs, when used effectively, raise the abstraction level above code idioms and design patterns." [cleancode p. 169]
  - "Indirection is a two-edged sword, however." [refactoring p. 52]

### style.function-size
- dial: fewer larger functions ↔ many small functions
- ask: When should a block of code become a function of its own: when it is long, when it does an identifiable job, or when what it does is far from how it does it?
- schools:
  - SICP (§1.1.8): the test is not size: each procedure should do an identifiable task that other procedures can use as a module; helpers can be kept local with internal definitions.
  - Clean Code (ch. 3, pp. 34–41): the test is size: small, then smaller; an indent level of at most one or two; one thing per function; few arguments, and no flag arguments.
  - Refactoring (ch. 3, p. 64): the test is "semantic distance between what the method does and how it does it"; extract even one line if its name says something the code does not.
  - Carmack (2007; see simplicity.md): the opposite direction for code full of state changes: a function called from only one place should usually be inlined, so every change happens in order in front of the reader; mark the sub-steps with comment blocks and bare braced scopes instead.
- tune:
  - simpler, fewer functions -> keep a function whole while it reads as one identifiable task (sicp §1.1.8; refactoring p. 64).
  - inline, for stateful code -> inline single-caller functions so the sequence of state changes is visible; separate the steps with comment blocks and braced scopes (carmack).
  - more decomposition -> apply Clean Code's limits: at most one or two indent levels, and two functions instead of one with a boolean flag (cleancode pp. 35, 41).
- choose when:
  - if a function takes a boolean that switches its behaviour -> split it into two (cleancode p. 41; refactoring p. 68, Replace Parameter with Explicit Methods).
  - if a block needs a comment to say what it does -> extract it and let the name say it (refactoring p. 64).
- books differ: Clean Code sets size limits (functions hardly ever longer than 20 lines, p. 34; one or two indent levels, p. 35); SICP and Fowler judge by the task and by naming, not by length. Code can satisfy one test and fail the other. Carmack goes further the other way: where the code mutates a lot of state, he inlines single-caller functions and accepts flags to keep work in one place, against Clean Code's ban on flag arguments; his stated enemy is unexpected dependency on and mutation of state, which he says functional programming solves more directly.
- niche:
  - Fowler's criterion is semantic distance, not line count (refactoring p. 64).
  - Indent depth as the size limit: at most one or two levels (cleancode p. 35).
  - A boolean parameter is a sign the function does two things (cleancode p. 41).
  - SICP's criterion is reuse as a module, not size (sicp §1.1.8).
  - Carmack's reason to inline is visibility of state changes: "you should be made constantly aware of the full horror of what you are doing" (carmack, 2014 preface).
- evidence:
  - "each procedure accomplishes an identifiable task that can be used as a module in defining other procedures" [sicp §1.1.8]
  - "the indent level of a function should not be greater than one or two." [cleancode p. 35]
  - "not method length but the semantic distance between what the method does and how it does it" [refactoring p. 64]
  - "If a function is only called from a single place, consider inlining it." [carmack]

### style.repetition-and-exits
- dial: functional ↔ imperative
- ask: How is repetition written (recursion, loops, higher-order functions), and how does a function exit (one exit, early returns, guard clauses)?
- schools:
  - SICP (§1.2.1–1.2.2): separates the procedure (recursive in form) from the process it generates (recursive or iterative); with tail calls, iteration is ordinary recursion, and loop constructs are "useful only as syntactic sugar". Tree recursion is natural but can grow exponentially; tabulation (memoization) can make it linear.
  - Clean Code (ch. 3, p. 49): on Dijkstra's single-entry, single-exit rule: in small functions, the occasional multiple return, break or continue does no harm; goto makes sense only in large functions, so avoid it.
  - Refactoring (ch. 9, p. 192): Fowler does not follow the one-exit-point rule; special cases become guard clauses (Replace Nested Conditional with Guard Clauses) and control flags are removed (Remove Control Flag).
- tune:
  - more functional -> write repetition as recursion that generates an iterative process (carry the running result in an argument) where the language eliminates tail calls; memoize tree recursion that repeats work (sicp §1.2.1–1.2.2).
  - more imperative or simpler -> loops with early exits; guard clauses for special cases instead of nested conditionals and control flags (refactoring p. 192; cleancode p. 49).
- choose when:
  - if the natural definition is tree-recursive (counting change, Fibonacci) -> write it recursively first, then tabulate if it is slow (sicp §1.2.2).
  - [inferred] if the language does not eliminate tail calls (Java, Python, most JavaScript engines) -> deep recursion can overflow the stack; use loops or higher-order functions for long sequences.
  - if the function is long -> early exits get harder to follow; shorten the function first (cleancode p. 49).
- niche:
  - In a language with tail calls, while and for are syntactic sugar over recursion (sicp §1.2.1).
  - Tabulation turns some exponential processes, such as counting change, into linear ones (sicp §1.2.2).
  - Clean Code allows multiple returns only on the condition that functions are small (cleancode p. 49).
  - Fowler rejects the one-exit-point rule outright (refactoring p. 192).
- evidence:
  - "special iteration constructs are useful only as syntactic sugar." [sicp §1.2.1]
  - "the occasional multiple return, break, or continue statement does no harm" [cleancode p. 49]
  - "I don't follow the rule about one exit point from a method." [refactoring p. 192]

### style.concurrency
- dial: shared memory with locks ↔ isolated processes passing messages
- ask: When parts of the program run at the same time, do they share data and coordinate with locks, or does each piece of data have one owner and the others send it messages; and what happens to the rest of the program when one part fails?
- schools:
  - SICP (§3.4.1): assignment brings time into programs, and with concurrency the order of events is no longer fixed: Peter and Paul withdrawing from one joint account can leave a balance that depends on how their steps interleave.
  - SICP (§3.4.2): serializers let processes run concurrently while only one procedure in each serialized set runs at a time; with several shared resources comes deadlock, which can be avoided here by always taking the lowest-numbered account first.
  - Effective Go ("Share by communicating"): pass values on channels so only one goroutine has access to a value at a time, and data races cannot occur by design: "Do not communicate by sharing memory; instead, share memory by communicating." It adds that the approach can be taken too far: a reference count may be best done with a mutex around an integer.
  - Armstrong (thesis, ch. 2): each independent activity runs in a completely isolated process; processes share no data and communicate only by messages, so an error in one cannot corrupt a resource another depends on.
  - Armstrong (thesis, §4.3–4.4): "Let some other process do the error recovery", "If you can't do what you want to do, die", "Let it crash", "Do not program defensively": workers do the work and supervisors restart them.
- tune:
  - simpler -> avoid concurrency where one thread is fast enough; where it is needed, give each piece of data one owner (go).
  - more functional -> share only immutable values, so nothing needs a lock (see style.where-state-lives). [inferred]
  - more conventional (shared memory) -> keep each lock around the smallest piece of state, take several locks always in the same order (sicp §3.4.2), and reserve plain mutexes for small things such as counters (go).
  - more fault-tolerant -> isolate work in processes or workers that can fail alone, and put restart logic in a supervisor rather than in every function (armstrong).
  - with AI-generated code -> [inferred] generated concurrent code tends to share a map or list under a lock; ask who owns each piece of state and whether a queue or channel would remove the lock.
- choose when:
  - if two activities update the same record -> serialize access to it, or give it one owner that receives the changes as messages (sicp §3.4.2; go).
  - if a failure in one task must not take down the others -> isolate tasks and supervise them (armstrong).
  - if the shared thing is a tiny counter -> a mutex is fine; channels can be overkill (go).
  - if the code must take several locks -> fix the order, or redesign so it needs only one (sicp §3.4.2).
- niche:
  - Go's own documentation warns its slogan "can be taken too far" (go).
  - Armstrong distinguishes exceptions (the run-time system does not know what to do) from errors (the programmer does not know what to do), and lets the process crash in the second case (armstrong, §4.4).
  - SICP's deadlock fix, numbering accounts and locking the lowest first, works for that problem but not for all (sicp §3.4.2).
- evidence:
  - "Deadlock is always a danger in systems that provide concurrent access to multiple shared resources." [sicp §3.4.2]
  - "Do not communicate by sharing memory; instead, share memory by communicating." [go]
  - "Such processes should share no data, and only communicate by message passing." [armstrong]
