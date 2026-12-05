# Cards — Growing Object-Oriented Software, Guided by Tests (goos) and The Pragmatic Programmer (pragprog)

Read: goos ch. 1, 4, 9, 10 closely, ch. 2 skimmed, ch. 11 skimmed for how the first slice was chosen, ch. 3 not used (tool tutorial); pragprog ch. 2 topics 8 "Orthogonality", 9 "Reversibility", 10 "Tracer Bullets", 11 "Prototypes and Post-it Notes", 13 "Estimating", and all of ch. 7 "Before the Project" (topics 36–40).

Edition: the pragprog PDF is the **first edition** (Addison-Wesley, copyright 2000, ISBN 0-201-61622-X, subtitle "From Journeyman to Master", 25th printing, February 2010). Its contents list has no topic on the essence of good design or "easier to change", so Orthogonality and Reversibility stand in for it. goos is the 2010 Addison-Wesley first printing (October 2009).

Page numbers are printed page numbers. In both PDFs, printed page = PDF page − 25. Cards are ranked within each source by how much the answer would change the design of a typical new system.

---

## goos — Freeman & Pryce, Growing Object-Oriented Software, Guided by Tests

### goos.thinnest-end-to-end-slice
- phase: first-slice
- ask: What is the smallest piece of real behaviour we could build, deploy to a realistic environment, and check automatically, passing through every major part of the system? (walking skeleton)
- drives: The first piece of work, and with it the rough choice of major components, how they talk to each other, and the automated build-deploy-test pipeline that every later feature uses.
- branches:
  - if such a slice can be named -> build it before any real feature and keep its behaviour too simple to be interesting, so the effort goes into structure and automation. For a database-backed web app the book suggests a plain page showing fields from the database; its own example only joins an auction and shows "lost" when the auction closes, with no bid and empty messages (p. 32, p. 84, p. 102)
  - if the structure behind the slice cannot be sketched on a whiteboard in a few minutes -> too much is being decided too early; make only the decisions needed to start, since detail chosen now is likely to be wrong (p. 33, p. 35)
  - if deploying the system needs slow steps from other parts of the organisation -> the skeleton's deploy step is where they surface, while there is still time. The book's example is a database that takes six weeks and four signatures to set up (p. 32)
  - if sponsors expect a calm start -> warn them that this approach puts the unsettled period at the beginning, and that the skeleton takes surprisingly long for something that does almost nothing (p. 36)
- skip when: The system already exists and is being extended, adapted or replaced. The authors say you cannot start with a skeleton then; instead, automate the build and deployment first, then add outside-in tests around the parts you need to change (p. 37).
- story: The authors have seen projects cancelled after months of development because the team could not deploy the system reliably (p. 31).
- source: Freeman & Pryce, Growing Object-Oriented Software, ch. 4 "Kick-Starting the Test-Driven Cycle", p. 32
- evidence: "the thinnest possible slice of real functionality that we can automatically build, deploy, and test end-to-end"

### goos.check-from-outside
- phase: what-working-means
- ask: How will we tell that a feature works using only the system's outside surfaces, such as its screens, the messages other systems send it, its public services and its reports, without reaching into its internals?
- drives: The form of the acceptance check for every feature, and therefore that the system exposes outside access points a test can drive and observe. The authors include the build and deployment in "end-to-end": each run starts from a fresh build deployed to a production-like environment (p. 9).
- branches:
  - if checks can drive the system's real entry points -> start every feature with one. While it fails, the feature is missing; when it passes, the feature is done; and it tells you whether code you are about to write is needed at all (p. 7)
  - if checks call the system's internal objects directly -> they can all pass while the program does nothing. Use that kind only for speed, and only once a stable set of outside-in checks already covers the system (p. 8)
  - if the system is event-driven or asynchronous -> outside checks have to wait for a visible effect within a time limit, so they run slower, break more easily, and a failure may need interpreting (p. 87)
- skip when: [inferred] The deliverable is a library with no running entry point of its own, so its public interface already is the outside.
- story: Nat joined a project whose customer representatives had signed off every feature on passing acceptance tests. The tests called internal objects directly, and the application's entry point contained nothing but a to-do comment (p. 8–9).
- source: Freeman & Pryce, Growing Object-Oriented Software, ch. 1 "What Is the Point of Test-Driven Development?", p. 8
- evidence: "an acceptance test should exercise the system end-to-end without directly calling its internal code"

### goos.real-outside-service
- phase: integration-failure
- ask: Can we run our system against the real outside services it depends on whenever we want, or only occasionally, at a cost, or not at all before launch?
- drives: Whether to build a controllable fake of each outside service for everyday testing, and when to schedule trials against the real one.
- branches:
  - if access to the real service is restricted (the auction house's test sessions had to be booked ahead and paid for each time) -> build the simplest fake that behaves the way you believe the real one does, enough for the test scenarios and no more (p. 84)
  - if the fake is built from the provider's documentation -> record that the documentation may be wrong as a known risk in the plan, and test against the real service as soon as one meaningful transaction works (p. 88)
  - if the checks never reach the real service -> treat the fake as a stop-gap. Unknown risks remain until the tests truly run end to end, and the earlier the real trial, the easier its surprises are to absorb (p. 32–33)
- skip when: [inferred] Every outside dependency can be run locally, or in a free test environment that behaves like production.
- source: Freeman & Pryce, Growing Object-Oriented Software, ch. 10 "The Walking Skeleton", p. 88
- evidence: "The sooner we find a discrepancy, the less code we will have based on that misunderstanding"

### goos.self-scheduled-work
- phase: boundaries
- ask: Does the system do anything on its own clock, such as timers, scheduled jobs or actions due days or weeks later, and can a test trigger those from outside the system?
- drives: Whether time-driven behaviour runs off timers inside the components, or off messages from a separate scheduler that can be swapped out in a test environment.
- branches:
  - if periodic work runs off internal timers -> outside-in tests become impractical: they cannot wait real days, and they cannot move the schedule from outside (p. 33)
  - if periodic work is triggered by messages from a replaceable scheduler -> tests can drive the timing directly (p. 33)
  - if this is found only after the system is in service -> fixing it is a significant architectural change, made without whole-system test cover, which is risky (p. 33)
- skip when: [inferred] Nothing in the system happens except in direct response to a user action or an incoming message.
- story: A project had run for about two years without ever testing the whole system, with frequent outages and failed deployments. A new team spent months building a test environment and never covered the whole system, and the internal timers had to be redesigned into an external scheduler (p. 33).
- source: Freeman & Pryce, Growing Object-Oriented Software, ch. 4 "Kick-Starting the Test-Driven Cycle", p. 33
- evidence: "Because the need for end-to-end testing had not influenced its design, the system was difficult to test."

### goos.slice-order
- phase: first-slice
- ask: Once the first bare connection works, in what order will we add the rest, so that each step adds one new kind of complexity and everyone can tell when it is finished?
- drives: The order of the early feature plan, and so which capabilities the initial structure has to be ready for first.
- branches:
  - if the users' wish list cannot all be delivered in a useful time -> agree with them to get a basic application working first and make it more powerful afterwards. The buyers had asked for things like bidding on related groups of items (p. 76)
  - if one feature is unusable without another -> users may rank the enabling one higher. The buyers put the user interface ahead of the stop price, because adding several items, each with its own stop price, needed that interface (p. 80)
  - if a step covers more than one concept, or nobody could say when it is done -> cut it smaller (p. 79)
- skip when: [inferred] The whole system is small enough to build and check in a single step.
- source: Freeman & Pryce, Growing Object-Oriented Software, ch. 9 "Commissioning an Auction Sniper", p. 79
- evidence: "Each slice should be significant and concrete enough that the team can tell when it's done"

---

## pragprog — Hunt & Thomas, The Pragmatic Programmer (first edition)

### pragprog.one-change-one-module
- phase: boundaries
- ask: If the requirement behind one feature changed completely, how many separate places (screens, back end, database, scripts) would you have to edit and keep in sync? (orthogonality)
- drives: Where module and layer boundaries go (interface, business logic and data access kept independent of each other), and which outside products get wrapped.
- branches:
  - if the answer is more than one -> the parts overlap and every change spreads, so there is no such thing as a local fix. The authors' picture is a helicopter, where every control disturbs all the others (p. 35, p. 38)
  - if a new way of operating the system is plausible (a heating-plant controller built with a graphical interface that later had to accept voice and touch-tone phone control) -> keep the control logic independent so only the interface modules change; both interfaces might then share one code base (p. 38)
  - if the design leans on something outside your control (a phone number used as the customer identifier, until the phone company reassigns area codes) -> remove that dependence (p. 39)
  - if a library or toolkit forces changes through your own code (a remote-call technology that made every caller handle network failures; a persistence scheme that requires objects to be created in a special way) -> it is not independent of your design; isolate it or choose another (p. 39)
- skip when: [inferred] The program does one small job, so there are no separate concerns to keep apart.
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 2 "A Pragmatic Approach" (topic 8 "Orthogonality"), p. 38
- evidence: "Moving a button on a GUI panel should not require a change in the database schema."

### pragprog.reversible-choices
- phase: boundaries
- ask: Which early choices, such as the database product, the overall architecture, or whether the system runs standalone or as client and server, might need to be reversed later, and what would reversing each one cost?
- drives: Which third-party products sit behind an abstract interface, and whether the deployment model is a configuration setting instead of something built into the code. The authors' reasons for reversal include a technology the team cannot hire for, and a vendor bought out by its competitor (p. 45).
- branches:
  - if a vendor product might be swapped (a relational database found too slow in late performance testing, when another vendor's database would be fast enough) -> reduce it to a service such as "persistence" behind an abstract interface, so calls to it are not tangled through the code (p. 45)
  - if the deployment model is uncertain (marketing decides late that servers cost too much and wants a standalone version) -> plan for it up front, so standalone, client-server or multi-tier is a configuration change. The authors say this should take a few days at most; longer means reversibility was not considered (p. 45–46)
  - if a product cannot be hidden cleanly and its calls must be scattered through the code -> record that requirement as metadata and insert the calls automatically, so they can also be removed automatically (p. 46–47)
- skip when: [inferred] The system is short-lived and will be retired before its technology or business setting is likely to change.
- story: A team 85% of the way through coding is told the company has standardised on a different database for every project; everything must be recoded, with weekend work until further notice (p. 44).
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 2 "A Pragmatic Approach" (topic 9 "Reversibility"), p. 45
- evidence: "you are committed to a course of action that cannot be undone, except at great expense."

### pragprog.keep-or-throw-away
- phase: first-slice
- ask: Is the first code we write meant to be kept and grown into the product, or thrown away once it has answered a question? (tracer bullets versus prototypes)
- drives: What the first build covers (every major component joined end to end, or one risky aspect on its own) and the quality it is built to: tracer code carries full error checking and structure, a prototype ignores them.
- branches:
  - if the open question is how the whole application hangs together, and users' needs are still vague -> build tracer code: every major component connected, with trivial insides, kept and filled in over time. For a container-packing tool, that means a first-come-first-served packing rule behind a simple working interface (p. 48, p. 52)
  - if the question concerns one risky aspect (the layout of the interface, or which packing algorithm to use) -> build a prototype, possibly in a different language, then discard it and rebuild in the real environment (p. 52)
  - if sponsors or the local culture may mistake a prototype for a nearly finished product -> prefer tracer code (p. 56)
  - if you find you cannot leave out the details -> you are probably not prototyping at all; tracer code may fit better (p. 53)
- skip when: The authors aim tracer code at cases where you are not fully sure of the target (p. 51). When the team is repeating a system it has already built, neither kind of early build has much to find out [inferred].
- story: A prototype can look deceptively complete, and sponsors may insist on deploying it if expectations were not set; the authors compare this to driving a balsa-wood-and-duct-tape model car in rush-hour traffic (p. 56).
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 2 "A Pragmatic Approach" (topic 10 "Tracer Bullets"), p. 52
- evidence: "Prototyping generates disposable code. Tracer code is lean but complete, and forms part of the skeleton of the final system."

### pragprog.need-versus-policy
- phase: domain
- ask: For each rule the users state, is it the lasting need, or the business's current policy for meeting that need, which may change?
- drives: Whether rules are hard-coded at each point of use, or handled by a general mechanism (such as an access-control system) whose policy is held as editable data.
- branches:
  - if a rule is written down in its current-policy form (only an employee's supervisors and the personnel department may see that employee's record) -> developers tend to code an explicit check at every access, and every change of policy becomes a code change (p. 203)
  - if it is written down as the general need (only authorised users may see an employee record), with today's policy kept separately as an example -> developers tend to build an access-control mechanism, and a change of policy only updates its data (p. 203)
  - if users name a particular screen control (a list box for choosing the loan term) -> find out whether that exact control is required or is just their example of an ability they need (p. 203)
- skip when: [inferred] The system will be retired before any of its business policies are likely to change.
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 7 "Before the Project" (topic 36 "The Requirements Pit"), p. 203
- evidence: "Policies change regularly, so we probably don't want to hardwire them into our requirements."

### pragprog.abstract-the-convention
- phase: data
- ask: Which shortcuts from the way the business works today, such as writing years with two digits, are we about to build into how the system stores and handles its data?
- drives: Whether a core kind of value (dates, in the book's example) is handled through one abstraction that owns its format, storage and arithmetic, or copied in today's shorthand throughout the system.
- branches:
  - if the system automates an existing business process -> it tends to inherit that process's shortcuts unless someone looks past current practice (p. 209)
  - if input, reports or storage must use the shorthand -> still put an abstraction underneath that knows the shorthand is an abbreviated form of the full value (p. 209)
  - if a requirement says only that a kind of value is used, calculated with and stored -> treat that as the requirement for one module that handles the value the same way everywhere (p. 209)
- skip when: [inferred] The value is never stored, compared or calculated with beyond a single use.
- story: The year-2000 problem came from analysts and designers who did not see beyond the business practice of two-digit years and repeated it throughout systems, instead of keeping one date abstraction (p. 208–209).
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 7 "Before the Project" (topic 36 "The Requirements Pit"), p. 209
- evidence: "The earliest data processing applications merely automated existing business processes, and simply repeated the mistake."

### pragprog.how-much-spec
- phase: scale-and-stakes
- ask: How much of the system has to be specified in exact detail before anyone starts building it?
- drives: Whether design proceeds from a detailed written specification, or by moving back and forth between specification, prototypes and code, with what is learned while coding fed back into the specification.
- branches:
  - if the system is life-critical, if detail is demanded by contract or by the working environment, or if a part is an interface or library that other people will call -> write detailed specifications for those (p. 219)
  - otherwise -> returns diminish, and can turn negative, as the detail grows; treat specification and implementation as parts of one process with no hard boundary between them (p. 218–219)
  - if specifications are being layered on other specifications with no prototype or code behind them -> it is easy to specify something that cannot be built; break out with a prototype or tracer code (p. 219)
- skip when: [inferred] The depth of specification is fixed by a contract or regulator, so there is nothing left to decide.
- story: Users may sign off a 200-page requirements document and still, the authors say, flood the team with change requests once they see the running system (p. 217).
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 7 "Before the Project" (topic 39 "The Specification Trap"), p. 219
- evidence: "you reach a point of diminishing, or even negative, returns as the specifications get more and more detailed"

### pragprog.test-the-risky-parts-cheaply
- phase: other
- ask: Which parts of the plan are new to us, unproven, or would sink the system if wrong, and what is the cheapest prototype or experiment that would show whether they work before we build on them?
- drives: Which throwaway experiments run before the main build, and what each one may ignore. The authors list architecture, the structure or contents of outside data, third-party components, performance and interface design as candidates (p. 54).
- branches:
  - if the risk is in how the major parts fit together -> mock up the architecture on a whiteboard or with sticky notes and check responsibilities, collaborations, coupling, duplication and interfaces, and whether each part can reach the data it needs at the moment it needs it. The authors say that last check produces the most surprises (p. 55–56)
  - if the risk is the interface -> a drawing, a paint-program mock-up or an interface builder is enough, and wrong data is acceptable (p. 53)
  - if the risk is computation or performance -> the interface can be crude or absent, but if absolute speed is in question rather than relative speed, use a language close to the real one (p. 53, p. 55)
- skip when: [inferred] Every part of the plan uses technology, data and patterns the team has already run together in production.
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 2 "A Pragmatic Approach" (topic 11 "Prototypes and Post-it Notes"), p. 54
- evidence: "Anything that hasn't been tried before, or that is absolutely critical to the final system."

### pragprog.watch-the-real-work
- phase: what-working-means
- ask: Have we watched the people who will use the system do the job today, instead of relying on how their managers describe it?
- drives: What the system is really for (the reason behind each task, not just the current way of doing it), and whether the interface builds on skills the users already have.
- branches:
  - if requirements come only from management -> expect a different reality on the floor. The authors suggest spending a couple of days on a help desk's phones, or a week in the warehouse whose stock control is being automated (p. 203–204)
  - if users rely on practised physical skills -> the interface has to let them keep using those skills, for example through a transition built on familiar controls (p. 205)
  - if you find out why users do something, not just how -> write the reasons down; they guide everyday implementation decisions, and the system has to solve the business problem, not only meet the stated requirements (p. 203)
- skip when: [inferred] There is no existing work or user to observe, as with a product for an activity nobody performs yet.
- story: A mixing desk that could do anything to sound made recording engineers slower, because it replaced the faders and knobs they work by feel with keyboard and mouse, and hid functions behind obscure names (p. 205).
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 7 "Before the Project" (topic 36 "The Requirements Pit"), p. 204
- evidence: "when you get down on the floor, you'll find a very different reality"

### pragprog.rough-numbers-first
- phase: scale-and-stakes
- ask: Before choosing an approach, have we worked out roughly how big and how fast things are, such as data volumes, transfer times and response times, to see whether the approach can work at all?
- drives: Whether a proposed mechanism can work at the sizes involved (the authors' example is judging whether sending a backup over a given line to a central site is practical), and which subsystems need optimising and which can be left alone (p. 64).
- branches:
  - if someone has built something similar before -> ask them first; the authors call this an estimating trick that always gives good answers (p. 65–66)
  - if you are building a model -> find the parameters that multiply or divide the result (doubling a line's speed doubles the data moved) and get those about right; added terms (a 5 ms delay) matter far less (p. 67)
  - if the arithmetic is right but the answer looks strange -> the model or your understanding of the problem is wrong, which is itself worth knowing (p. 68)
  - if you are quoting a figure -> pick units that match the precision you mean; for durations, 1–15 days in days, 3–8 weeks in weeks, 8–30 weeks in months, and think hard before estimating anything longer (p. 65)
- skip when: [inferred] The sizes and speeds involved are tiny compared with what any reasonable platform handles.
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 2 "A Pragmatic Approach" (topic 13 "Estimating"), p. 64
- evidence: "you will be able to show an apparent magical ability to determine their feasibility"

### pragprog.one-word-one-meaning
- phase: domain
- ask: Is there one shared, written list of the business's terms that users and builders both use with the same meanings? (project glossary)
- drives: The names given to concepts in the system's data and code, and the one document everyone checks them against.
- branches:
  - if users distinguish between near-synonyms (a "client" versus a "customer") -> neither word can be used loosely anywhere in the system (p. 210)
  - if users and developers call one thing by different names, or different things by the same name -> the authors judge the project very hard to succeed (p. 210)
  - if a glossary is kept -> everyone from end users to support staff should use it, so it has to be easy for all of them to reach (p. 210)
- skip when: [inferred] The builders are the only users and the domain has no specialised vocabulary.
- source: Hunt & Thomas, The Pragmatic Programmer, ch. 7 "Before the Project" (topic 36 "The Requirements Pit"), p. 210
- evidence: "very hard to succeed on a project where the users and developers refer to the same thing by different names"
