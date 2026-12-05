# Cards — Clean Architecture: A Craftsman's Guide to Software Structure and Design (Robert C. Martin)

Read: Part V, ch. 15–28 ("What Is Architecture?" through "The Test Boundary"), and Part VI, ch. 30–32 and ch. 34 ("The Missing Chapter", by Simon Brown). The calibre PDF shows no printed page numbers, so all pages are `pdf p.`. Cards are ranked by how much the answer would change the design of a typical new system.

### cleanarch.team-count
- phase: scale-and-stakes
- ask: How many separate teams will be building and changing this system at the same time?
- drives: How much component structure and how many stable interfaces to put in place from the start, and how the system is divided up between teams.
- branches:
  - if one small team (the book's figure is about five developers) -> a single program without well-defined components or interfaces is workable, and imposing that structure early tends to feel like an obstacle to them.
  - if several teams (the book's example is five teams of seven) -> the system must be divided into well-isolated components with reliably stable interfaces, or the teams cannot make progress without getting in each other's way.
  - if the split is driven only by the development schedule of many teams -> it drifts into one component per team, which is unlikely to be the best shape for deployment, operation, or maintenance.
  - if layers and use cases are kept decoupled from each other -> the code can serve feature teams, component teams or layer teams equally, so the team model can change later.
- skip when: The team is fixed at one small group for the life of the system and nobody expects it to grow. The answer is then already known. [inferred]
- story: The book gives this as the likely reason so many systems lack good architecture: they were started by a small team that didn't want the overhead of structure, and never got any.
- source: Robert C. Martin, Clean Architecture, ch. 15 "What Is Architecture?", pdf p. 143 (see also ch. 16 "Independence", pdf pp. 153, 156)
- evidence: "a small team of five developers can quite effectively work together to develop a monolithic system"

### cleanarch.separate-running-pieces
- phase: scale-and-stakes
- ask: Does any part of this system need, right now, to run, scale or be released separately from the rest, or can it all start as one program? (book: "decoupling mode")
- drives: Whether the parts are separated only in the source code (one process), as separately deployable libraries, or as network services, and when to move a part from one of these to another.
- branches:
  - if nothing needs separating yet -> keep components separated in the source but running in one process and shipped as one deployable. The book says this may be enough for the whole life of the project.
  - if particular use cases need much higher throughput, or deployment or team friction appears -> promote only those components, first to separately deployable units and then to services, gradually.
  - if the plan is services by default from day one -> expect a large cost in developer time and machine resources, and a split that is coarse anyway. Early micro-services can leave so many services that wiring them together and getting their start-up order right becomes a major source of errors.
  - if load later drops -> a well-structured system can slide back toward a single program without rewriting most of its code.
- skip when: The system will run comfortably on one server. The book says separating components in the source code alone may then be good enough for the project's whole lifetime (pdf p. 159).
- story: Company P built the web version of its product as three tiers meant for a server farm. Every domain object existed three times, and adding one field meant changing three executables, four messages and eight message handlers. P never sold a system that needed more than one server.
- source: Robert C. Martin, Clean Architecture, ch. 16 "Independence", pdf p. 159 (see also ch. 15, pdf pp. 143–144; story in ch. 17 "Boundaries: Drawing Lines", pdf pp. 162–163)
- evidence: "Dealing with service boundaries where none are needed is a waste of effort, memory, and cycles."

### cleanarch.boundary-investment
- phase: boundaries
- ask: Which possible future splits in this system (a second user interface, a second kind of storage, a part that runs elsewhere) are likely enough that preparing for them now is cheaper than adding them later? (book: "partial boundaries")
- drives: For each candidate dividing line, whether to build it fully, build a cheaper placeholder, or leave it out and watch for the need.
- branches:
  - if the split is likely and would be expensive to add afterwards -> build the full boundary, with interfaces in both directions, separate input and output data structures, and independently compiled and deployed parts.
  - if the honest answer is "we might need it" -> build a partial boundary. Options, from most to least protection: do all the interface work but compile and ship as one unit (this avoids version tracking and release management); a one-way interface (the Strategy pattern); or just a single front class (the Facade pattern). Each cheaper option is easier to erode.
  - if the split is speculative -> leave it out, but watch for the first friction its absence causes. Add it at the point where building it becomes cheaper than living without it, and revisit that judgement often.
  - if a placeholder boundary is never used -> expect dependencies to start crossing it in the wrong direction.
- skip when: The program is trivially small. The book says it would not apply this approach to a game that fits in about 200 lines (pdf p. 218), and it accepts the YAGNI point that over-engineering is often much worse than under-engineering (pdf p. 217).
- story: FitNesse kept its web server separable from the wiki but shipped both in one jar. Once it was clear a separate web component would never be needed, dependencies started crossing the line the wrong way, and re-separating them became a chore.
- source: Robert C. Martin, Clean Architecture, ch. 25 "Layers and Boundaries", pdf p. 217 (see also ch. 24 "Partial Boundaries", pdf pp. 206–209; story on pdf p. 207)
- evidence: "You must weigh the costs and determine where the architectural boundaries lie, and which should be fully implemented"

### cleanarch.rules-without-software
- phase: domain
- ask: Which of the business's rules would still exist if the work were done by hand, and which exist only because this software automates the process? (book: Entities vs. use cases)
- drives: What goes into the innermost, most protected core (those rules plus the data they need) and what goes into the application layer that coordinates them.
- branches:
  - if a rule would exist on paper too (the book's example: a bank charging a set interest rate on a loan, using its balance, rate and payment schedule) -> group it with its data in a core module that knows nothing of screens, databases or frameworks and could serve any application.
  - if a rule only makes sense inside the automated flow (the book's example: no payment estimate until contact details are verified and the credit score is confirmed at 500 or above) -> it is a use case. It coordinates the core rules, depends on them, and changes when the way the application operates changes.
  - if a rule is about how data enters or leaves the system (formats, screens, web requests) -> it belongs in neither of the above. It goes in the outer adapters.
  - if several applications in the organisation share the same core rules -> the core serves all of them. For a single application it is just that application's business objects.
- skip when: The system has almost no rules of its own and mostly moves or displays data, so there is little to protect in a core. [inferred]
- source: Robert C. Martin, Clean Architecture, ch. 20 "Business Rules", pdf p. 186 (see also pdf pp. 187–189; ch. 22 "The Clean Architecture", pdf p. 197)
- evidence: "critical to the business itself, and would exist even if there were no system to automate them"

### cleanarch.storage-behind-interface
- phase: data
- ask: Does the core logic need to know which database or storage technology holds the data, or only that it can save and load what it needs?
- drives: Whether data access sits behind an interface owned by the business code (so the store can be chosen late, swapped or faked) or the core is built around one particular database.
- branches:
  - if the core only needs to save and load -> define the data-access interface on the business side and implement it in a separate storage component. The database choice can then wait, and candidates can be tried against working code.
  - if a particular database is demanded for non-engineering reasons (buyers expect it on the checklist) -> attach it at the side through a narrow, safe access channel and keep the core's own data in the form that suits it.
  - if speed of data access is the worry -> handle it in the low-level data-access code below the business rules. The book does not treat it as a reason to let tables or SQL into the core.
  - if the data has few relationships based on its content -> simple files may be enough, and a relational database is not required.
- skip when: The system is a thin front end over a database that another system owns, with no rules of its own, so there is no core to keep the database out of [inferred]. Note that the book separates the data model, which it calls architecturally significant, from the storage technology, which it calls a detail. This card concerns only the storage technology.
- story: At a telecoms-monitoring startup, Martin kept data in random-access files and fought a demand for a relational database. He lost, and later concluded he had been right on engineering grounds but wrong in practice, because customers expected one as a checklist item. He says he should have bolted it on the side through a narrow channel.
- source: Robert C. Martin, Clean Architecture, ch. 30 "The Database Is a Detail", pdf p. 260 (see also pdf pp. 255, 258–259; ch. 17 "Boundaries: Drawing Lines", pdf pp. 166–169)
- evidence: "The data is significant. The database is a detail."

### cleanarch.delivery-channel
- phase: boundaries
- ask: If the way people reach this system changed (web to phone app, a chat channel, or an API for other programs), how much of the system would have to be rewritten?
- drives: Where the line between the user interface and the business logic is drawn, and whether each use case takes a complete set of input data and returns output data without knowing how either is delivered.
- branches:
  - if the answer is "most of it" -> the interface and the rules are fused. Separate them so that each use case accepts a plain input structure and returns a plain output structure, neither of which knows about HTML or HTTP.
  - if the interface is rich and chatty (client-side validation, drag and drop) -> don't try to abstract the device itself, which the book doubts is possible. Draw the line at the use case instead: once the input is complete, run the use case and hand the results back to the interface.
  - if people outside engineering may change the look and feel on short notice -> keeping the rules separate from the interface protects them from those changes.
  - if customers or developers treat the interface as the system and expect it working first -> the model behind the interface can run without it, so the interface need not set the structure.
- skip when: The system has one fixed, simple way in that cannot plausibly change, such as an internal batch job. [inferred]
- story: Company Q's popular desktop finance app was reworked to look and behave like a web browser after the web arrived. Users disliked it and the change was rolled back over a few releases. Martin says he does not know whether Q had separated its rules from its interface, and argues it should have.
- source: Robert C. Martin, Clean Architecture, ch. 31 "The Web Is a Detail", pdf p. 264 (see also pdf pp. 262–263; ch. 17, pdf p. 169; ch. 21 "Screaming Architecture", pdf p. 193)
- evidence: "we can consider each use case to be operating the IO device of the UI in a device-independent manner."

### cleanarch.cross-cutting-features
- phase: boundaries
- ask: If the system is divided by step of the main workflow (find, select, dispatch), what happens when a new product line needs every step to behave differently?
- drives: Whether to split the system (into services or components) along workflow steps, and whether each part gets an internal plug-in structure so that a new feature arrives as added code rather than as edits everywhere.
- branches:
  - if the parts pass a shared data record between them -> they are coupled through it. A new field forces a change in every part that uses it, and all of them must agree on what it means.
  - if new features cut across every step -> every part changes and the releases have to be coordinated, so the expected independence of separately deployed services does not exist.
  - if each part has extension points inside it (a new feature is a new component added alongside the old ones) -> only the entry point changes, and the feature can be developed and deployed on its own.
  - if services only separate one behaviour from another -> treat them as expensive function calls, not as the architecture. Large systems can also be built as single programs or from components.
- skip when: The product is expected to have one kind of offering with no plausible variants. [inferred]
- story: A taxi aggregator was built as small services (UI, finder, selector, dispatcher), each owned by a small team. A year in, marketing added kitten delivery, which had to exclude drivers allergic to cats and, for allergic customers, cars that had carried kittens in the last three days. Every service had to change, in coordination.
- source: Robert C. Martin, Clean Architecture, ch. 27 "Services: Great and Small", pdf p. 228 (see also pdf pp. 225–231)
- evidence: "How many of those services will have to change to implement this feature? All of them."

### cleanarch.framework-marriage
- phase: boundaries
- ask: Would adopting this framework require your core business code to inherit from it or carry its annotations, tying the system to it for life?
- drives: Whether a framework stays in the outer plug-in components and the start-up code, or is allowed into the core.
- branches:
  - if the framework wants your business objects to inherit from its base classes -> decline. Write intermediary classes that inherit from it, and keep them in plug-in components outside the core.
  - if it is a dependency-injection framework -> use it only in the start-up component that wires everything together (the book's "Main"). The core objects should not know it exists.
  - if it is effectively unavoidable (the book's examples are C++'s STL and Java's standard library) -> accept the commitment, but make it as an explicit decision.
  - if the product may outgrow the framework, the framework may change direction, or a better one may appear -> keep it behind a boundary for as long as possible.
- skip when: The "framework" is the language's standard library or something equally unavoidable. The book says some frameworks you simply must marry (pdf p. 268).
- source: Robert C. Martin, Clean Architecture, ch. 32 "Frameworks Are Details", pdf p. 266 (see also pdf pp. 267–268; ch. 26 "The Main Component", pdf pp. 219–220)
- evidence: "You must make a huge commitment to the framework, but the framework author makes no commitment to you whatsoever."

### cleanarch.external-calls
- phase: integration-failure
- ask: How much will the core code know about the other programs and outside services it talks to, such as their addresses, names and message formats?
- drives: Whether each outside system sits behind an adapter that converts to simple internal data structures (with the core owning the interface), and how many round trips each kind of crossing is allowed.
- branches:
  - if core code contains another service's URI, process name or lookup key -> that service is not a plug-in, and changes on its side reach the core. Keep that physical knowledge out of higher-level code.
  - if data crosses through adapters (outbound modules that format and send; inbound listeners that receive and convert to simple structures) -> the outside format stays outside.
  - if the crossing is a call within one process -> frequent back-and-forth calls are cheap and fine. Between local processes they cost more and should be limited. Across a network service each round trip can take tens of milliseconds to seconds, so avoid chatty exchanges and design for that latency.
- skip when: The system calls no other programs or services. [inferred]
- source: Robert C. Martin, Clean Architecture, ch. 18 "Boundary Anatomy", pdf p. 179 (see also pdf pp. 177–178; ch. 23 "Presenters and Humble Objects", pdf p. 205)
- evidence: "The source code of higher-level services must not contain any specific physical knowledge (e.g., a URI) of any"

### cleanarch.first-slice-in-memory
- phase: first-slice
- ask: Can the first working version run the core business behaviour entirely in memory, with real storage and the real interface stubbed or left for later?
- drives: What the first slice contains (business rules running against fake or in-memory storage) and what is deliberately left until later (the real database, the web framework).
- branches:
  - if yes -> build features against a storage interface, first with stubbed methods and then with an in-memory version. Choose real storage only when the stubs stop being enough, by which time you know more.
  - if stakeholders expect to see the screens working first because they think the screens are the system -> the book's position is that input and output don't matter to the rules, and the model can run without any display.
  - if the core cannot run at all without a database or web server -> it is coupled to those details, and its tests will be slow and need infrastructure to run.
- skip when: The product's value is the input/output itself (a device driver, a pure display tool) and there are no rules that can be separated from it. [inferred]
- story: FitNesse ran for 18 months with no database, so it had no schema, query, server, password or connection problems, and its tests ran fast. When persistence was needed, flat files proved good enough and the MySQL plan was dropped. A customer who later wanted MySQL wrote the storage plug-in in a day.
- source: Robert C. Martin, Clean Architecture, ch. 17 "Boundaries: Drawing Lines", pdf p. 165 (see also pdf pp. 166, 169)
- evidence: "we got the whole first version of the FitNesse program working this way."

### cleanarch.test-entry-point
- phase: what-working-means
- ask: How will the business rules be checked automatically: by driving the user interface, or through a separate entry point that bypasses screens, the database and login?
- drives: Whether to build a dedicated testing interface alongside the use cases, and how closely tests are tied to the structure of the code.
- branches:
  - if tests run through the interface (log in, navigate, then check a rule) -> any change to the login page or navigation breaks large numbers of tests, and the team starts resisting interface changes.
  - if there is a testing interface (covering everything the user interface can reach, plus the ability to skip security, avoid slow resources such as the database, and force the system into chosen states) -> tests survive changes to the interface and to the code's internal structure.
  - if those test-only powers would be dangerous in production -> put the testing interface and its risky parts in a separate component that is not deployed to production.
  - if there is one test class per production class -> the tests are tied to the code's structure and make it rigid. Hide that structure behind the testing interface.
- skip when: A very small or short-lived system where few automated tests will ever be written. [inferred]
- story: The book imagines marketing asking for a simple change to page navigation that would break 1000 tests driven through the interface. Fragile tests make the system rigid because developers stop wanting to change it.
- source: Robert C. Martin, Clean Architecture, ch. 28 "The Test Boundary", pdf p. 235 (see also pdf pp. 234, 236; ch. 21 "Screaming Architecture", pdf pp. 193–194)
- evidence: "Test suites that operate the system through the GUI must be fragile."

### cleanarch.data-shapes-across-boundaries
- phase: data
- ask: When data passes between the user interface, the business logic and the database, does each layer get its own simple shape, or does one object travel through all of them so that a change in one layer ripples into the others?
- drives: Whether to define separate input, output and screen data structures and convert between them at each boundary.
- branches:
  - if database rows or ORM objects are passed into the business logic or the interface -> the use cases, the business rules and even the interface become tied to the table structure.
  - if a stored record looks exactly like what a screen shows -> still create a separate structure for the screen. The book says the resemblance is almost certainly accidental, and the extra structure is little work.
  - if the input and output structures hold references to core business objects -> the two will change for different reasons, and the result is data carried around unused plus many conditionals.
  - if simple, dependency-free structures cross each boundary in the form the inner side wants -> each side can change without the other.
- skip when: A throwaway prototype where the screen, the logic and the table are expected to stay identical for its short life. [inferred]
- source: Robert C. Martin, Clean Architecture, ch. 30 "The Database Is a Detail", pdf p. 256 (see also ch. 16 "Independence", pdf p. 158; ch. 20 "Business Rules", pdf p. 189; ch. 22 "The Clean Architecture", pdf pp. 199–200)
- evidence: "It couples the use cases, business rules, and in some cases even the UI to the relational structure"

### cleanarch.slice-by-use-case
- phase: domain
- ask: Should features that look alike today (similar screens, similar calculations, similar queries) share one implementation, or will they change for different reasons later?
- drives: Whether each user-facing action (add an order, delete an order) gets its own slice of interface, rules and storage code, and therefore whether new features can be added without touching old ones.
- branches:
  - if every change to one must also be made to the other (true duplication) -> share the code.
  - if they will change at different rates or for different reasons (accidental duplication) -> keep them separate. Merging them now makes it hard to pull them apart later.
  - if unsure -> the book's expectation is that two use cases with similar screens will most likely drift apart over time, so make sure the duplication is real before merging.
  - if use cases are kept as separate vertical slices -> adding a new one is unlikely to affect existing ones, and the slices can be handed to different teams.
- skip when: A system with only a few actions, maintained by one person, where reorganising later is cheap. [inferred]
- source: Robert C. Martin, Clean Architecture, ch. 16 "Independence", pdf p. 157 (see also pdf pp. 155–156)
- evidence: "Resist the temptation to commit the sin of knee-jerk elimination of duplication. Make sure the duplication is real."

### cleanarch.structure-enforcement
- phase: boundaries
- ask: What will stop a developer under deadline from wiring a screen handler straight to the database and skipping the business layer?
- drives: How the code is grouped (by technical layer, by feature, inside/outside, or by component), and what enforces the intended dependencies: team discipline, build-time checks, the compiler's visibility rules, or module systems.
- branches:
  - if enforcement is "discipline and code review" -> it erodes as deadlines approach. If the skipped layer is where access to individual records is authorised, the shortcut also skips that check.
  - if static-analysis rules run at build time -> crude, with slower feedback, but they can fail the build.
  - if every class is public -> grouping by layer, by feature, inside/outside or by component all end up with the same dependencies in practice. Exposing one interface per component and hiding the implementations lets the compiler refuse the shortcut.
  - if the code is split into just two trees, domain and infrastructure -> infrastructure code can still call other infrastructure code around the domain (Brown calls this the "Périphérique anti-pattern").
- skip when: Skipping the business layer is intended, as in CQRS where reads bypass it (pdf p. 283). Brown also advises being pragmatic about team size, skill, complexity, time and budget (pdf p. 292).
- story: A new hire given an orders feature found an existing web controller and an orders repository, and injected the repository straight into the controller. It worked, but it bypassed the business layer. Brown says teams often discover this only when they first visualise their code base.
- source: Simon Brown, in Robert C. Martin, Clean Architecture, ch. 34 "The Missing Chapter", pdf p. 284 (see also pdf pp. 282–283, 286–291)
- evidence: "I’d personally like to use the compiler to enforce my architecture if at all possible."
