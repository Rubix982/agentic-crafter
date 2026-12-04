# Coding styles, testing branch: how code-level tests are written

Sources (kept locally; quotes checked by `style_audit.py`, results in `verified.tsv`):
- cleancode: Robert C. Martin, *Clean Code* (2008), ch. 9 "Unit Tests", printed pages.
- goos: Steve Freeman & Nat Pryce, *Growing Object-Oriented Software, Guided by Tests* (2009), printed pages.
- welc: Michael Feathers, *Working Effectively with Legacy Code* (2004), printed pages.
- quickcheck: Koen Claessen & John Hughes, "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs", ICFP 2000, https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/quick.pdf.
- fowlermocks: Martin Fowler, "Mocks Aren't Stubs" (2 January 2007), https://martinfowler.com/articles/mocksArentStubs.html.
- pragprog: Andrew Hunt & David Thomas, *The Pragmatic Programmer* (1999), "Debugging", printed pages.
- pressman: Roger S. Pressman & Bruce R. Maxim, *Software Engineering: A Practitioner's Approach*, 8th ed. (2014), section 22.9 "The Art of Debugging", printed pages.
- coder: Robert C. Martin, *The Clean Coder* (2011), printed pages.
- cockburn: Alistair Cockburn & Laurie Williams, "The Costs and Benefits of Pair Programming" (XP2000), saved from the Internet Archive because the original NCSU host no longer resolves.
- peng: Sida Peng, Eirini Kalliamvakou, Peter Cihon & Mert Demirer, "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot" (arXiv 2302.06590, 2023).
- metr, metrupdate: METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity" (10 July 2025) and its update (24 February 2026), the same texts the company brain cites.

Architecture-level testing (outside-in slices, testing in isolation, misbehaving dependencies) is in the system-design brain: goos.check-from-outside, goos.thinnest-end-to-end-slice, accelerate.test-in-isolation, releaseit.test-against-misbehaving-systems.


Added R-098: review: Google Engineering Practices, code review guide ("The Standard of Code Review", "Small CLs", "Speed of Code Reviews", "What to look for in a code review"), https://google.github.io/eng-practices/review/, fetched 2026-12-04, cited by section.

### style.test-first
- dial: test first ↔ test after
- ask: Is each test written before the code it checks, as its specification, or after, to confirm what was built; and when a model writes the code, who writes the tests?
- schools:
  - Clean Code (ch. 9, pp. 122–123): the three laws of test-driven development: no production code before a failing unit test; no more test than is enough to fail ("not compiling is failing"); no more production code than is enough to pass. The cycle is about thirty seconds, and the tests grow to rival the production code in size.
  - Clean Code (pp. 123–124): a team Martin coached let its tests be "quick and dirty". The suite grew too costly to change and was discarded; the defect rate rose, developers stopped cleaning code for fear of breaking it, and the code rotted. Test code must be kept as clean as production code.
  - Clean Code (p. 130): the dual standard: tests may be inefficient in memory or CPU, but never unclean.
  - QuickCheck (conclusions): stating properties explicitly pays off at once, in understanding of the program, before any bug is found.
- tune:
  - more rigorous -> the three laws, with tests seconds ahead of the code (cleancode p. 122).
  - simpler -> tests may come after the code, but a change is not done until it is tested, and the tests are kept clean or they will be lost (cleancode p. 123).
  - with an AI writing the code -> [inferred] the person writes, or at least reads and fixes, the tests before the model writes the implementation; tests the model writes after its own code can encode its own mistake. The change-cost benchmark in this repository (E-032) measures tests this way: run against a correct reference and against seeded bugs.
- choose when:
  - if a model writes the implementation -> settle the tests first and treat them as the part of the specification you own. [inferred]
  - if the tests have become hard to change -> clean them now; the alternative Martin saw was deleting the suite (cleancode p. 123).
  - if you do not yet know what the code should do -> explore without tests, then write the tests before the real version. [inferred]
- niche:
  - The discarded test suite, and what followed: more defects, fear of change, rot (cleancode p. 123).
  - "Not compiling is failing" is part of the second law (cleancode p. 122).
  - Tests may be slow or wasteful, never unclear (cleancode p. 130).
- evidence:
  - "You may not write production code until you have written a failing unit test." [cleancode p. 122]
  - "having dirty tests is equivalent to, if not worse than, having no tests" [cleancode p. 123]
  - "Test code is just as important as production code." [cleancode p. 124]

### style.mocks-or-real
- dial: mockist (London) ↔ classical (Detroit)
- ask: In a unit test, are collaborators replaced by mocks that check which calls were made, or are real objects used and the resulting state checked; and what happens with code you do not own?
- schools:
  - Fowler (2007): classical TDD uses real objects where it can and a double only for awkward collaborators; mockist TDD mocks every collaborator with interesting behaviour. Mockist tests are coupled to the implementation, so changing the calls between objects breaks them and refactoring gets harder; classical tests let one bug ripple into failures across many tests. Fowler counts himself a classicist.
  - GOOS (pp. 69–70): only mock types that you own. Mocking a third-party API needs complicated setup, and the mock may not behave like the library, which must be rechecked on every upgrade. Instead, write a thin adapter in your own domain's terms, mock the adapter, and test the adapter against the real library with a few focused integration tests.
  - Feathers (p. 14): a test that talks to a database, crosses a network, touches the file system or needs special environment setup is not a unit test. Such tests are worth having, but keep them apart so the fast ones can run on every change.
- tune:
  - more object-oriented -> mockist, mocking roles your own code defines (goos p. 69).
  - simpler -> classical: real objects, doubles only where a collaborator is slow or awkward (fowlermocks).
  - more functional -> [inferred] pure code needs no mocks; keep effects at the edges (style.effects-at-the-edges) and test the core with plain values.
- choose when:
  - if the collaborator is a third-party API or a vendor SDK -> do not mock it directly; wrap it in an adapter you own and integration-test the adapter (goos p. 70).
  - if refactoring keeps breaking tests while behaviour stays the same -> the tests are coupled to calls, not results; check state instead (fowlermocks).
  - if one bug breaks dozens of tests -> the tests are too coarse; narrow them (fowlermocks).
  - if the suite is too slow to run on every change -> separate the tests that touch databases, networks or files (welc p. 14).
- niche:
  - "Only mock types that you own", and the hidden cost of re-validating mocks on each library upgrade (goos pp. 69–70).
  - The adapter layer is kept as thin as possible, so little untestable code remains (goos p. 70).
  - Feathers' four signs that a "unit test" is something else (welc p. 14).
- evidence:
  - "Only Mock Types That You Own" [goos p. 69]
  - "We keep this layer as thin as possible" [goos p. 70]
  - "Coupling to the implementation also interferes with refactoring" [fowlermocks section "Coupling Tests to Implementations"]
  - "Personally I've always been a old fashioned classic TDDer" [fowlermocks section "So should I be a classicist or a mockist?"]
  - "Unit tests run fast. If they don't run fast, they aren't unit tests." [welc p. 14]

### style.changing-untested-code
- dial: pin the behaviour first ↔ change it and see
- ask: Before changing code that has no tests, including generated code nobody has read closely, how do you get it under test, and how do you add new behaviour without disturbing the old?
- schools:
  - Feathers (preface; p. 16): legacy code is code without tests. The legacy code dilemma: to change code safely you need tests in place, and to put tests in place you often have to change the code.
  - Feathers (p. 186): characterization tests record what the code actually does, not what it should do. Put the code in a harness, write an assertion you know will fail, let the failure tell you the behaviour, then change the assertion to expect it.
  - Feathers (p. 31): a seam is a place where behaviour can be changed without editing at that place, which is how dependencies are broken to get code into a test.
  - Feathers (pp. 59–62): sprout method: write the new behaviour as a new, tested method and call it from the old code. The cost is that the old method stays untested and unimproved for now.
  - Feathers (p. 13): a unit test that takes a tenth of a second is slow; at 30,000 tests that is close to an hour per run.
- tune:
  - safer -> characterization tests around the part you will change, then refactor under them (welc p. 186).
  - faster -> sprout the new behaviour into new, tested code and leave the old code as it is for now (welc p. 59).
  - with an AI making the change -> [inferred] have it write characterization tests of the current behaviour first, run them against the unchanged code, and only then let it edit.
- choose when:
  - if you must change code that has no tests -> characterize the behaviour you are about to touch first (welc p. 186).
  - if the new behaviour can be written entirely as new code -> sprout it (welc p. 59).
  - if a class cannot be created in a test harness -> look for a seam before rewriting it (welc p. 31).
  - if a characterization test reveals behaviour that looks wrong -> record it as it is, and change it later as a separate, deliberate step. [inferred]
- niche:
  - The algorithm of asserting something you know is false and letting the failure report the truth (welc p. 186).
  - Sprouting is an admitted retreat: it gives up on the old method for now (welc p. 62).
  - A tenth of a second per test is already too slow (welc p. 13).
- evidence:
  - "When we change code, we should have tests in place. To put tests in place, we often have to change code." [welc p. 16]
  - "A characterization test is a test that characterizes the actual behavior of a piece of code." [welc p. 186]
  - "A seam is a place where you can alter behavior in your program without editing in that place." [welc p. 31]
  - "A unit test that takes 1/10th of a second to run is a slow unit test." [welc p. 13]

### style.examples-or-properties
- dial: example-based tests ↔ property-based tests
- ask: Do the tests check chosen input-output examples, or properties that must hold for every input, checked against many generated inputs?
- schools:
  - QuickCheck (Claessen & Hughes, 2000): properties are written as code and checked on random inputs from generators. The distribution of test data matters: a precondition such as "the list is ordered" skews generated cases towards trivial ones (in their example only 19 of 100 tests used a list longer than one element), so measure what was actually tested. In their unifier case study the tool found no errors in the code but did find errors in the specification.
  - Clean Code (pp. 130–131): example tests with one concept each, in a given-when-then style. Martin calls "one assert per test" a good guideline, keeps the number of asserts minimal, but prefers several asserts to duplicated setup.
- tune:
  - more functional -> properties; pure functions make local, fine-grained properties easy (quickcheck).
  - simpler -> examples for the cases you know, plus a property for each real invariant (round trip, idempotence, ordering). [inferred]
  - with an AI writing the code -> [inferred] a property states what must hold for all inputs, which is harder to satisfy by special-casing than a handful of examples.
- choose when:
  - if a function has an inverse or an invariant (parse and print, sort, apply twice) -> write it as a property (quickcheck).
  - if a property has a precondition -> count how many generated cases satisfy it and how many are trivial (quickcheck).
  - if a property fails -> check the property before the code; specifications are wrong too (quickcheck).
  - if a test checks several unrelated things -> split it by concept, not necessarily by assert (cleancode p. 131).
- niche:
  - Preconditions quietly shrink coverage to trivial cases (quickcheck).
  - Errors were found in the specification, not the program (quickcheck).
  - Martin himself prefers multiple asserts over duplicated setup (cleancode p. 130).
- evidence:
  - "it is always important to investigate the proportion of trivial cases among those actually tested" [quickcheck section "Monitoring test data"]
  - "On the other hand, we did find errors in the specification." [quickcheck section "Errors Found"]
  - "In the end, I prefer the multiple asserts in Listing 9-2." [cleancode p. 130]
  - "the number of asserts in a test ought to be minimized" [cleancode p. 131]

### style.dependencies-in
- dial: reach for dependencies (create inside, globals, singletons) ↔ pass them in
- ask: Where do this code's collaborators (database, HTTP client, clock, mailer, model client) come from: does it create them itself, fetch them from a global or singleton, or receive them from whoever builds it; and where is the one place the system is wired together?
- schools:
  - Clean Code (p. 154): "Software systems should separate the startup process", when objects are built and wired, from the runtime logic that uses them.
  - Clean Code (p. 155): lazy initialisation inside a method (if the service is null, create a concrete one) hard-codes a dependency on that class and everything its constructor needs, makes tests assign a test double first, mixes construction into runtime logic, and assumes one object is right in every context.
  - Clean Code (p. 157): Dependency Injection is Inversion of Control applied to dependencies; in "true" DI the class "takes no direct steps to resolve its dependencies; it is completely passive" and receives them through constructor arguments or setters, wired by main or a container.
  - Growing Object-Oriented Software (p. 54): context independence: "whatever an object needs to know about the larger environment it's running in must be passed in"; the same chapter's practices include avoiding global variables and singletons (p. 50).
  - Growing Object-Oriented Software (p. 52): an object's peers are dependencies (it cannot work without them, so it should not be possible to create it without them), notifications (listeners it informs without knowing who they are) and adjustments.
  - Working Effectively with Legacy Code (p. 120): in Java the singleton "is one of the mechanisms people use to make global variables", and global variables make code opaque: you cannot tell what a piece of code affects by looking at what is passed in.
- tune:
  - more testable -> pass each dependency through the constructor; a test then supplies a fake without any framework (cleancode p. 157; goos p. 54).
  - simpler -> wire everything by hand in main; a container is optional, and the book names main first (cleancode p. 157).
  - changing legacy code that uses a singleton -> as a first step, add a static setter or a reset method for tests, then move toward passing the dependency in (welc pp. 120–122).
  - with AI-generated code -> [inferred] generated code often creates clients and database connections inside functions or at module import; move their creation to the entry point and pass them in, which also makes the effects visible (see style.effects-at-the-edges).
- choose when:
  - if an object cannot work without a collaborator -> require it in the constructor, so the object cannot exist without it (goos p. 52).
  - if the object only informs others of what happened -> use notifications (listeners), not dependencies (goos p. 52).
  - if code reads a global or singleton -> treat it as a hidden parameter, and make it visible by passing it in (welc p. 120).
  - if a function is pure computation with no collaborators -> nothing to inject; do not add indirection for its own sake (see style.layers). [inferred]
- niche:
  - Clean Code: "One occurrence of LAZY-INITIALIZATION isn't a serious problem", but such idioms scatter the setup strategy across the application (cleancode p. 155).
  - Feathers's quick fix for singletons in tests is a resetForTesting() method called in setUp and tearDown (welc p. 122).
- evidence:
  - "The class takes no direct steps to resolve its dependencies; it is completely passive." [cleancode p. 157]
  - "whatever an object needs to know about the larger environment it’s running in must be passed in" [goos p. 54]
  - "the singleton pattern is one of the mechanisms people use to make global variables" [welc p. 120]

### style.code-review
- dial: approve only when perfect ↔ approve when it improves code health
- ask: When reviewing a change (a colleague's or a model's), what is the bar for approval, how large may the change be, how quickly does the review come back, and which lines are read?
- schools:
  - Google ("The Standard of Code Review"): favour approving a change once it "definitely improves the overall code health of the system", even if it is not perfect; "there is no such thing as 'perfect' code—there is only better code". A reviewer can still refuse a feature they do not want, and nothing justifies changes that definitely worsen code health except an emergency.
  - Google ("The Standard of Code Review"): optional polish is marked "Nit:" so the author knows it can be ignored.
  - Google ("Small CLs"): small changes are reviewed more quickly and more thoroughly, are less likely to introduce bugs, and waste less work if the direction is wrong; about 100 lines is usually reasonable and 1,000 usually too large, and a 200-line change spread across 50 files is usually too large too.
  - Google ("Speed of Code Reviews"): one business day is the maximum time to respond to a review request; slow reviews slow the whole team, push people to submit worse code, and make them protest the process.
  - Google ("What to look for in a code review"): design first, then functionality, complexity (including over-engineering), tests, naming, comments, style and documentation; look at every line of human-written code, though data files and generated code can sometimes be scanned.
- tune:
  - stricter -> read every line, ask for tests and simpler designs, but still approve once the change is a net improvement (review, "The Standard of Code Review").
  - faster -> answer within a business day and split large changes; small changes make both possible (review, "Small CLs"; "Speed of Code Reviews").
  - with AI-generated code -> [inferred] Google's licence to scan "generated code" was about machine-produced artefacts such as data files; code written by a model in place of a person should be read line by line like human code, and its changes kept small enough to read.
- choose when:
  - if a change is a clear improvement with minor issues -> approve with "Nit:" comments rather than block (review, "The Standard of Code Review").
  - if a change is over a few hundred lines or touches many files -> ask for it to be split before reviewing in depth (review, "Small CLs").
  - if reviews take days -> treat review latency as a team throughput problem, not individual diligence (review, "Speed of Code Reviews").
  - if the design is wrong -> say so first; line comments on a wrong design are wasted (review, "What to look for in a code review").
- niche:
  - Google's guide says a reviewer who responds quickly gets fewer complaints about strictness than one who asks for the same changes slowly (review, "Speed of Code Reviews").
  - Over-engineering, code more generic than needed now, is named explicitly under complexity (review, "What to look for in a code review").
- evidence:
  - "there is no such thing as “perfect” code—there is only better code" [review section "The Standard of Code Review"]
  - "100 lines is usually a reasonable size for a CL, and 1000 lines is usually too large" [review section "Small CLs"]
  - "One business day is the maximum time it should take to respond to a code review request" [review section "Speed of Code Reviews"]

### style.debugging
- dial: patch where it fails ↔ reproduce, find the cause, then fix
- ask: Before changing code to fix a bug, can the bug be reproduced with a single command, has its cause been found (not only the place the error shows), and does the fix come with a test that would have caught it?
- schools:
  - The Pragmatic Programmer (pp. 91–93): tip 24, "Fix the Problem, Not the Blame"; tip 25, "Don't Panic": step back and think about what could cause the symptoms; resist fixing only the symptoms, because the fault may be several steps away from what you see; start from code that compiles without warnings; get accurate data, if need be by watching the user who reported the bug; make the bug reproducible with a single command.
  - The Pragmatic Programmer (pp. 93–97): look at the data; use tracing where time matters (concurrent, real-time and event-based code), since a debugger shows only the present state; rubber ducking; tip 26, "'select' Isn't Broken": the bug is far more likely in your code than in the OS, compiler or a library, and if you changed only one thing and the system stopped working, that thing is probably responsible; binary search when there is no obvious place to start; tip 27, "Don't Assume It—Prove It", in this context and with this data.
  - The Pragmatic Programmer (pp. 97–98): after a surprising bug, ask why it was not caught earlier and change the tests so it would be; look for the same bug elsewhere; if someone's wrong assumption caused it, discuss it with the whole team.
  - Pressman and Maxim (pp. 488–491): debugging is not testing; it starts when a test fails and matches a symptom to its cause. Symptom and cause may be far apart (worse in tightly coupled code), the symptom may vanish when another error is fixed, and it may be intermittent or depend on timing. Three strategies: brute force (memory dumps, traces, output statements; the most common and least efficient), backtracking (read back from the symptom; workable in small programs) and cause elimination (a hypothesis tested against the data, or a list of possible causes ruled out one by one; binary partitioning).
  - Pressman and Maxim (pp. 490–493): pressure leads developers to fix one error and introduce two more; set a time limit, say two hours, then get help. Before correcting, ask Van Vleck's three questions: is the cause repeated elsewhere, what next bug might this fix introduce, and what would have prevented it?
- tune:
  - more systematic -> write the reproduction first (a failing test is a single command), then test one hypothesis at a time (pragprog p. 93; pressman p. 491).
  - faster to the cause -> binary search: check for the symptom at two distant points and then in the middle (pragprog p. 97); [inferred] `git bisect` does the same over commits when the bug is a regression.
  - less brute force -> replace a flood of print statements with a hypothesis; keep tracing for timing and event-driven bugs (pressman p. 491; pragprog p. 94).
  - with AI-generated fixes -> [inferred] ask for the reproduction and the named cause before the patch; a fix that only guards the crash site (a null check, a broad try/except, a retry) is the symptom fix both books warn against.
- choose when:
  - if the bug appeared after one change -> look at that change first, however unlikely it seems (pragprog p. 96).
  - if you are sure a routine works -> prove it with this data and these boundary conditions; surprise means one of your assumptions is wrong (pragprog p. 97).
  - if the program is small -> backtracking from the symptom is fine; in a large one the backward paths multiply, so eliminate causes instead (pressman p. 491).
  - if you have been stuck for hours -> explain it to someone, or get help once the time limit is up (pragprog p. 95; pressman pp. 490, 492).
  - if the fix touches tightly coupled code -> ask what next bug it may introduce before making it (pressman pp. 492–493).
- niche:
  - The brush-stroke story: a crash that happened only when a stroke went from the upper right to the lower left, missed because the programmer had tested only the other direction (pragprog p. 92).
  - "Corrupt variables? Check their neighbourhood": the memory around a corrupted value can show what overwrote it (pragprog p. 95).
  - Pressman's dialogue: an engineer stuck on a bug for about five hours, a colleague spotting it in about thirty seconds once it is explained (pressman p. 490).
- evidence:
  - "Resist the urge to fix just the symptoms you see" [pragprog p. 91]
  - "Backtracking is a fairly common debugging approach that can be used successfully in small programs." [pressman p. 491]
  - "Is the cause of the bug reproduced in another part of the program?" [pressman p. 492]

### style.pairing
- dial: work alone, then review ↔ write it together (with a person or a model)
- ask: For this piece of work, who is the second pair of eyes and when do they look (a partner as it is written, a reviewer afterwards, or a model suggesting the code), and how will you know whether that choice made the work faster or slower?
- schools:
  - Martin, The Clean Coder (p. 164): professionals pair, not for a set share of the time, but because for some problems it is the most efficient way to solve them, because it is the best way to share knowledge so no one becomes a silo, and because it is the best way to review code; no system should consist of code no other programmer has reviewed.
  - Martin (pp. 62, 64–65): pairing keeps you out of "the Zone", where you write code faster but lose the big picture and later reverse decisions; a partner holds the context through an interruption; sitting down with a partner usually breaks writer's block, though sometimes exhaustion follows.
  - Cockburn and Williams (XP2000): in a 1999 University of Utah course experiment, after the first "jelling" assignment the pairs spent about 15% more programmer time than individuals, and their code had about 15% fewer defects and was shorter; pairs enjoyed the work more and were more confident, at statistically significant levels. The subjects were students.
  - Peng, Kalliamvakou, Cihon and Demirer (2023): 95 freelance developers recruited on Upwork were asked to write an HTTP server in JavaScript; the group given GitHub Copilot finished 55.8% faster (95% confidence interval 21–89%), and less experienced developers, older developers and those who code more hours a day gained most.
  - METR (July 2025): 16 experienced developers working on 246 real issues in large open-source repositories they knew well took 19% longer when allowed AI tools (mainly Cursor Pro with Claude 3.5/3.7 Sonnet); they had expected a 24% speed-up and afterwards still believed they had been sped up by 20%.
- tune:
  - more reviewed -> pair on code that matters, or have every change reviewed by someone else (coder p. 164; style.code-review).
  - fewer reversals -> step out of long solo flow: walk away for a few minutes, or find a partner (coder p. 62).
  - faster on a fresh, contained task -> an AI assistant gave its largest measured gain on a new, self-contained task, and to less experienced developers (peng).
  - honest about speed -> time real tasks instead of asking how it felt; METR's developers believed they were 20% faster while measuring 19% slower (metr).
  - with a model as the partner -> [inferred] treat the model as the driver and yourself as the navigator who reads every line; the reviewing half of pairing does not happen on its own.
- choose when:
  - if the code is hard or risky, or only one person knows the area -> pair (coder p. 164; cockburn).
  - if the task is new, contained and in a common stack -> an AI assistant is likely to speed it up (peng).
  - if you are an expert in a large codebase you know well -> do not assume the assistant makes you faster; time it (metr). METR's February 2026 update thinks early-2026 tools likely speed developers up more than in early 2025, but its new estimate is biased because more developers refused to work without AI (metrupdate).
  - if you work alone -> [inferred] the model can suggest code but not replace a second human reviewer for the riskiest changes; see style.code-review.
- niche:
  - Martin's advice is to "avoid the Zone"; when he feels himself slipping into it, he walks away or finds a pair partner (coder p. 62).
  - In Peng et al., both groups estimated the gain at 35%, less than the 55.8% measured (peng).
  - Martin: most programmers pair in emergencies, so if it is the most efficient way then, why not at other times (coder p. 164).
- evidence:
  - "The most efficient and effective way to review code is to collaborate in writing it." [coder p. 164]
  - "together the pairs only spent about 15% more time on the program than the individuals" [cockburn]
  - "the treated group completed the task 55.8% faster" [peng]
  - "When developers are allowed to use AI tools, they take 19% longer to complete issues" [metr]
  - "we believe it is likely that developers are more sped up from AI tools now" [metrupdate]
