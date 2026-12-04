# The simplicity dial: when to stop abstracting

Sources (kept locally, not in this repository; quotes are checked by `agents/researcher/findings/cite-audit/style_audit.py`, results in `verified.tsv`). Fetched 2026-11-28; all cited as whole texts:
- hickey: Rich Hickey, "Simple Made Easy" (Strange Loop, 2011), transcript by Matthias Nehlsen, https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/SimpleMadeEasy.md.
- metz: Sandi Metz, "The Wrong Abstraction" (2016), https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction.
- fowler: Martin Fowler, "Yagni" (bliki, 2015), https://martinfowler.com/bliki/Yagni.html.
- carmack: John Carmack on inlined code (2007 email, published with a 2014 preface by Jonathan Blow), http://number-none.com/blow/john_carmack_on_inlined_code.html.
- tef: tef, "Write code that is easy to delete, not easy to extend" (2016), https://programmingisterrible.com/post/139222674273/write-code-that-is-easy-to-delete-not-easy-to (saved from the Internet Archive; the site refuses automated fetches).
- cleancode, sicp: as in core.md.
- pragprog: Hunt & Thomas, *The Pragmatic Programmer* (1999), "The Evils of Duplication", printed pages (added R-155).

"Niche" here means not among the claims Claude wrote from memory before reading these sources (experiments/coding-recall/memory-simple.md).


Added R-110: pragprog: Andrew Hunt & David Thomas, *The Pragmatic Programmer* (1999), "Algorithm Speed", printed pages; pike: Rob Pike, "Notes on Programming in C" (1989), section "Complexity".

### style.duplication-or-abstraction
- dial: simple (tolerate duplication) ↔ abstract (extract shared code)
- ask: When the same code appears twice, extract it now, wait until more uses show its real shape, or, if an existing shared function keeps growing parameters and special cases, take it apart again?
- schools:
  - Clean Code (ch. 3, p. 48): duplication "may be the root of all evil in software"; extract it.
  - SICP (§1.3): capture a repeated pattern as a higher-order procedure (sum-integers, sum-cubes, pi-sum become one sum).
  - tef (2016): copy-paste first, because reusable code is easier to build in hindsight from a couple of real uses; pull code up into a function once it has been pasted "enough times", starting with stateless utilities.
  - Metz (2016): duplication is far cheaper than the wrong abstraction. Shared code that has grown parameters and conditionals for different callers is the wrong abstraction; inline it back into every caller, delete what each caller does not use, then look again.
  - Carmack (2007): even so, "code duplication is a greater evil" than the second-order problems of sharing; his remedy is to arrange the work to happen in one place, perhaps with flags, and inline it there.
  - The Pragmatic Programmer (pp. 26–33), the original DRY: "Every piece of knowledge must have a single, unambiguous, authoritative representation within a system" (tip 11). It is about knowledge, in specifications, processes and programs, not only code: with the same thing in two places, "It isn't a question of whether you'll remember: it's a question of when you'll forget." Four sources: imposed (the environment seems to require it; generate one representation from the other), inadvertent (design mistakes such as a Line storing a length derivable from its ends), impatient (copying under time pressure; Y2K) and interdeveloper (a US state audit found over 10,000 programs, each with its own Social Security number validation); tip 12, "Make It Easy to Reuse".
- tune:
  - simpler -> leave the second copy; extract when a third use shows what is really common (tef). [inferred: "third"; tef says "a couple of examples"]
  - more abstraction -> extract on the first repetition and name the pattern (cleancode p. 48; sicp §1.3).
  - back out -> if a shared function's parameters mostly select which branch runs, inline it into each caller, delete the unused branches, and re-extract only what is truly common (metz).
- choose when:
  - if callers pass flags or options that make the shared code behave differently for each -> it is the wrong abstraction (metz).
  - if the duplicated code is a stateless utility ("open a config file and give me a hash table") -> extract it (tef, step 2).
  - if the copies represent the same piece of knowledge, so they must change together (a rule that must never diverge, such as a tax rate) -> give it one authoritative representation now; this is what DRY forbids (pragprog p. 27). [inferred: that two blocks of similar code encoding different knowledge fall outside DRY, which would reconcile it with Metz and tef]
- books differ: Clean Code and Carmack treat duplication as the greater evil; Metz and tef treat a premature or wrong abstraction as the greater evil. They agree on the tool (one place for one idea) and disagree on timing. The Pragmatic Programmer frames DRY as duplicated knowledge rather than duplicated text, which narrows the dispute without settling it.
- niche:
  - The sunk-cost trap: the more complicated a wrong abstraction has become, the more its presence seems to argue that it must be important, so people keep extending it (metz).
  - After inlining a wrong abstraction, the callers often turn out to have been running fairly different code all along (metz).
  - "It's simpler to delete the code inside a function than it is to delete a function" (tef, step 1).
  - Metz allows a few conditionals for a while "to gain insight", but not as a destination (metz).
- evidence:
  - "If you find yourself passing parameters and adding conditional paths through shared code, the abstraction is incorrect." [metz]
  - "easier to do in hindsight with a couple of examples of use in the code base" [tef]
  - "Duplication may be the root of all evil in software." [cleancode p. 48]
  - "It isn’t a question of whether you’ll remember: it’s a question of when you’ll forget." [pragprog p. 27]
  - "In almost all cases, code duplication is a greater evil than whatever second order problems arise" [carmack]

### style.simple-not-easy
- dial: simple (untangled) ↔ easy (familiar, near at hand)
- ask: When choosing a construct or a design, is it chosen because it is familiar and quick to reach for, or because it keeps separate things separate; and can each part be understood without pulling in another?
- schools:
  - Hickey (2011): "simple" means not braided together, which can be judged from the artefact; "easy" means near at hand or familiar, which depends on the person. Complexity is "complecting": interleaving things such as state with value, what with how, when with where. People can keep only a few things in mind at once, so every tangle costs understanding.
  - Clean Code (ch. 12, p. 172, Kent Beck's simple design rules): a design is simple if it runs all the tests, contains no duplication, expresses the programmer's intent, and minimises the number of classes and methods, in that order.
  - Moseley & Marks (tarpit): complexity comes mainly from state and control; avoid them where not essential, separate the rest (see style.effects-at-the-edges).
- tune:
  - simpler, Hickey's sense -> pull apart what is braided: values instead of mutable state, plain data instead of objects for information, queues to separate when from where, rules or declarative data for conditions (hickey).
  - simpler, Beck's sense -> fewer classes and methods once tests pass, duplication is gone and intent is clear (cleancode p. 172).
  - easier -> the familiar construct, accepting that its tangles stay. [inferred: the trade the talk warns about]
- choose when:
  - if changing one part forces you to understand another unrelated part -> they are complected; separate them (hickey).
  - if a construct is chosen because the team already knows it -> ask what complexity it brings with it; Hickey calls that complexity "incidental" (hickey).
- books differ: Beck's rules measure simplicity by counting (fewer classes and methods); Hickey measures it by entanglement, and separating braided concerns can mean more parts, not fewer.
- niche:
  - A method for taking a design apart: ask of each decision what its who, what, when, where, why and how aspects are, and separate them (hickey).
  - Information is simple, and wrapping it in objects with their own interfaces is a way to ruin it; objects were made for things like I/O devices (hickey).
  - The juggling limit: the best jugglers manage about nine or twelve balls, not twenty or a hundred, and programmers are all statistically at the same point relative to the complexity they can create (hickey).
  - "I don't know; I don't want to know" as a design stance for keeping parts ignorant of each other (hickey).
- evidence:
  - "The only thing you can possibly do with information is ruin it." [hickey]
  - "Minimizes the number of classes and methods" [cleancode p. 172]

### style.build-for-now
- dial: simple (build for today) ↔ extensible (build for expected change)
- ask: Should this code include hooks, options or abstractions for a feature that is expected but not yet required, or only what the current requirement needs, kept easy to change or delete later?
- schools:
  - Fowler (2015): YAGNI: a capability built for a presumptive feature costs the effort to build it, delays what is needed now, and adds complexity every other change must carry; if the guess was wrong, it also costs a repair. It is "only a viable strategy if the code is easy to change": refactoring, tests and continuous delivery are not YAGNI violations, they are what make it safe.
  - tef (2016): count code as "lines spent", not produced; write code that is easy to delete rather than easy to extend; keep the parts that are hard to delete (libraries, platform code) away from business logic that changes constantly.
  - Clean Code (ch. 10, p. 149): the Open-Closed Principle: open for extension, closed for modification, so new behaviour arrives as new code (see style.modularity-glue).
- tune:
  - simpler -> build only what the current requirement needs, and invest instead in tests and refactoring so the later change is cheap (fowler).
  - more extensible -> add the extension point when the second variation actually exists (cleancode p. 149). [inferred: "when it exists"]
  - easy to delete -> keep business logic in plain, separate pieces you could remove whole; it is easier to delete a whole lump than to remove it piece by piece (tef).
- choose when:
  - if preparing for the future adds no complexity now (a better name, a cleaner seam) -> YAGNI has nothing to object to (fowler).
  - if the code has no tests and is hard to refactor -> YAGNI turns risky, because the later change will be expensive; fix that first (fowler).
  - if the variation is certain and near (a second payment provider is signed) -> build the extension point now. [inferred]
- niche:
  - YAGNI applies only to complexity added now for later use; future-minded work that adds no complexity is outside it (fowler).
  - YAGNI depends on malleable code and is "not a justification for neglecting the health of your code base" (fowler).
  - "Lines spent", after Dijkstra: deleting code lowers maintenance cost (tef).
  - Sometimes the right move is to "write a big lump of code" for messy business logic and break it into pieces only when the seams are clear (tef, steps 5–6).
- evidence:
  - "Yagni is only a viable strategy if the code is easy to change" [fowler]
  - "when we delete lines of code, we are lowering the cost of maintenance" [tef]
  - "Classes should be open for extension but closed for modification." [cleancode p. 149]

### style.measure-first
- dial: optimise up front ↔ measure first, then optimise
- ask: Before making code faster, has anyone measured where the time goes, estimated how the cost grows with input size, and checked whether a simpler algorithm is fast enough at the sizes this code will actually see?
- schools:
  - Pike, "Notes on Programming in C" (section "Complexity"): Rule 1, "You can't tell where a program is going to spend its time"; Rule 2, measure, and don't tune for speed until you have, "and even then don't unless one part of the code overwhelms the rest"; Rule 3, fancy algorithms are slow when n is small, and n is usually small; Rule 4, fancy algorithms are buggier; Rule 5, data dominates: choose the right data structures and the algorithms become self-evident.
  - The Pragmatic Programmer (p. 181): tip 45, "Estimate the Order of Your Algorithms": a loop inside a loop is quadratic; if the counts depend on outside factors (records in a nightly batch, names in a list), consider what large values do to time and memory.
  - The Pragmatic Programmer (p. 182): tip 46, "Test Your Estimates": the only timing that counts is your code in production with real data; use profilers and plot counts against input size. "Best Isn't Always Best": for small inputs an insertion sort does as well as quicksort and is quicker to write and debug; beware high setup costs; "be wary of premature optimization".
- tune:
  - simpler -> keep the straightforward algorithm and data structure until a measurement shows this code dominates (pike; pragprog p. 182).
  - faster -> profile first; then attack the one part that overwhelms the rest, and re-measure (pike).
  - more robust at scale -> estimate the big-O of every loop whose count comes from outside data, and test with large and with already-sorted inputs (pragprog pp. 181–182).
  - with AI-generated code -> [inferred] generated "optimisations" (caches, custom data structures, parallelism) add code paths and bugs; ask for the measurement that justifies each one, and keep the simple version when there is none.
- choose when:
  - if n is small and bounded -> the simple algorithm wins; don't get fancy (pike, Rule 3; pragprog p. 182).
  - if n grows with users or data -> estimate the order now, so a quadratic loop is not discovered in production (pragprog p. 181).
  - if code feels slow -> measure where the time goes before changing anything (pike, Rules 1–2; hpm.measure-response-time for databases).
- niche:
  - Pike's list of data structures that suffice for almost all practical programs: array, linked list, hash table, binary tree (pike).
  - Random test inputs can hide the case where a sort meets already-ordered data (pragprog p. 182).
- evidence:
  - "Rule 2. Measure. Don't tune for speed until you've measured" [pike]
  - "Also be wary of premature optimization." [pragprog p. 182]
