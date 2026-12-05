# Cards — Accelerate; The Mythical Man-Month; Advanced Microservices

Read: Accelerate ch. 5 "Architecture" (whole) and ch. 4 "Technical Practices" (design-relevant sections); Mythical Man-Month ch. 4, 5 and 11; Advanced Microservices preface, ch. 1 and the opening of ch. 2.

Notes: the Mythical Man-Month PDF supplied is the 1975 first edition (15 chapters and an epilogue). It does not contain "No Silver Bullet", so there is no card on essential vs accidental complexity. Accelerate's extracted text shows no printed page numbers, so its pages are PDF page indexes.

## Accelerate (Forsgren, Humble & Kim)

### accelerate.team-changes-alone
- phase: boundaries
- ask: Will the team that builds each part be able to make big changes to its design without asking permission from, or waiting on work by, people outside the team? (loosely coupled architecture and teams)
- drives: Where system boundaries and team boundaries are drawn. They are drawn together, and each team is cross-functional enough to design, build, test, deploy and operate its own part.
- branches:
  - if yes, and teams rarely need to coordinate with other teams to finish their work -> in the 2017 data this was the largest single contributor to continuous delivery, and high performers' deploys per developer per day went up as they added developers (pdf p. 89, 92)
  - if no, and small implementation decisions need discussion across teams -> the communication between teams gets used up on detail; low performers in the data deployed less often as headcount grew (pdf p. 91–92)
  - if the planned team structure doesn't match the intended architecture -> the design tends to copy the organization's communication structure (Conway), so the authors back changing the team structure to get the architecture you want, the "inverse Conway maneuver" (pdf p. 90)
- skip when: a single team builds and runs the whole system, so there is nobody outside the team to depend on [inferred]
- source: Forsgren, Humble & Kim, Accelerate, ch. 5 "Architecture", pdf p. 89
- evidence: "the biggest contributor to continuous delivery in the 2017 analysis—larger even than test and deployment automation"

### accelerate.release-independently
- phase: boundaries
- ask: Can each part be put into production on its own, without releasing the parts it depends on at the same time? (deployability)
- drives: How parts are separated and how their interfaces are kept compatible so each can ship on its own schedule, and whether "services" are real units of release or only a way of laying out code.
- branches:
  - if yes, on demand and during business hours with negligible downtime -> teams answering this way were more likely to be in the high-performing group (pdf p. 89)
  - if the system is split into services that still have to be deployed together -> the split does not improve delivery; the authors say many so-called service-oriented architectures are like this (pdf p. 90)
  - if the plan relies on a technology choice (microservices, containers, serverless) to provide this -> no guarantee; the authors call the choice of technology the wrong question and say to check the property itself (pdf p. 88, 95)
- skip when: the system is one deployable unit with no other services it depends on, so there is nothing to release separately from [inferred]
- story: The authors report that in practice many service-oriented architectures do not let services be tested and deployed independently of each other, and so do not lift team performance (pdf p. 90).
- source: Forsgren, Humble & Kim, Accelerate, ch. 5 "Architecture", pdf p. 89
- evidence: "We can and do deploy or release our application independently of other applications/services it depends on."

### accelerate.test-in-isolation
- phase: boundaries
- ask: Can most of the testing for one part be done without setting up the whole system together in a shared test environment? (testability)
- drives: Whether each boundary comes with an API and stand-ins (test doubles, virtualized services) so a part can be tested alone, and whether developers can run the full automated suite on their own machines.
- branches:
  - if most testing needs a shared environment where many services are deployed together -> you lose the property that marked high performers, and such environments are often expensive and slow to set up in large organizations (pdf p. 89, 95 note 1)
  - if boundaries are APIs and parts can be tested against stand-ins -> testing on demand becomes possible, which the data links to high performance (pdf p. 90)
  - if test data cannot be obtained on demand -> it limits which automated tests can run; successful teams had enough test data and could get more when needed (pdf p. 82)
- skip when: the whole system is small enough that standing it all up for a test run is quick and cheap [inferred]
- source: Forsgren, Humble & Kim, Accelerate, ch. 5 "Architecture", pdf p. 89
- evidence: "We can do most of our testing without requiring an integrated environment."

### accelerate.core-built-in-house
- phase: scale-and-stakes
- ask: Will the parts that make this product different from competitors be built and changed by your own people, or by an outside company?
- drives: Who builds the core components, and therefore who can change them quickly as the product evolves.
- branches:
  - if an outside company builds the core, or the system mostly integrates against custom software another company built -> low performers were more likely to be in this position (pdf p. 87–88)
  - if your own people build and evolve the core -> this is what the authors recommend for core, strategic software, because delivery performance feeds into organizational performance (pdf p. 88)
  - if the worry is that the kind of system (new build, system of record, packaged, embedded) will cap delivery speed -> in their data it mostly did not; only outsourced custom software and working on mainframes went with low performance, and merely integrating against a mainframe did not (pdf p. 87–88)
- skip when: the part is a commodity rather than something that sets the business apart; the authors' argument is limited to core, strategic software
- source: Forsgren, Humble & Kim, Accelerate, ch. 5 "Architecture", pdf p. 88
- evidence: "low performers were more likely to be using—or integrating against—custom software developed by another company"

### accelerate.config-from-version-control
- phase: first-slice
- ask: Could every environment be rebuilt, and every change to it applied, automatically from what is kept in version control, including configuration and not only code? (comprehensive configuration management)
- drives: Whether environment setup, system and application configuration, and build and deploy scripts are versioned and applied by automation from the first slice, instead of being maintained by hand.
- branches:
  - if only application code is versioned -> you have covered the part the data tied less strongly to delivery performance; versioned system and application configuration correlated more strongly than versioned code (pdf p. 81)
  - if changes need sign-off -> a manual approval step can stay, but once a change is approved it should be applied automatically from version control (pdf p. 71)
  - if environments and configuration can be fully rebuilt from version control -> one of the foundations the authors list for continuous delivery is in place (pdf p. 71)
- skip when: a one-off script or prototype that will never run in a shared environment [inferred]
- source: Forsgren, Humble & Kim, Accelerate, ch. 4 "Technical Practices", pdf p. 81
- evidence: "keeping system and application configuration in version control was more highly correlated with software delivery performance"

### accelerate.team-tool-choice
- phase: other
- ask: Which technology choices will each team make for itself, and which will be the same for everyone?
- drives: The line between a shared standard platform (infrastructure layout and configuration, one way to run and debug any service, pre-approved security libraries) and the tools, languages and frameworks each team picks.
- branches:
  - if teams must choose from an approved list -> they cannot pick what suits their problem or try new approaches; in the data, letting teams choose their tools contributed to delivery and organizational performance (pdf p. 93)
  - if every team runs its services in its own way -> debugging another team's service becomes much harder, close to impossible without a standard way to run every service (Yegge, quoted on pdf p. 94)
  - if a shared standard is offered -> it should make engineers' work easier enough that they adopt it by choice, rather than being imposed for other stakeholders' convenience (pdf p. 94)
- skip when: one team owns the whole system, so the team's choice and the organization's standard are the same decision [inferred]
- source: Forsgren, Humble & Kim, Accelerate, ch. 5 "Architecture", pdf p. 94
- evidence: "there is a place for standardization, particularly around the architecture and configuration of infrastructure"

## The Mythical Man-Month (Brooks)

### mmm.few-minds-own-the-concepts
- phase: other
- ask: Who has the final word on how the system looks and behaves to its users: a small group, or everyone who is building it? (conceptual integrity; architecture vs implementation)
- drives: Whether a small group writes the complete external specification (what the user sees and can do) while a larger group designs the implementation (how it is done), which splits the work by layer instead of handing pieces of the design to many people.
- branches:
  - if a few people own the external specification and the rest build to it -> Brooks reports the system goes together faster and takes less time to test, with much simpler communication (p. 49–50)
  - if the large implementing team writes the specification so that nobody sits idle -> expect it to be late anyway, lower in quality, and more costly to build and change (p. 47–48)
  - if implementers would otherwise be waiting for the specification -> they can start on module boundaries, data structures, algorithms and tools from a rough outline of function plus firm size and speed targets (p. 49)
- skip when: one person or a very small, like-minded team does all of the design, so the concepts already come from a few minds [inferred]
- story: On OS/360, Brooks gave the external specification to a 150-person implementation team rather than a 10-person architecture team that needed three months more than the schedule allowed. The result was three months late anyway and of lower quality, and he estimates the lost coherence added a year to debugging (p. 47–48).
- source: Brooks, The Mythical Man-Month, ch. 4 "Aristocracy, Democracy, and System Design", p. 44
- evidence: "the design must proceed from one mind, or from a very small number of agreeing resonant minds"

### mmm.leave-out-misfit-features
- phase: what-working-means
- ask: When a good feature does not fit the product's core ideas, will we leave it out?
- drives: What goes into scope, judged by how much users can do for each concept they have to learn, rather than by the count of features or by minimalism alone.
- branches:
  - if a proposed feature is good but does not fit the system's basic concepts -> leave it out (p. 46)
  - if many important ideas will not fit -> scrap the design and start again on different basic concepts (p. 46)
  - if the design is judged by amount of function alone, or by simplicity alone -> it reaches only half the goal; Brooks's test is function measured against conceptual complexity (p. 43–44)
- skip when: a short-lived prototype that nobody will have to learn as a whole [inferred]
- story: OS/360's builders rated it by how much it could do, and the PDP-10 time-sharing system's builders rated theirs by how spare its concepts were. Measured by ease of use, Brooks says each was lopsided (p. 43–44).
- source: Brooks, The Mythical Man-Month, ch. 4 "Aristocracy, Democracy, and System Design", p. 46
- evidence: "Good features and ideas that do not integrate with a system's basic concepts are best left out."

### mmm.plan-to-throw-one-away
- phase: first-slice
- ask: Is the first version meant to go to customers, or to be built, learned from, and then replaced? (pilot system)
- drives: Whether the first build is planned and scheduled as a pilot that will be discarded, and what customers are promised about it.
- branches:
  - if the system uses a new concept or new technology -> expect the first build to be barely usable (too slow, too big, awkward, or all three); a redesign will happen whether planned or not (p. 116)
  - if the throwaway is delivered to customers to save time -> users suffer, the builders are distracted by the redesign, and the product earns a reputation the redesign will struggle to shake (p. 116)
  - if the throwaway is planned from the start -> the redesign can be scheduled, and it can replace the pilot all at once or piece by piece (p. 116)
- skip when: neither the system concept nor the technology is new to the team. Brooks makes the throwaway unavoidable specifically for new concepts or new technology, though he also says most first systems are barely usable [inferred]
- source: Brooks, The Mythical Man-Month, ch. 11 "Plan to Throw One Away", p. 116
- evidence: "Hence plan to throw one away; you will, anyhow."

### mmm.second-system
- phase: other
- ask: How many systems of this kind has the lead designer already built? (second-system effect)
- drives: Who leads the design, and whether each feature is held to an explicit cost budget.
- branches:
  - if none -> a first design tends to be spare and careful, because the designer knows how much they do not know (p. 55)
  - if exactly one -> expect over-design, with every frill saved up from the first system going in; give each small function a budget (memory, time per call) that guides decisions and warns during implementation (p. 55, 58)
  - if techniques are being carried over from earlier systems -> check that the assumptions they were built for still hold, or effort goes into perfecting something the new system has made obsolete (p. 56–57)
- skip when: the lead has built two or more systems of this kind. Brooks says that by the third, past experience separates what is general from what was particular, and his remedy for managers is a senior architect with at least two systems behind them (p. 55, 58)
- story: OS/360 included one of the finest static-overlay linkers ever built, in a system whose basic assumption was dynamic memory allocation, which made overlays unnecessary. The linker ended up slower than most of the compilers, even when used only for linking (p. 56–57).
- source: Brooks, The Mythical Man-Month, ch. 5 "The Second-System Effect", p. 55
- evidence: "This second is the most dangerous system a man ever designs."

### mmm.cost-of-later-fixes
- phase: other
- ask: When someone fixes a bug after release, will the design make it clear what else the fix might break?
- drives: A structure with few, precisely defined interfaces between modules, a budget for re-running the whole test suite after every fix, and an expectation that the system will one day need redesigning.
- branches:
  - if the side effects of a change are hidden -> each fix has a 20–50% chance of introducing a new defect, so every fix needs close to full regression testing, which is very costly (p. 122)
  - if the program will be widely used -> maintenance typically costs 40% or more of what development cost, and more users find more bugs (p. 121)
  - if it lives through many releases -> in Lehman and Belady's data, total modules grew linearly with release number but modules touched per release grew exponentially; fixes eventually stop gaining ground and a ground-up redesign is needed (p. 122–123)
- skip when: a short-lived program with few users that will not be maintained after delivery [inferred]
- source: Brooks, The Mythical Man-Month, ch. 11 "Plan to Throw One Away", p. 122
- evidence: "fixing a defect has a substantial (20-50 percent) chance of introducing another."

## Advanced Microservices (Hunter)

### microservices.one-program-or-many
- phase: boundaries
- ask: Should the product be built as one program, or as several small single-purpose programs that call each other over the network? (monolith vs microservices)
- drives: The unit of deployment and ownership, and which costs (being blocked by other teams, compatibility discipline, ramp-up across languages) are taken on in exchange for which benefits.
- branches:
  - if the main worry is tangled code -> separate services make tangling harder, but a skilled, disciplined team can keep modules apart inside one codebase (p. 1)
  - if separate teams need clear ownership -> each team owns a whole service, including deployment, monitoring and language, but it gets blocked whenever a service it depends on needs a change, and the organization needs a directory of who owns what (p. 1–2)
  - if parts must ship on their own schedules -> a small service can deploy many times a day, but unless backward compatibility is maintained carefully a release breaks the services that call it (p. 2)
  - if different parts suit different languages -> each service can use its own, at the cost of people no longer moving easily between teams (p. 2)
- skip when: one small team builds the whole product and needs neither separate release schedules nor different languages [inferred]
- source: Hunter, Advanced Microservices, ch. 1 "Introduction", p. 1
- evidence: "neither approach is absolutely better or worse than the other."

### microservices.split-by-nouns-and-verbs
- phase: domain
- ask: Reading the plain product description, which of the things and actions in it deserve a separately owned part of their own?
- drives: The first list of services and what each one owns. Each service should be describable in one sentence that does not need the word "and".
- branches:
  - if a noun is something that has to be stored (user, photo, location, tag) -> it usually gets its own service (p. 4)
  - if an action is complex and central, like a timeline or a search that gathers items for a user -> it can warrant its own service and team instead of living inside the service that stores those items (p. 4)
  - if two uses of the same data differ sharply in how often they happen (checking a login token on every call vs reading a user's profile) -> keep them in separate services even though they are related (p. 4)
  - if something is likely to be triggered later by many different events (sending e-mail) -> give it its own service from the start (p. 4)
- skip when: the product will be one program; the same list still helps, but the split becomes modules rather than services [inferred]
- source: Hunter, Advanced Microservices, ch. 1 "Introduction", p. 4
- evidence: "you should be able to describe what a service does using a single sentence"

### microservices.queries-within-one-area
- phase: data
- ask: Does any single data lookup reach across two areas of the product that might later become separate parts?
- drives: Whether each query stays within one area, with areas passing IDs to each other instead of joining their data in one lookup.
- branches:
  - if yes -> the lookup has to be broken up before the areas can be separated; for example, one query that checks a password and returns the user's profile becomes one call that checks the credentials and returns an ID, and a second that fetches the profile by that ID (p. 6)
  - if lookups stay inside one area -> the areas are easier to split when the time comes. The author gives this advice for breaking up an existing system; applying it from the start of a new one is an extension [inferred]
- skip when: the areas will never be separated into different services or data stores [inferred]
- source: Hunter, Advanced Microservices, ch. 1 "Introduction", p. 6
- evidence: "you'll need to separate it into multiple queries. Doing so will make the concerns easier to split"

### microservices.granularity-by-teams
- phase: boundaries
- ask: How finely should the product be split, given how many teams there are and how complex each part is? (service granularity)
- drives: The number of services and which team owns which, including shared teams that cut across all of them.
- branches:
  - if one function needs rare specialist skill (resizing images as fast as possible, in the book's example) -> it can justify its own service and team (p. 5)
  - if several services need a lot of shared knowledge -> give them one owning team, such as a single user team for the user, login and e-mail services (p. 5)
  - if services are static and simple -> one team can own several of them instead of each having a dedicated team (p. 5)
  - if every product team would otherwise build the same infrastructure or interface pieces -> add cross-cutting teams, such as operations and design, so infrastructure is shared and the user interface stays coherent (p. 5)
- skip when: a single team builds everything, so granularity is decided by the other cards alone [inferred]
- source: Hunter, Advanced Microservices, ch. 1 "Introduction", p. 5
- evidence: "The granularity an organization should choose for its services depends on the size of teams and complexity of each service."

### accelerate.change-approval
- phase: operate
- ask: Who approves a change before it reaches production: a body outside the team (a manager or a change advisory board), someone only for high-risk changes, peers on the team, or no one?
- drives: The approval step in the delivery pipeline; how a segregation-of-duties rule is met; lead time for every change.
- branches:
  - if every change needs approval from outside the team -> expect slower delivery and no stability gain. In the authors' survey data, external approval was negatively correlated with lead time, deployment frequency and restore time, and not correlated with change fail rate (pdf p. 105).
  - if only high-risk changes (database changes, say) need approval -> not correlated with delivery performance in their data (pdf p. 105).
  - recommended -> lightweight peer review (pair programming or code review within the team) plus a deployment pipeline that detects and rejects bad changes, for code, infrastructure and database changes alike (pdf p. 105).
  - if a regulation or auditor requires segregation of duties (PCI DSS, for example) -> meet it without a board: someone who did not write the change approves it in a system of record (a pull-request approval), and changes reach production only through an automated pipeline from version control, which also gives auditors a complete record (pdf pp. 105–106).
- skip when: [inferred] A one-person project with no peer to review.
- story: The authors call the result surprising: teams requiring outside approval did worse than teams with no approval process at all (pdf p. 105).
- source: Forsgren, Humble & Kim, Accelerate, ch. 7 "Management Practices for Software", pdf p. 105 (also pdf p. 106)
- evidence: "It is, in fact, worse than having no change approval process at all."

### accelerate.branch-lifetime
- phase: working
- ask: How long will code live on a branch before it is merged into the main line (trunk), and will there be code freezes or stabilisation periods before releases?
- drives: Branching model; continuous-integration setup; how unfinished work is kept out of users' way; release process.
- branches:
  - if branches live for days or weeks, or releases need code freezes -> in the survey, teams that did well had fewer than three active branches, merged branches within a day, and never had code freezes or stabilisation periods. The authors report this held regardless of team size, organisation size or industry (pdf p. 83).
  - if the team prefers a branch-based flow such as GitHub Flow -> it fits, provided branches are short-lived and merged into trunk at least daily, which is ordinary continuous integration (pdf p. 83).
  - in either case -> every merge triggers a build that runs the unit tests, and a failure is fixed immediately (pdf p. 72).
- skip when: [inferred] Open-source projects that take contributions from outsiders through long-lived forks.
- source: Forsgren, Humble & Kim, Accelerate, ch. 4 "Technical Practices", pdf p. 83 (also pdf p. 72)
- evidence: "Teams that did well had fewer than three active branches at any time"

### accelerate.delivery-metrics
- phase: operate
- ask: How will you know whether the team delivers software well: by output (lines of code, velocity, utilisation) or by outcomes (how long a change takes to reach production, how often you deploy, how fast you restore service, how often changes fail)?
- drives: What the team tracks and reports; which incentives that creates; whether anyone argues for trading speed against stability.
- branches:
  - if delivery is measured by lines of code, velocity or utilisation -> those measure output rather than outcomes, and individual or local results rather than the team's or the whole system's. Rewarding lines of code yields bloated software that costs more to change (pdf p. 41).
  - use four measures -> lead time (from code committed to code successfully running in production), deployment frequency, time to restore service, and change fail rate, the share of changes that degrade service or need a hotfix, rollback or patch (pdf pp. 43–46).
  - if someone proposes slowing down to gain stability -> in the authors' data, high performers did better on all four measures at once; they found no trade-off between speed and stability (pdf p. 48).
- books differ: DORA's 2024 report (dora.dev) now uses five metrics: change lead time, deployment frequency and failed deployment recovery time as throughput; change fail rate and a new rework rate (unplanned deployments to fix user-facing bugs) as stability (pp. 10–12). It still finds the best teams excel on all four classic metrics (p. 6), but says throughput and stability have started to show some independence and deserve separate consideration (p. 39). See dora.ai-adoption-delivery.
- skip when: [inferred] Before the first production release, when there is nothing deployed to measure.
- story: In 2017, compared with low performers, high performers deployed 46 times more often, had 440 times faster lead time, recovered 170 times faster, and had a fifth of the change failure rate. Against 2016, the gap narrowed on speed and widened on stability; the authors speculate that low performers pushed speed without building in quality, and got larger failures that took longer to fix (pdf p. 38).
- source: Forsgren, Humble & Kim, Accelerate, ch. 2 "Measuring Performance", pdf p. 48 (also pdf pp. 38, 41, 43–46)
- evidence: "there is no tradeoff between improving performance and achieving higher levels of stability and quality"

### accelerate.always-deployable
- phase: operate
- ask: Will the software be kept deployable at all times, with deployment fully automated and a broken build fixed before any new feature work, so a release can go out on demand during working hours?
- drives: The deployment pipeline; the rule for what happens when the build breaks; whether deployments are after-hours events; on-call load after deployments.
- branches:
  - if deployments need manual steps or happen outside business hours -> painful deployments contribute to high stress and a feeling of lack of control. Ask the team how painful deployments are and fix what hurts most (pdf p. 122).
  - if the pipeline reports the system is not deployable -> fixing that comes ahead of new features; the system should be deployable to production on demand at any time (Appendix A, pdf p. 224).
  - in every case -> automated unit and acceptance tests run against every commit, and no one calls work done until the relevant automated tests are written and passing (pdf p. 72).
  - after deployment -> also watch for systems that keep paging on-call staff after hours; the authors count that as deployment pain too (pdf p. 124; see sre.pager-budget).
- skip when: [inferred] None for a system that will be changed after launch.
- story: In the survey data, the continuous-delivery practices together were linked to less deployment pain and less team burnout, not only to faster delivery (pdf p. 73).
- source: Forsgren, Humble & Kim, Accelerate, ch. 9 "Making Work Sustainable", pdf p. 122 (also pdf pp. 72–73, 124, 224)
- evidence: "Complex, painful deployments that must be performed outside of business hours contribute to high stress"

### accelerate.who-writes-tests
- phase: working
- ask: Who will write and maintain the automated tests: the developers who write the code, a separate QA team, or an outside party?
- drives: Test ownership; how testable the design becomes; what testers spend their time on; how test data is supplied.
- branches:
  - if QA or an outsourced party mainly creates and maintains the automated tests -> not correlated with IT performance in the authors' data (pdf p. 81).
  - if developers own the acceptance tests -> the authors' explanation: code becomes more testable when its authors test it, and developers care more about tests they are responsible for (pdf p. 81).
  - testers stay essential -> exploratory, usability and acceptance testing, and helping developers evolve the automated suites (pdf p. 81).
  - if tests are flaky -> tests must find real failures and pass only releasable code; quarantine unreliable ones or delete them (pdf p. 81; Appendix A, pdf p. 223).
  - test data -> enough to run the suite, available on demand, conditioned in the pipeline, but keep the amount the tests need as small as possible (Appendix A, pdf p. 224).
- skip when: [inferred] A project with no automated test suite planned at all, where the first question is whether to have one.
- source: Forsgren, Humble & Kim, Accelerate, ch. 4 "Technical Practices", pdf p. 81 (also pdf pp. 223–224)
- evidence: "having automated tests primarily created and maintained either by QA or an outsourced party is not correlated with IT performance"

### microservices.error-contract
- phase: boundaries
- ask: What will an API error look like to the caller: one consistent error body across every endpoint, with machine-readable codes and a pointer to the field at fault, or whatever each endpoint and framework happens to return?
- drives: The error format all services share; which errors name a field and which are generic; how the server catches failures it did not anticipate.
- branches:
  - if the error is about a specific input -> return a validation error that names the field and says what is wrong, so a caller's user interface can show the message next to that field (p. 40).
  - if the error cannot be traced to one input (the database is down) -> return a generic error with a human message and a code (p. 41).
  - in every case -> give a string code meant for comparison separately from the human-readable message, which should never be compared (p. 42).
  - if the framework returns HTML error pages by default -> catch every error the server can produce and still answer in the format the caller expects. Test by sending malformed JSON, huge uploads, corrupt headers and floods of requests (p. 42).
- skip when: [inferred] An internal endpoint with a single caller written by the same team.
- source: Hunter, Advanced Microservices, ch. 2 "HTTP API Design", p. 40 (also pp. 41–42)
- evidence: "Make sure that there is consistency between errors regardless of the endpoint."

### microservices.service-discovery
- phase: boundaries
- ask: When services run as a changing number of instances, how will a caller find a healthy instance to talk to: the client picks one from a list it keeps (client-side discovery), or a central router picks for it (server-side discovery)?
- drives: Whether every client carries routing logic or a router sits in the path; the extra network hop; how the discovery system itself is kept available; health checks and registration.
- branches:
  - if latency matters most and clients are your own code -> client-side discovery: the fewest network hops, but every client must know the instances and the routing logic, and with many languages the shared library has to be written many times (p. 75).
  - if clients cannot or should not route (for example, clients outside the organisation) -> server-side discovery: one extra hop, often lower overall complexity, but it can become a single point of failure depending on how it is built (pp. 75–76).
  - Hunter's own view -> use both, for different areas of the system (p. 74).
  - in every case -> run discovery itself redundantly, typically three to five nodes using a quorum, or it becomes the single point of failure; providers register themselves and keep passing health checks (p. 73).
- skip when: [inferred] A single deployable (see microservices.one-program-or-many), or a platform that already provides discovery.
- source: Hunter, Advanced Microservices, ch. 4 "Service Discovery", p. 74 (also pp. 73, 75–76)
- evidence: "in my opinion an organization should implement both for different areas of their system"

### microservices.trace-every-request
- phase: operate
- ask: When a request fails or slows down somewhere among several services, can you tell which caller sent it and follow it through every service it touched?
- drives: Required caller identification on every request; a request ID passed between services; a shared log format; how much detail is logged in production.
- branches:
  - if callers send generic identifiers (a library's default user agent) -> require every caller to send a meaningful name, plus a version or commit hash, so an error spike can be traced to the service and the deploy that caused it (pp. 119–120).
  - if one user request fans out into calls to several services -> generate a unique ID where the request first enters, pass it to every downstream service in a header, and log it everywhere; the header's name matters less than using the same one in every service (p. 135).
  - if production logs only warnings and errors -> instead of redeploying with more logging to debug, buffer the detailed messages for each request and send them only when that request fails (p. 136).
- skip when: [inferred] A single service with no downstream calls.
- story: Hunter's example: an error spike starts at 1 p.m. and affects 25 percent of inbound requests. Without caller names, the team guesses from endpoints, asks other teams, and reads deploy logs; with them, the logs show every failing request comes from one service, and its owners can be told (p. 119).
- source: Hunter, Advanced Microservices, ch. 7 "Monitoring", p. 135 (also ch. 6 "Consumers", pp. 119–120; p. 136)
- evidence: "When a request first enters, the system generates a unique identifier for this request."

### microservices.api-change-policy
- phase: integrations
- ask: When an API or a stored value has to change in a way callers might not expect (a field renamed, a value that now means something else), how will callers find out, how long will the old behaviour keep working, and does the whole organisation version changes the same way?
- drives: When a version number changes; the deprecation and removal process; the versioning mechanism (URL segment or header).
- branches:
  - if the change only adds optional attributes or new endpoints -> no new version is needed, because nothing breaks; update the documentation (p. 121).
  - if the change breaks backward compatibility -> release a new version while the old one keeps working, deprecate the old one with a removal date, and tell callers to upgrade (pp. 120–121).
  - if each team versions differently -> pick one method per service, and ideally one for the whole organisation, so services that call many others are not juggling schemes. A URL segment such as /v1/ is the easiest for most callers (p. 121).
- skip when: [inferred] The API and all its callers are deployed together by one team.
- story: Hunter has had his own Facebook applications made useless by breaking API changes, and could find no versioning scheme in Facebook's Graph API documentation: "Don't be like Facebook" (p. 121). See ddia.compatibility-both-ways for the data-format side.
- source: Hunter, Advanced Microservices, ch. 6 "Consumers", p. 120 (also p. 121)
- evidence: "Remember that an API is a published contract between a server and a consumer."

### microservices.consumer-access
- phase: security
- ask: If outside developers will call the API, what can each of them do by default, how do they get more, and where are their request rates limited?
- drives: Default permissions for unknown callers; per-user permission scopes; per-caller rate limits; where limits are enforced and how callers can see them.
- branches:
  - if a caller is unknown -> give it the default, restrictive permissions; trusted partners get wider permissions assigned by hand, or callers may earn them (pp. 126–127).
  - if a caller acts on behalf of a user -> the user sees the permissions requested and grants or refuses them; destructive or powerful ones (changing a profile, moving money) should be shown prominently (pp. 127–128).
  - if rate limits are needed -> limit per caller, or per user per caller, and enforce them only where user requests first enter the organisation, not between internal services. Expose the limit, the remaining count and the reset time to callers (p. 130).
- skip when: [inferred] An API with no callers outside the team or organisation.
- source: Hunter, Advanced Microservices, ch. 6 "Consumers", p. 130 (also pp. 126–128)
- evidence: "Rate limiting should not be enforced if your service is consumed only internally."

### microservices.language-count
- phase: working
- ask: How many programming languages and frameworks will the organisation build services in, given that shared libraries (logging, metrics, authentication clients) only work within one language?
- drives: The list of supported languages; which common patterns become shared modules; how much code gets re-implemented per language.
- branches:
  - if several services repeat the same plumbing (metrics calls, log format, calls to a common user service) -> pull it into a shared module owned by the team that owns the service it talks to (p. 165).
  - if teams pick languages freely -> shared modules stop being shareable across the language line. Hunter's back-of-the-napkin limit: max languages = floor(sqrt(developers / 5)), about 1 language at 5 developers, 2 at 20, 3 at 45, offered as a guide, not a rule (p. 166).
- books differ: Accelerate found that teams choosing their own tools did better (see accelerate.team-tool-choice); Hunter argues for a few core languages chosen company-wide. Accelerate's own card also wants one standard way to run and debug services, so the two meet at a shared platform with a short language list.
- skip when: [inferred] One team, one service.
- source: Hunter, Advanced Microservices, ch. 9 "Collaboration", p. 166 (also p. 165)
- evidence: "it should help prevent your organization from spiraling into “polyglottic chaos.”"

### microservices.patches-welcome
- phase: working
- ask: When one team is blocked by a bug in another team's service, can it fix the bug itself and send the change, and is the owning team's code set up to accept such contributions?
- drives: Whether repositories are discoverable across teams; contribution documentation; automated quality checks; how rejections are explained.
- branches:
  - if teams can only file bug reports -> the owner has to stop, reproduce, fix, test and meet coverage rules, and the blocked team waits (p. 169).
  - if contributions are welcome -> the code must be discoverable, documented (check out, install, build, test, lint), and every quality rule the owners care about automated in commit hooks and CI, so a contribution arriving with green checks can be merged quickly (p. 169).
  - if a contribution is refused -> say precisely why, in a way that does not stop the contributor from trying again (p. 170).
- skip when: [inferred] A single team owns everything.
- source: Hunter, Advanced Microservices, ch. 9 "Collaboration", p. 169 (also p. 170)
- evidence: "The most surefire way to get a blocking bug fixed is to contribute the necessary code change"
