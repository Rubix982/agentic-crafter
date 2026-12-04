# Functional voices: errors, boundaries, effects, glue

Sources (kept locally, not in this repository; quotes are checked by `agents/researcher/findings/cite-audit/style_audit.py`, results in `verified.tsv`). Fetched 2026-11-28:
- hughes: John Hughes, "Why Functional Programming Matters", The Computer Journal 32(2), 1989 (author's 1990 version), https://www.cse.chalmers.se/~rjmh/Papers/whyfp.pdf. Cited by PDF page.
- tarpit: Ben Moseley & Peter Marks, "Out of the Tar Pit" (2006), https://curtclifton.net/papers/MoseleyMarks06a.pdf. Cited by PDF page.
- Added R-078/R-081, fetched 2026-12-04, cited as whole documents: cardelli: Luca Cardelli, "Type Systems", CRC Handbook of Computer Science and Engineering, 2nd ed., ch. 97 (2004), http://lucacardelli.name/papers/typesystems.pdf; gao: Zheng Gao, Christian Bird & Earl T. Barr, "To Type or Not to Type: Quantifying Detectable Bugs in JavaScript", ICSE 2017, https://earlbarr.com/publications/typestudy.pdf; hickeyep: Rich Hickey, "Effective Programs: 10 Years of Clojure" (Clojure/conj 2017), community transcript at github.com/matthiasn/talk-transcripts (a transcript of a talk, not a text by the speaker).
- king: Alexis King, "Parse, don't validate" (2019), https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/. Cited by section.
- minsky: Yaron Minsky, "Effective ML Revisited" (Jane Street blog, 2011), https://blog.janestreet.com/effective-ml-revisited/. Cited by section.
- wlaschin: Scott Wlaschin, "Against Railway-Oriented Programming" (fsharpforfunandprofit.com, 2019), https://fsharpforfunandprofit.com/posts/against-railway-oriented-programming/. Whole article.
- seemann: Mark Seemann, "Impureim sandwich" (2020), https://blog.ploeh.dk/2020/03/02/impureim-sandwich/. Whole article.
- sicp, cleancode, refactoring: as in core.md.

"Niche" here means not among the claims Claude wrote from memory before reading these sources (experiments/coding-recall/memory-fp.md).

### style.errors
- dial: functional (errors as values) ↔ exceptions
- ask: When something can go wrong, does the function return the failure as a value the caller must handle (a Result or option type), or throw; and who actually needs to see the error?
- schools:
  - Clean Code (ch. 7, pp. 104–111): exceptions rather than return codes; do not return null, because one missing null check sends the program "spinning out of control"; Special Case objects for the normal-but-different path.
  - Wlaschin (functional, the author of railway-oriented programming): a Result type for expected domain failures, composed so failures pass along; then eight reasons not to use it: when you need diagnostics, to reinvent try/catch, when you should fail fast, for private control flow (a local exception is fine), when no caller cares why (return an option), for every possible I/O error, in performance-sensitive code, and when OO callers must consume it.
  - SICP: silent; programs signal with (error ...).
- tune:
  - more functional -> return Result for failures the caller is expected to handle (a declined payment, a rejected form), and compose the steps so a failure skips the rest (wlaschin).
  - simpler -> exceptions for the unexpected; an option instead of a Result when callers only need "it didn't work" (wlaschin #4, #5).
  - more object-oriented -> exceptions plus Special Case objects in place of null (cleancode pp. 109–111).
- choose when:
  - if the caller decides what to do per kind of failure -> Result.
  - if the program cannot continue -> fail fast with an exception (wlaschin #3).
  - if you need a stack trace or the error's location -> exceptions (wlaschin #1).
  - if the logic is private and the early exit is local (walking a tree, a small service) -> a locally defined exception that never crosses the boundary (wlaschin #4).
  - if the API is called from object-oriented code -> use that code's idiom, "even – shock horror – using null on occasion" (wlaschin #8).
- books differ: Clean Code's "exceptions rather than return codes" targets return codes the caller can forget to check. A typed Result the compiler makes the caller handle is a different thing, so the two schools agree that errors must not be silently ignored and disagree about how. [inferred]
- niche:
  - The inventor of railway-oriented programming argues against using it everywhere; Result is "a glorified boolean with extra information", for expected control flow only (wlaschin #1).
  - Exceptions for private, complicated control flow are fine when they cannot escape (wlaschin #4).
  - "Apathy": if no caller cares about the error cases, return an option (wlaschin #5).
  - For I/O it depends on the domain: a word processor expects missing files, but a missing config file should stop the program (wlaschin #6).
- evidence:
  - "Instead, think of Result as a glorified boolean with extra information." [wlaschin]
  - "we are essentially creating work for ourselves and foisting problems upon our callers." [cleancode p. 110]

### style.parse-at-the-boundary
- dial: functional / type-driven ↔ defensive checks where used
- ask: Is untrusted or loosely structured input checked once, at the boundary, and turned into a type that cannot hold invalid values; or checked again wherever it is used?
- schools:
  - King (2019): parse, don't validate: a parser returns a more precise type that keeps what it learned, a validator throws it away. Scattered checks ("shotgun parsing", from the LangSec literature) let a program act on the valid part of an input before finding the invalid part, and then it must roll back what it already did, which is often impossible.
  - Minsky (2011): make illegal states unrepresentable: replace a record of optional fields that are valid only in some states with a variant, one case per state, each carrying only its own fields.
  - Refactoring (ch. 9, p. 216): Introduce Assertion: make an assumption about the program's state explicit with an assertion where the code relies on it; checks live where the assumption is used.
- tune:
  - more functional or type-driven -> parse once at the boundary into precise types (a non-empty list, a map with no duplicate keys, one variant per state), so downstream code cannot receive bad values (king; minsky).
  - more object-oriented -> a type whose constructor rejects invalid values and whose module alone keeps its invariants, so "validators look like parsers" (king).
  - simpler -> [inferred] in a dynamically typed language, one validation step at the boundary, before anything is acted on, still avoids shotgun parsing even if the type cannot record it.
- choose when:
  - if a check returns nothing and its result can be ignored -> return the refined value instead, so the check cannot be skipped (king).
  - if a record carries optional fields that only make sense in some states -> one variant per state (minsky).
  - if only one code branch needs the more precise form -> parse when that branch is chosen, not earlier (king).
  - if the property is impractical to encode in the type (an integer within a range) -> hide the representation behind an abstract type with a checked constructor (king).
- niche:
  - "Push the burden of proof upward as far as possible, but no further" (king).
  - Moving a precise type up the call chain: change a function to take a Map instead of a list of pairs, then follow the type errors upward until you reach the place the value is created (king).
  - Do not "just stick a Bool in a record" because the function you are writing needs it (king).
  - The real cost of scattered checks is state: half-processed input that must be rolled back (king, "The danger of validation").
- evidence:
  - "Push the burden of proof upward as far as possible, but no further." [king section "Parsing, not validating, in practice"]
  - "Make illegal states unrepresentable" [minsky section "Make illegal states unrepresentable"]
  - "Make the assumption explicit with an assertion." [refactoring p. 216]

### style.effects-at-the-edges
- dial: functional core ↔ effects throughout
- ask: Where does input and output happen (database, network, clock, screen): at the entry point, around a core of pure functions, or anywhere in the call tree?
- schools:
  - Seemann (2020): the impure/pure/impure "sandwich": gather data from impure sources, call a pure function with it, then change state based on what it returned. Pure functions cannot call impure actions, but impure actions can call pure functions, so the entry point is always impure.
  - Moseley & Marks (2006): avoid state and control wherever they are not truly essential, and separate what remains from the rest; "power corrupts": be wary of any language that even permits state.
  - Clean Code (ch. 11, p. 155): the object-oriented counterpart: move all construction to main and design the rest of the system assuming objects arrive built and wired.
- tune:
  - more functional -> read everything the decision needs first, compute the decision in a pure function, then write the results (seemann).
  - more object-oriented -> build repositories, clocks and gateways in main and pass them in; business objects call them through interfaces (cleancode p. 155).
  - simpler -> [inferred] a short script that reads, computes, then writes is already a sandwich; it needs no extra layers to become one.
- choose when:
  - if the logic is hard to test because it reaches the database or the clock -> move those calls to the edges and test the pure middle directly (seemann). [inferred: the testing benefit]
  - if the decision needs data that depends on an earlier decision's I/O (read A, decide whether to read B) -> one sandwich does not fit; [inferred] stack several, or accept effects behind an interface in the core.
- niche:
  - Observing the result of a pure computation is itself a side effect, so even functional software needs an impure entry point (seemann).
  - The pure middle of the sandwich is often a single line, even when it does significant work (seemann).
  - The Tar Pit authors distrust ML and Scheme because they permit state at all, however much they discourage it (tarpit p. 12).
- evidence:
  - "Impure actions can call pure functions." [seemann]
  - "we need to be very wary of any language that even permits state" [tarpit p. 12]
  - "move all aspects of construction to main, or modules called by main" [cleancode p. 155]

### style.modularity-glue
- dial: functional ↔ object-oriented (how parts are joined)
- ask: What lets this problem be split into parts that can be reused separately: classes and interfaces, or higher-order functions and lazy sequences that separate producing values from choosing among them?
- schools:
  - Hughes (1990): how you can divide a problem depends on how you can glue the solutions back together. Functional languages add two kinds of glue: higher-order functions and lazy evaluation. Laziness lets a generator of candidates (possibly infinite) be written separately from the selector that decides when to stop.
  - SICP (§2.2.3): sequences as conventional interfaces: organise a program as stages that pass "signals" (lists) from one to the next, so stages can be mixed and matched.
  - Clean Code (ch. 10, p. 149): the object-oriented glue is the Open-Closed Principle: classes open for extension, closed for modification, so new behaviour arrives as a new class.
- tune:
  - more functional -> write a generator of approximations or candidates and a separate selector (within a tolerance, best in a game tree) (hughes); express processing as a pipeline of sequence stages (sicp §2.2.3).
  - more object-oriented -> isolate what varies behind an interface so a change is a new class, not an edit (cleancode p. 149).
  - simpler -> [inferred] a loop that generates and tests in one place is fine until either the generation or the stopping rule needs to vary on its own.
- choose when:
  - if the stopping rule varies independently of how candidates are produced (iterative approximation, search with different cut-offs) -> separate generator and selector (hughes).
  - if the language evaluates eagerly (most mainstream languages) -> [inferred] use iterators, generators or streams to get the same separation explicitly.
- niche:
  - Decomposition is limited by composition: "the ways in which one can divide up the original problem depend directly on the ways in which one can glue solutions together" (hughes p. 3).
  - Scope rules and separate compilation "only help with clerical details", in Hughes's view (hughes p. 3).
  - Laziness works as glue in functional languages because they use it for every call, so any part of a program can be split this way (hughes p. 9).
- evidence:
  - "Lazy evaluation is perhaps the most powerful tool for modularisation in the functional programmer's repertoire." [hughes p. 9]
  - "concentrate on the “signals” that flow from one stage in the process to the next" [sicp §2.2.3]
  - "Classes should be open for extension but closed for modification." [cleancode p. 149]

### style.static-or-dynamic-types
- dial: static types ↔ dynamic types
- ask: Should this code carry static type annotations checked before it runs, or rely on run-time checks and tests; and if typed, how much of the program's information should be fixed into types?
- schools:
  - Cardelli (introduction): "The fundamental purpose of a type system is to prevent the occurrence of execution errors during the running of a program." He separates trapped errors, which stop the computation at once, from untrapped ones, which go unnoticed and later cause arbitrary behaviour; checks are static where possible and otherwise dynamic, and comments and conventions do not count as type declarations.
  - Gao, Bird & Barr (ICSE 2017): they sampled 400 fixed bugs from public JavaScript projects, added annotations to the code just before each fix, and found that Flow 0.30 and TypeScript 2.0 each detected 15%; they call this conservative, since public bugs had already survived testing and review.
  - Gao, Bird & Barr: the largest group of undetected bugs, 55%, were specification errors (186 bugs): the code did not do what the specification required, a kind of fault their type checkers could not detect.
  - Hickey, "Effective Programs" (2017, talk): "situated" programs run for years, handle open, irregular information from the world, and the costliest problems are misconceptions about the domain, not type errors; with types around information "you're going to have a proliferation of non-composable types", each a little parochialism around a piece of data.
  - King and Minsky (style.parse-at-the-boundary): types are most useful where untrusted data enters and where they make illegal states unrepresentable.
- tune:
  - more static -> annotate the boundaries first (public functions, API payloads, database rows) and let inference fill in the rest; parse input into precise types once (see style.parse-at-the-boundary).
  - more dynamic -> keep data as plain maps with names, check shapes at the edges with run-time validation, and rely on tests; suits exploratory work and open-ended information (hickeyep).
  - middle -> gradual typing: add annotations where bugs recur or where many people touch the code; Gao et al.'s 15% came from adding annotations only around the buggy lines (gao).
  - with AI-generated code -> [inferred] a type checker is a cheap, automatic reviewer of generated code; it catches the 15% kind of bug, not the 55% kind, so tests that state the specification are still needed (see style.test-first).
- choose when:
  - if the code is shared by many people or long-lived -> types pay off as checked documentation and catch a measurable share of bugs before release (gao; cardelli).
  - if the program mostly moves open-ended records between systems -> keep the information generic and validate at the boundaries rather than mirroring every shape in a type (hickeyep).
  - if the bugs you see are wrong behaviour rather than wrong values -> types will not help much; write the specification as tests (gao).
- niche:
  - 15% is a floor: the study counted only bugs that had already escaped testing and review (gao).
  - Cardelli: "Program comments and conventions do not have these properties", meaning checked, enforceable declarations (cardelli).
  - Hickey's complaint is about types for information (records, entities), not about types as such (hickeyep).
- evidence:
  - "The fundamental purpose of a type system is to prevent the occurrence of execution errors during the running of a program." [cardelli]
  - "both Flow 0.30 and TypeScript 2.0 successfully detect 15%" [gao]
  - "you're going to have a proliferation of non-composable types" [hickeyep]
