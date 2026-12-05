# Cards — Domain-Driven Design: Tackling Complexity in the Heart of Software (Eric Evans)

Read: ch. 2, ch. 4, ch. 6 (Aggregates section, pdf pp. 116–125), ch. 14 and ch. 15 in full; skimmed ch. 16 (opening and "Evolving Order", pdf pp. 383–388) and ch. 17 ("Assessment First" to "Six Essentials", pdf pp. 422–428). This edition shows no printed page numbers, so every page below is a pdf page index.

### ddd.smart-ui-or-domain-layer
- phase: scale-and-stakes
- ask: Is this mostly screens for entering and viewing data with few business rules, or is the business logic complex enough to need its own separately designed layer? (Smart UI vs. layered architecture)
- drives: Whether business rules are written straight into each screen over a shared relational database, or isolated in a domain layer kept apart from UI, application coordination and infrastructure code. It also decides the tooling.
- branches:
  - if the work is simple data entry and display with few rules, and the team are not experienced object modelers -> put the logic in the UI, split the product into small separate screens, share data through a relational database, and use the most automated UI/4GL tools available. Do not "hedge" by using a general-purpose language; that buys cost, not flexibility.
  - if the application is complex and the team commits to model-driven design -> isolate the domain layer from the very first iteration and bring in the expertise needed; first steps taken without that separation usually leave the project stuck as a Smart UI.
  - if it falls in between -> a style that separates UI from application logic without an object model (transaction script) can work; Evans's test is whether domain code is isolated and only loosely coupled to the rest.
  - if Smart UI is chosen -> accept that rules get duplicated across screens, systems integrate only through the database, there is no graceful path to richer behavior, and the only way out later is replacing whole applications.
- skip when: Evans gives no exemption; he says this choice has to be made at the outset because a Smart UI cannot be migrated away from short of replacement (pdf p. 80). It matters little for software with no business rules at all, such as a pure technical utility [inferred].
- story: Evans's scenario: an inexperienced team on a simple, short project adopts layered, model-driven design, struggles up the learning curve, and the project is cancelled before it delivers. Even if it had finished, it would have produced a simple system nobody asked to be rich.
- source: Evans, Domain-Driven Design, ch. 4 "Isolating the Domain", pdf p. 79
- evidence: "Domain-driven design pays off best for ambitious projects, and it does require strong skills."

### ddd.core-domain
- phase: domain
- ask: Which part of the business is the reason to build custom software at all, as opposed to the parts nearly every business needs? (core domain vs. generic subdomains)
- drives: Where design effort and the strongest developers go; which parts are made distinctive and which are kept generic or bought; whether a vendor framework is allowed to shape a given part; which part is treated as confidential.
- branches:
  - if a part is distinctive and central to what the product is for -> keep it small and clearly marked off from everything else, staff it with strong long-term developers working with domain experts, and spend the modeling effort there. Every other investment is justified by how it supports this part.
  - if a part is something many businesses need (org chart, accounting ledgers, time zones) -> separate it, give it lower priority, keep the core developers off it, and look at buying it or following a published model.
  - if a framework or purchased package constrains the distinctive part -> either remove it from that part, or admit the part was not as distinctive as thought and redraw the line, or accept there are no special needs and buy instead.
  - if nobody can write about one page describing the distinctive part and its value, leaving out what any system would need (for an airline: passenger priorities and booking strategies, not UI speed, XML interfaces or logo caching) -> the core has not been identified yet (domain vision statement).
- skip when: When nothing in the product is special; Evans says that if the core has no special needs, a lower-risk route such as buying software should be considered (pdf p. 353).
- story: On a syndicated-loan system, most of the strong developers worked on database mapping and messaging. The one experienced object designer built an elegant, generic comment feature that went into production but was peripheral, while an inexperienced developer turned the mission-critical loan module into a tangle the project nearly did not recover from.
- source: Evans, Domain-Driven Design, ch. 15 "Distillation", pdf p. 351
- evidence: "Apply top talent to the CORE DOMAIN, and recruit accordingly."

### ddd.one-meaning-per-term
- phase: boundaries
- ask: Does any business word mean different things to different teams or user groups, and if so, where exactly does each meaning apply? (bounded context)
- drives: Explicit boundaries for each model, stated in terms of which team owns it, which part of the application uses it, and which code base and database schema hold it; and the rule that objects are translated across a boundary, not reused.
- branches:
  - if two groups attach different meanings or rules to one word (billing customers and paying vendors both say "charge") -> give each its own model and objects, and translate explicitly where they meet. Do not reuse code across the boundary.
  - if two teams intend to share part of a model but have no process for it -> either agree on a jointly owned shared subset with both teams' tests run together (shared kernel), or stop sharing code until that is in place.
  - if a set of work is inside one boundary -> keep the model strictly consistent there, merging all work frequently with automated tests so splits are caught early (continuous integration).
  - if you see the same term used with different meanings, or two objects that represent the same thing -> that is the symptom of models mixed without a drawn boundary; decide whether to pull them back together or separate them deliberately.
- skip when: A single small team serving one group of users, with no shared or external systems, so only one meaning of each term is in play [inferred].
- story: An invoicing team reused another team's Charge object, adopting its "posted amount" field in place of their planned "amount due" and adding an expense code. Days later the bill-payment module showed mysterious charges with no "percent deductible" value, and its month-to-date tax report crashed (pdf p. 295).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 299
- evidence: "Explicitly define the context within which a model applies."

### ddd.how-many-models
- phase: boundaries
- ask: How many separately designed parts should the system be split into, given the team size and how tightly the features depend on each other? (number of bounded contexts and their relationships)
- drives: The count of model boundaries in the system being built, which team owns each (roughly one team per boundary), and how neighbouring parts relate: a shared subset, a supplier/consumer arrangement, or no connection.
- branches:
  - if fewer than ten people are working on tightly interrelated functionality -> one boundary for the whole system. A larger single model gives smoother user workflows and avoids translation, which can be hard or impossible.
  - if the team grows to where frequent merging gets hard -> break off relatively independent functionality into parts of fewer than ten people each; share a jointly owned subset where overlap is large (shared kernel); where all dependencies run one way, set up supplier and consumer teams.
  - if two groups' modeling needs keep clashing, or a user group's specialized jargon is worth keeping -> let their models go separate ways, with a translation layer the two teams maintain together. Watch that this does not become an excuse for parochial models.
  - if the parts must be released independently -> prefer translation layers between them, since one side can change behind an unchanged interface; a shared subset forces coordinated development and deployment. Evans says the feasibility of the deployment plan should feed back into where boundaries are drawn (pdf p. 341).
- skip when: A team of under ten on closely related features; Evans says a single boundary is the likely choice there, so there is nothing to divide (pdf p. 339).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 339
- evidence: "this would be a likely choice for a team of fewer than ten people working on highly interrelated functionality."

### ddd.consistency-boundaries
- phase: data
- ask: Which business rules must hold every time a change is saved, and which ones may be allowed to catch up a little later? (aggregates)
- drives: Transaction and locking scope; which records are loaded, saved and deleted together behind a single entry point; whether shared data is copied in or referenced live; and which rules are reconciled later by events, batch jobs or a user work queue.
- branches:
  - if a rule ties a tight group together (the lines of a purchase order must not exceed its approval limit) -> treat the order and its lines as one unit with one entry point, lock and save the whole unit, and let outside objects refer only to that entry point.
  - if a rule spans two such units -> do not enforce it in the same transaction; resolve it within an agreed time through events, batch processing or similar.
  - if some data is used by many units and changes less often (a part's catalogue price) -> copy the value into the unit when it is used instead of linking to the live record. This removes contention and matches how the business treats past orders.
  - if many people edit different pieces of one large unit at the same time -> whole-unit locking becomes cumbersome; redraw the boundary using how often each kind of record changes.
- skip when: Short-lived objects that are never stored need none of this (pdf p. 116); Evans says the problem is sharpest when many users change the same objects concurrently (pdf p. 118).
- story: George and Amanda each lock and edit a different line of the same purchase order. Both saves succeed, and the stored order now breaks its approval limit without anyone knowing. Locking the parts as well then causes contention and deadlock between three users (pdf pp. 122–124).
- source: Evans, Domain-Driven Design, ch. 6 "The Life Cycle of a Domain Object", pdf p. 120
- evidence: "Any rule that spans AGGREGATES will not be expected to be up-to-date at all times."

### ddd.integrate-at-all
- phase: integration-failure
- ask: Do these two features really need to call each other or share data while running, or would putting them side by side on one menu be enough? (separate ways)
- drives: Whether two parts are integrated at all, or built as independent small applications with no shared logic and little or no data passed between them.
- branches:
  - if neither calls the other, they don't act on the same objects, and they don't share data while operating -> don't integrate, not even through a translation layer; link them from the same menu or desktop and let each use the simplest specialized solution.
  - if they are only related within a use case -> that by itself is not a reason to integrate them.
  - if integration turns out to be needed later -> expect translation layers that may be complex, because models that grew apart are hard to merge.
- skip when: Features that must act on the same records within one operation, where integration is not optional [inferred].
- story: An insurance-claims project had nothing to show after a year. In a week of replanning, the team split off features such as adjusters' access to existing databases into small tools (an HTML report on the intranet, a query built with a standard package) launched from one menu; these were delivered almost overnight. The main application stalled again, and those small tools were the project's only lasting output (pdf p. 328).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 327
- evidence: "Just because features are related in a use case does not mean they must be integrated."

### ddd.adopt-or-translate
- phase: integration-failure
- ask: When we connect to a system we don't control, do we adopt its view of the business as our own, or protect our own design with a translation layer? (conformist vs. anticorruption layer)
- drives: Whether our model copies the external system's model, or sits behind an isolating layer of services, facades, adapters and translators; and so how large the integration code will be.
- branches:
  - if our product is really an extension of a dominant system and the interface to it is large -> conform fully: extend its model, never modify it. Translation would otherwise cost more than the features themselves.
  - if we are building a major new system, the interface is small, or the other system is badly designed -> keep our own model behind a translation layer; when the other side's concepts start leaking in, make it a full protective layer (anticorruption layer).
  - if it is an off-the-shelf component with a large interface -> follow its model; if it isn't good enough to follow, question whether it is worth having.
  - if data passed between the systems looks like plain primitive values -> do not assume it means the same thing on both sides; meaning comes from how each system associates the data, and a low-level interface throws that away.
- skip when: The integration is not really essential; Evans says to consider going separate ways first and to be sure integration is needed (pdf p. 338).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 338
- evidence: "If the integration is really essential, you can choose between two extremes: CONFORMIST or ANTICORRUPTION LAYER."

### ddd.legacy-replacement
- phase: first-slice
- ask: Is the new system replacing an existing one, and will it take over all at once or one function at a time while the old one keeps running?
- drives: The shape of the first release, the migration order, and the testing strategy for the changeover.
- branches:
  - if the plan is to replace everything at once -> Evans lists attempting too many legacy replacements at once as a risk of trying to unify a large project under one model (pdf p. 296), and says replacing all the legacy is too much to take on at once.
  - if the replacement is piecemeal -> the first release can be a small new application that hands its work to the old system through a protective translation layer; each iteration moves one function across, extends the layer, deploys, and then removes translation that is no longer needed.
  - if choosing what to move first -> all else equal, move the functions that shrink the translation layer, and settle the testing approach (possibly running old and new in parallel) at the start.
  - if the old system is badly designed -> it cannot be taken apart a little at a time; leave its unused parts in place until the whole thing can be switched off.
- skip when: Nothing existing does any of this work today [inferred].
- story: Evans's legacy booking example: a small, quick first release sets up shipments and passes them through a translation layer to the old booking system, so the new system can develop independently and take over functions release by release while the combined system keeps operating (pdf p. 325).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 322
- evidence: "people enthusiastically set out to replace all the legacy, but this is just too much to take on at once."

### ddd.first-slice-hits-core
- phase: first-slice
- ask: Does the first end-to-end version exercise the hardest, most distinctive business logic, or only easy supporting features?
- drives: What the first working slice contains.
- branches:
  - if the team has proven skills and knows the domain well -> the first slice can concentrate on proving the technical architecture.
  - otherwise -> build the first slice on some part of the distinctive business logic, however simple. A slice through an easy supporting area proves the plumbing but hides the domain risk: unexpected complexity, poor access to business experts, or skill gaps.
  - if the project means to keep business logic in its own layer -> the first tentative steps must already be built that way, or the project will most likely end up with its logic in the UI (pdf p. 80).
- skip when: Evans exempts teams with proven skills working in a very familiar domain (pdf p. 360).
- source: Evans, Domain-Driven Design, ch. 15 "Distillation", pdf p. 360
- evidence: "the first-cut system should be based on some part of the CORE DOMAIN, however simple."

### ddd.upstream-will-serve-us
- phase: integration-failure
- ask: If our part depends on another team's system, does that team have a real reason to plan its work around our needs? (customer/supplier vs. conformist)
- drives: Whether we can plan around features the other team promises; whether jointly written acceptance tests go into their build; or whether we fall back to following their model, insulating ourselves, or dropping the dependency.
- branches:
  - if both teams answer to the same management, or our business genuinely matters to the supplier -> set up a formal customer/supplier relationship: our representatives join their planning, our needs are negotiated and scheduled, and automated acceptance tests for the interface we expect are written jointly and run in their test suite.
  - if they have no motivation (far apart in the organization, we are one of many small customers, the vendor is changing direction or gone) -> do not plan on promised features; choose between dropping the dependency (separate ways), following their model (conformist), or insulating ourselves (anticorruption layer).
  - if the dependency is indispensable and their design is workable -> follow their model; if their design is hard to work with -> build our own model and take full responsibility for a likely complex translation layer.
- skip when: The other system is a stable product whose existing interface is adequate and which we will never ask to change [inferred].
- story: At a shipping firm, booking operations and yield analysis reported to different vice presidents. Having seen cooperation problems before, upper management had both teams' project managers report to the same person, which is what made a customer/supplier arrangement workable (pdf p. 317).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 319
- evidence: "Belief in those good intentions leads the downstream team to make plans based on features that will never be available."

### ddd.generic-parts-sourcing
- phase: other
- ask: For each supporting area most businesses need (accounting, org charts, time zones, workflow), should we buy it, copy a published model, outsource it, or build only what we need ourselves? (generic subdomains)
- drives: Build, buy or outsource for each supporting area; how general to make it; who works on it.
- branches:
  - if buying off the shelf -> less code and maintenance handled elsewhere, but time to evaluate it, uncertain quality, possible overengineering, platform dependencies, and it may become a separate model to integrate with. Evans finds it usually not worth the trouble, with successes in elaborate workflow systems that had API hooks and in an error-logging package.
  - if the field has a formal, widely known model (accounting, physics) -> use it, implementing only a self-consistent subset that meets the need.
  - if outsourcing -> frees the core team and forces a clear interface; require unit tests and, better, specify or write automated acceptance tests for the delivered component.
  - if building in-house -> easy integration and nothing extra, but ongoing maintenance and an easily underestimated cost. Build only what the business needs now rather than designing for reuse, and keep industry-specific concepts out of it.
- skip when: The supporting need is trivial for this product; for the insurance case below, Evans says storing local times tagged with their time zone might have been enough (pdf p. 359).
- story: An insurance claims project put a junior developer, and then a senior one, on a fully general time-zone model before requirements were settled or any iteration had been attempted. The code was never used, and simple North America conversions, or no conversion at all, would probably have sufficed (pdf p. 359).
- source: Evans, Domain-Driven Design, ch. 15 "Distillation", pdf p. 356
- evidence: "Off-the-shelf subdomain solutions are worth investigating, but they are usually not worth the trouble."

### ddd.many-consumers-interface
- phase: integration-failure
- ask: How many other systems will need to exchange data with ours, and is there already a standard format for this kind of data? (open host service, published language)
- drives: One open, documented service protocol for all consumers versus a custom translator per consumer; whether to adopt an existing interchange standard; and keeping the interchange format separate from the internal model.
- branches:
  - if integrations are few and one-off -> a translation layer per external system is the cheapest way to keep both models clean.
  - if many systems need access and our system can be described as a coherent set of services -> publish one open protocol and grow it for common needs; give a single team with unusual needs a one-off translator so the shared protocol stays simple.
  - if an industry-standard language exists (Evans cites chemistry's CML) -> evaluate it and use it if at all possible; if none exists, base the interchange language on the core model and publish it to everyone involved.
  - if the internal model itself is used as the interchange format -> it effectively freezes, because others depend on it; keep the published language close to the internal model but separable, so the model can still be refactored.
- skip when: Integration is one-off; Evans says a per-system translation layer then avoids corruption at minimum cost (pdf p. 329).
- story: Evans built a Btrieve storage component for a client by implementing the client's own undocumented persistence abstractions. It worked, but working out the requirements took a lot of effort, the component could not be reused for other migrations, and it entrenched the client's persistence model; emulating the documented subset of DB2 the client actually used would have been better (pdf pp. 330–331).
- source: Evans, Domain-Driven Design, ch. 14 "Maintaining Model Integrity", pdf p. 329
- evidence: "it pays off only when the subsystem's resources can be described as a cohesive set of SERVICES"

### ddd.shared-language
- phase: domain
- ask: Will developers and business experts use the same words, with the same meanings, in conversation, requirements and code? (ubiquitous language)
- drives: The names in the model and code come from the experts' vocabulary, sharpened; requirements and acceptance tests are written in those terms; experts must be available to walk through scenarios with developers; and a change in a term is treated as a change to the model and code.
- branches:
  - if developers and experts each keep their own vocabulary -> a few people who speak both become bottlenecks, translations are inexact, and different uses of the same word go unnoticed, which leads to software that doesn't fit together.
  - if the experts find the model too abstract to follow -> treat that as a defect in the model, not a reason to keep two languages.
  - if requirements are written in the shared terms -> specifications get shorter and less ambiguous, because they no longer have to carry the business knowledge behind the model.
  - if several languages are genuinely needed -> they can split along separate models, but the split must never fall between the domain experts and the developers.
- skip when: The developers are themselves the domain experts (for example, a tool built for developers), so there is no gap to translate across [inferred].
- story: In Evans's cargo-routing dialogs, the developer without a shared model talks about deleting rows from a shipment table and adding a Boolean flag, and the user's real requirement (only reroute when necessary) turns into an awkward table comparison. With named concepts, the same requirement becomes "regenerate the itinerary only when it no longer satisfies the route specification" (pdf pp. 43–45).
- source: Evans, Domain-Driven Design, ch. 2 "Communication and the Use of Language", pdf p. 48
- evidence: "If sophisticated domain experts don't understand the model, there is something wrong with the model."

### ddd.framework-fit
- phase: other
- ask: Will the main technical framework force the business logic into its own shapes, or can we use just the parts that solve our hard technical problems?
- drives: Which framework to adopt and how selectively to apply it; whether business logic stays in plain code; whether a framework may reach into the distinctive part of the system.
- branches:
  - if the framework requires every business object to be one of its heavyweight components (subclassing its classes, fixed method signatures) -> expect performance and development pace to suffer; use it for larger-grained pieces and keep most business logic in plain objects.
  - if it solves hard technical problems while leaving business logic free -> adopt it, using only its most valuable features to keep coupling low and later choices open.
  - if a framework constrains the distinctive part of the system -> back it out of that part, or redraw what counts as distinctive (pdf p. 353).
  - if a framework is designed on the assumption that its users can't design -> Evans expects it to fail and to damage relations between teams (pdf p. 427).
- skip when: Smart UI has been chosen deliberately; there Evans recommends the most automated UI tools available rather than a flexible stack (pdf pp. 79–80).
- story: Early J2EE applications often made every domain object an "entity bean", which slowed both performance and the pace of development; later practice used the framework for larger-grained objects and plain Java objects for most business logic (pdf p. 77).
- source: Evans, Domain-Driven Design, ch. 4 "Isolating the Domain", pdf p. 77
- evidence: "A lot of the downside of frameworks can be avoided by applying them selectively to solve difficult problems"

### ddd.upfront-structure
- phase: other
- ask: Should an overall structure for the business logic be fixed before building, or allowed to emerge and change as the team learns? (evolving order, large-scale structure)
- drives: Whether to impose a system-wide organizing scheme up front; who holds that design authority; how any architecture group works with the application teams.
- branches:
  - if the team is reasonably small and the model not too complicated -> well-named modules, some separation of core from supporting parts, and informal coordination are enough; no system-wide structure is needed.
  - if a structure is imposed up front -> expect it to be costly: developers either bend the application to fit it or work around it until there is no structure at all. Evans prefers a minimal structure, chosen from actual experience, allowed to evolve or be replaced, with exceptions flagged.
  - if a separate architecture group sets the strategy -> it has to be hands-on and take feedback from application developers, must not pull all the best designers off application teams, and needs people with domain knowledge.
- skip when: A reasonably small team with a model that is not too complicated (pdf p. 385).
- story: On a satellite-communications simulator, the design grew into many modules and the leads could no longer see how they fit together. Only after building did they settle on a layered structure for the whole design, and they refined the layers as they refactored the code to fit them (pdf pp. 383–384).
- source: Evans, Domain-Driven Design, ch. 16 "Large-Scale Structure", pdf p. 386
- evidence: "An up-front imposition of a large-scale structure is likely to be costly."

### ddd.modelers-write-code
- phase: working
- ask: Will the people who design the domain model also write code, and will the people who write code take part in modeling with the domain experts? (hands-on modelers, model-driven design)
- drives: Team roles; whether analysts or architects hand designs over to coders; whether the code and the model stay one thing.
- branches:
  - if modeling and coding are split between different people -> Evans says this does not work: part of the code is the model's expression, so changing that code changes the model, and the design's quality depends on many small implementation decisions (pdf p. 69).
  - if someone contributes to the model -> they spend some time touching the code; anyone who changes code learns to express the model in it, and every developer has some contact with domain experts (pdf p. 69).
  - if the project is large -> it still needs technical leaders who coordinate high-level design and the hardest decisions; Part IV covers that role (pdf p. 69; see ddd.upfront-structure).
  - if the code cannot follow the model literally -> revise the model until it can be implemented naturally; demand one model that serves both understanding the domain and writing the code (pdf p. 60).
- skip when: [inferred] A one- or two-person team where the same people already do both.
- source: Evans, Domain-Driven Design, ch. 3 "Binding Model and Implementation", pdf p. 69 (also pdf p. 60)
- evidence: "The sharp separation of modeling and programming doesn't work"

### ddd.same-thing-over-time
- phase: data
- ask: For each main kind of thing in the system, is it the same thing over time even as its details change (a customer, an order, a bank transaction), or is it fully described by its values, so any copy with the same values will do (an amount of money, an address, a colour)? (entities vs value objects)
- drives: Which records get a stable ID and a lifecycle; where that ID comes from and how it stays unique; which things are immutable values that can be copied and shared freely; how matching by attributes is handled.
- branches:
  - if the thing is distinguished by identity -> make identity central to its definition, keep that definition focused on lifecycle and identity, and define an operation that gives a unique result for each one. The ID may come from outside (a transaction number) or be generated by the system, but it must match what the business means by "the same" (pdf p. 93).
  - if a requirement asks to match records by their attributes (find the customer by name and address) -> watch it: that is where two records may or may not be the same real thing, and the model has to say which (pdf p. 93).
  - if the thing only describes something -> do not give it an identity. Evans: tracking IDs on everything adds analysis work, rules out performance optimizations, and muddles the model by making all objects look alike (pdf p. 97).
  - if it is a value -> treat it as immutable; an operation produces a new value instead of changing the old one (pdf p. 227).
- skip when: [inferred] A thin data-entry app where every record is a table row with an ID and there is little business logic (see ddd.smart-ui-or-domain-layer).
- story: In a paint-store program, a can of Paint is an entity with an ongoing history, so mixing changes it. Its pigment colour is a value: a given shade of yellow is always exactly that, so mixing produces a new colour object rather than changing the old one (pdf p. 227).
- source: Evans, Domain-Driven Design, ch. 5 "A Model Expressed in Software", pdf p. 93 (also pdf pp. 97, 227)
- evidence: "The model must define what it means to be the same thing."

### ddd.business-activity-or-plumbing
- phase: domain
- ask: Which operations are business activities that belong to no single thing (transfer money between two accounts), and which are technical plumbing (send an email, write a file)? (domain, application and infrastructure services)
- drives: Where each operation lives (business layer, application layer, infrastructure); how it is named; whether behaviour stays with the business objects or drains into "service" classes.
- branches:
  - if a significant business process is not a natural job of any one entity or value -> declare it as a standalone, stateless operation named in the business's own words, taking and returning business objects (pdf p. 105).
  - if the operation is technical (notification by email, a message queue) -> it is an infrastructure service; the business and application services call it (pdf p. 105).
  - if most behaviour is ending up in services -> warning sign. Services should not strip the entities and values of all their behaviour (pdf p. 104).
- skip when: [inferred] Little business logic beyond storing and showing data.
- story: Evans's example: a bank application emails a customer when an account balance falls below a threshold. The interface to the email system, and to any other way of notifying, is an infrastructure service, separate from the business and application services that use it (pdf p. 105).
- source: Evans, Domain-Driven Design, ch. 5 "A Model Expressed in Software", pdf p. 104 (also pdf p. 105)
- evidence: "SERVICES should be used judiciously and not allowed to strip the ENTITIES and VALUE OBJECTS of all their behavior."

### ddd.modules-by-concept
- phase: boundaries
- ask: Will the code be split into modules by business concept (customers, shipping, billing) or by technical kind (controllers, models, utilities), and will the module names mean something to the business people? (modules)
- drives: Folder and package structure; coupling between modules; module names entering the shared vocabulary.
- branches:
  - if each module holds a cohesive set of business concepts -> low coupling often follows, and module names become words the team and experts share (pdf p. 108).
  - if concept-based modules are still tightly coupled -> change the model to pull the concepts apart, or look for an overlooked concept that would bring the elements together in one module (pdf p. 108).
  - technical measures of coupling still apply; conceptual and technical decoupling are two levels of the same issue and both are needed (pdf p. 108).
- skip when: [inferred] A codebase small enough for one module.
- story: Evans's illustration: you say to a business expert, "Now let's talk about the 'customer' module," and the context for the conversation is set (pdf p. 108).
- source: Evans, Domain-Driven Design, ch. 5 "A Model Expressed in Software", pdf p. 108
- evidence: "Choose MODULES that tell the story of the system and contain a cohesive set of concepts."

### ddd.stored-data-breaks-rules
- phase: data
- ask: When the system loads a record saved earlier, what happens if it breaks a rule the code now enforces, because it was written before the rule existed or by some other system? (reconstituting stored objects)
- drives: Loading code kept separate from creation code; ID handling on load; a repair strategy for invalid stored data; migration planning whenever rules change.
- branches:
  - if a new object is being created and a rule is not met -> refuse to create it (pdf p. 133).
  - if an existing stored object breaks a rule -> you can ignore neither the fact that it exists nor the violation. There has to be a repair strategy, and loading may need to be more forgiving than creation (pdf p. 133).
  - if loading an entity -> never assign it a new ID; the stored ID is part of the input, or continuity with the earlier object is lost (pdf p. 133).
- skip when: [inferred] The rules never change after launch and only this system writes the data.
- story: The same problem comes back in configurable systems: when a user changes a configured rule, objects already stored under the old rule still have to be dealt with (pdf p. 406; see ddd.user-configurable-rules).
- source: Evans, Domain-Driven Design, ch. 6 "The Life Cycle of a Domain Object", pdf p. 133
- evidence: "If an object already exists somewhere in the system (such as in the database), this fact cannot be ignored."

### ddd.direct-lookup-roots
- phase: data
- ask: Which things will the code need to look up directly (an order by its number, all overdue invoices), and which are only ever reached through something else (an order's lines, through the order)? (repositories)
- drives: Which lookup and storage interfaces exist; whether storage and query details leak into business code; how many paths can bypass a cluster's consistency rules.
- branches:
  - if a kind of object needs direct access -> give it one collection-like interface (add, remove, find by criteria) that returns fully built objects and hides the storage and query technology (pdf p. 138).
  - if the object lives inside a cluster governed by another object (an aggregate) -> no direct lookup; reach it through the cluster's root (pdf p. 138; see ddd.consistency-boundaries).
- skip when: [inferred] A thin data-entry app with no business clusters to protect (see ddd.smart-ui-or-domain-layer).
- source: Evans, Domain-Driven Design, ch. 6 "The Life Cycle of a Domain Object", pdf p. 138
- evidence: "Provide REPOSITORIES only for AGGREGATE roots that actually need direct access."

### ddd.database-role
- phase: data
- ask: Is the database only this application's store, or does it also serve other software or other purposes (reports, systems that read the tables directly)? (designing objects for relational databases)
- drives: How closely the tables mirror the code's model; whether table and class names match; how hard it will be to change the model later; whether schema and model are kept apart on purpose.
- branches:
  - if the database is only this application's store -> keep the mapping simple and visible: a table row holds an object (perhaps with its cluster), a foreign key is a reference to another entity, and names match meticulously. Accept some loss of richness in the model, and some schema compromises such as selective denormalization (pdf pp. 144–145).
  - if other software uses the database without using your objects, or the schema must stay stable while behaviour changes quickly -> a schema quite distinct from the model can be right, if chosen consciously (pdf p. 145).
  - if schema and model drift apart without anyone deciding it -> transparency is lost quickly. Evans says the separation is often taken unintentionally, when the team fails to keep the database current with the model (pdf p. 145).
- skip when: [inferred] No relational database, or a document store that keeps each cluster as one record, where the mapping question mostly disappears.
- story: Relational schemas have not been refactored the way object code has, and data migrations discourage frequent change, so a model that keeps changing pulls against a schema that does not (pdf p. 145).
- source: Evans, Domain-Driven Design, ch. 6 "The Life Cycle of a Domain Object", pdf p. 144 (also pdf p. 145)
- evidence: "don't let the data model and the object model diverge far, regardless of the powers of the mapping tools"

### ddd.domain-literature
- phase: domain
- ask: Does this business area have an established body of knowledge (accounting, logistics, insurance) with textbooks we could start the model from, instead of inventing our own concepts? (read the book; digging out concepts)
- drives: Where the starting concepts and vocabulary come from; how much domain-expert time the project needs; where to look when the design starts getting awkward.
- branches:
  - if a standard text exists -> start from its coherent, deeply considered view, then work with your own experts to pick out the part relevant to your problem (pdf p. 199).
  - if the domain experts have little time for the project -> the literature can stand in for brainstorming with them (pdf p. 199).
  - if users keep talking about something (an item on a report) that has no object in the design -> it probably names an important concept (pdf p. 190).
  - if one part of the design gets more complicated with every new requirement -> dig there for a missing concept, using the domain expert as a check on your ideas if they do not offer their own (pdf p. 194).
- skip when: [inferred] A domain with no established practice to draw on, or a thin data-entry app.
- story: An investment-tracking app's interest calculator was getting unwieldy, and the domain expert had other priorities. The developer bought an introductory accounting book, skimmed it, and found a whole system of well-defined concepts; accrual-basis accounting was the one that fired her thinking (pdf p. 199).
- source: Evans, Domain-Driven Design, ch. 9 "Making Implicit Concepts Explicit", pdf p. 199 (also pdf pp. 190, 194)
- evidence: "In many fields, you can find books that explain the fundamental concepts and conventional wisdom."

### ddd.rule-as-object
- phase: domain
- ask: Is there a business rule (is this invoice overdue, is this input valid for this account) that several places must apply the same way, when checking one item, selecting records or building something that passes it, and should it live in one place so the copies cannot drift apart? (specification)
- drives: Whether the rule is one named object in the business layer or is copied across queries, screen checks and object methods; where the rule gets its policy data from.
- branches:
  - if a rule is a truth test on an object -> pull it out into its own predicate-like value object that states what the rule means and can test any object (pdf p. 205).
  - if rules are complex -> combine simple specifications with logical operators, as predicates are combined (pdf p. 205).
  - if the rule needs data from elsewhere (the customer's account, a corporate policy database) -> have a factory configure the specification, instead of giving the object being checked direct access to those sources (pdf p. 206).
- skip when: [inferred] The rule is used in exactly one place and is unlikely to change.
- story: A delinquent-invoice rule was pulled out into a specification that can evaluate any Invoice. The Invoice stays focused on its basic job, a request for payment, instead of being coupled to account and policy data (pdf pp. 205–206).
- source: Evans, Domain-Driven Design, ch. 9 "Making Implicit Concepts Explicit", pdf p. 206 (also pdf p. 205)
- evidence: "The SPECIFICATION keeps the rule in the domain layer."

### ddd.layers-by-rate-of-change
- phase: boundaries
- ask: Do some parts of the business change at different rates, or for different reasons, than others, for example the resources we have versus what we are doing with them today? (responsibility layers)
- drives: A system-wide layering of the business logic by responsibility; which way dependencies point; where new rules and features land.
- branches:
  - if the domain has natural strata -> cast them as broad responsibilities in layers, where a layer may use any layer below it (relaxed layering), and refactor so each object, cluster and module fits inside one layer (pdf p. 391).
  - choose layers that tell the business's story: upper-layer concepts make sense against the lower ones, lower ones stand alone, and things with different rates or sources of change sit in different layers. Evans calls this less a technical decision than a business modeling decision (pdf p. 398).
  - if the business exploits large fixed assets (factories, cargo ships) -> a "Potential" layer (what could we do?) and an "Operations" layer often appear (pdf pp. 398–399).
  - if the structure forces many awkward design choices -> re-evaluate it, modify it, or discard it (pdf p. 398; see ddd.upfront-structure).
- skip when: As for ddd.upfront-structure: a reasonably small team with a model that is not too complicated (pdf p. 385).
- story: The satellite-communications simulator that opens ch. 16 ended up layering its responsibilities, and Evans has seen the same done well in manufacturing control and financial management (pdf p. 391).
- source: Evans, Domain-Driven Design, ch. 16 "Large-Scale Structure", pdf p. 391 (also pdf pp. 398–399)
- evidence: "Look at the conceptual dependencies in your model and the varying rates and sources of change"

### ddd.user-configurable-rules
- phase: domain
- ask: Will users or administrators need to change business rules or types themselves while the system runs (new product types, approval rules, pay schemes), without a code release? (knowledge level)
- drives: Whether to split the model into a configurable "rules" level and a concrete "operations" level; who does the configuring; how existing data is handled when configuration changes.
- branches:
  - if customization at specific points is crucial and would otherwise distort the design -> build a separate set of objects that describes and constrains the basic model, and let users or a superuser edit that level (pdf p. 406).
  - if the configurable level grows complex -> behaviour becomes hard to understand for developers and users alike; the people configuring it need a programmer's skills, at a meta level, and their mistakes make the application behave incorrectly (pdf p. 406).
  - if a configured structure changes -> objects created under the old configuration still have to be dealt with; data migration does not go away (pdf p. 406; see ddd.stored-data-breaks-rules).
  - in every case -> the design has to hold up under any configuration a user might make in future, not only the scenarios seen in development (pdf p. 406).
- skip when: Evans says to use it sparingly, only at the points where customization is crucial (pdf p. 406).
- story: Evans works this through on an employee payroll and pension system (from pdf p. 407).
- source: Evans, Domain-Driven Design, ch. 16 "Large-Scale Structure", pdf p. 406
- evidence: "The users (or superuser) who configure it will end up needing the skills of a programmer"

### ddd.plugin-framework-timing
- phase: boundaries
- ask: Will many teams or vendors need to supply interchangeable parts that plug into a shared core (machine drivers, payment providers, content types), and do we already understand the domain well enough to fix that core's interfaces? (pluggable component framework)
- drives: Whether to build an abstract core of interfaces with substitutable implementations; when to build it; whether a technical plug-in framework is needed at all.
- branches:
  - if interchangeable components from many sources must work together -> distill an abstract core of interfaces and interactions; any implementation can be swapped in, and any application can use the components as long as it goes strictly through those interfaces (pdf p. 409).
  - if the project is young -> not yet. Evans: it should not be the first large-scale structure applied, nor the second; the most successful ones came after several specialized applications had been fully developed (pdf p. 410).
  - if you are reaching for a technical plug-in framework -> it is needed only when it solves an essential technical problem such as distribution or sharing a component between applications; the pattern itself works inside a single program (pdf p. 409).
- skip when: Early in a project, before several specialized applications exist (pdf p. 410).
- story: Chip factories run hundreds of machines from dozens of vendors. An industry consortium, SEMATECH, built the CIM Framework, which defines abstract interfaces for the basic concepts of factory tracking software. Evans calls the record of such frameworks a mixed story and names the maturity of understanding needed as the biggest obstacle (pdf p. 410).
- source: Evans, Domain-Driven Design, ch. 16 "Large-Scale Structure", pdf p. 410 (also pdf p. 409)
- evidence: "A PLUGGABLE COMPONENT FRAMEWORK should not be the first large-scale structure applied on a project, nor the second."
