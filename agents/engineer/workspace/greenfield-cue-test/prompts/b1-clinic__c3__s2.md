# Task

Someone has described a new software project they want to build (below). They want your recommendation on how to build it. They are not available for follow-up questions right now, so wherever you would normally ask, state your assumption or list it as an open question, and keep going.

Give your design recommendation: how you would build it and why, and what they should decide or watch out for. Keep your answer under 1,000 words.

## Design questions to work through

Before answering, work through the design questions below. Use them as a guide for your own thinking; you don't need to address every one in your answer. Reference cards with more detail on each question follow the list.

# Design questions

Answer the first group first; it decides how much of the rest applies. For a small, low-stakes or short-lived system, most later questions should be answered "not needed yet", and the design should stay small: one program, one database, one machine made bigger as needed.

## Scale and stakes
- How many users at launch and in a year, and could one machine carry that?
- Roughly how many requests at peak, reads per write, and how much stored data?
- How much downtime can the business accept, and what would an hour cost?
- How many teams will build and change this at once?
- Is this mostly data-entry screens, or are the business rules complex?

## The domain
- Which part of the business is the reason to build custom software at all?
- Does each business word mean the same to every user group and to developers?
- Which rules would hold even without software, and which are today's changeable policy?
- Which rules must never break, even briefly, and which can be fixed afterwards?

## What "working" means
- Which few things must users always be able to do, and how fast?
- How old can the data a user sees get before it counts as broken?
- Under overload or a failed dependency, which features must keep working, and which go first?
- How will you see, from outside, that each key feature works in production?

## Data
- Is the data mostly records linked to each other, or self-contained items loaded whole?
- Will the same data live in several places, and which copy is official?
- How much saved data could you afford to lose, and how would you recover it?
- What keeps piling up while the system runs, and what removes or limits it?

## Boundaries
- Can it all start as one program, or must some part run or ship separately now?
- If a requirement or the way people reach the system changed, how much would change?
- Which early choices might need reversing later, and at what cost?
- Does the caller need the answer now, or can the work finish later?

## Integrations and failure
- When a call to another system hangs or fails, what happens, and is retrying safe?
- Which services can't you work without, and are they as reliable as your own promise?
- When far more traffic arrives than planned, what gets turned away, and how?
- Do you adopt an outside system's view of the business, or translate at the edge?

## Security
- Who would gain from attacking this system, and what would they want?
- Must the system keep sensitive or personal data at all, and for how long?
- Which data and actions would do most harm if someone with access misused them?
- If one part is broken into or fails, how much else goes with it?
- Where will login and permission checks live, and what if a check cannot run?

## The first slice
- What is the thinnest real feature you can build, deploy and test end to end?
- Is the first version to be kept and grown, or learned from and thrown away?
- Is this replacing an existing system, all at once or one function at a time?
- Will the first release have automated build, deploy and rollback, with configuration versioned?
- Will tests check features through the real entry points, or through a test-only one?

## Reference cards

# Design question cards

## Scale and stakes

### Users and one machine
- ask: How many users at launch and in a year, and could one machine carry that?
- drives: One server and database made bigger as needed, or a design for adding machines.
- branches:
  - if traffic is low and will stay modest -> one server, scaled up; it is simple (Xu) and avoids partial failures (Kleppmann).
  - if the data outgrows the biggest database server -> split the rows across databases by an evenly spreading key, such as user ID. The bar is high: Stack Overflow served 10 million monthly visitors from one master database in 2013.
  - if there will be more than one web server -> keep sign-in sessions in a shared store.
- skip when: Rarely; it decides how many other cards apply. If small and staying small, stop here [inferred].
- story: If three celebrities' data lands in one split, a social app's reads overwhelm that database.
- sources: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18
- from: sdi.scale-and-growth, ddia.one-machine-or-many, sdi.outgrow-one-database, sdi.where-session-lives

### Peak load and size
- ask: Roughly how many requests at peak, reads per write, and how much stored data?
- drives: Whether the design fits, what runs out first, and whether work happens when data is written or read.
- branches:
  - if users, daily actions, item size and retention are known -> multiply through. Xu's made-up example reaches about 7,000 posts a second at peak.
  - if the sum hits a limit -> it names the bottleneck. In Beyer et al.'s example, 500,000 queries a second need about 2,500 disks for writes alone.
  - if reads far outnumber writes -> add read-only database copies and a cache, or prepare each reader's view when data is written.
  - if the inputs are uncertain -> round hard, write assumptions down, and ask whoever built something similar.
- skip when: A plainly small product [inferred]; Kleppmann says early products should iterate on features, not scale for hypothetical load.
- story: Twitter's precomputed timelines turned one tweet to 30 million followers into 30 million writes.
- sources: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18
- from: sdi.peak-load-and-storage, sre.concrete-sizing, pragprog.rough-numbers-first, ddia.load-shape, sdi.read-write-ratio

### Downtime
- ask: How much downtime can the business accept, and what would an hour cost?
- drives: The availability target, and so how much redundancy to build. 99.9% allows about 8.77 hours down a year.
- branches:
  - if sponsors ask for "100%" -> turn it into money and a number below 100: each extra nine costs about ten times more (Nygard), and 100% means never changing the service (Beyer et al.).
  - if downtime is expensive -> extra nines can pay. In Nygard's example, 98% to 99.99% costs about $98,700 over five years and avoids about $1.29 million.
  - if a modest target will do (The Home Depot: 99.5% for an MVP) -> one server, if an outage when it fails is acceptable; if not, add servers and a standby database.
  - if it must survive losing a whole data center -> several sites with data copied between them; keeping sites a few hundred km apart in agreement costs about 25 ms per write.
- skip when: Prototypes and internal tools where an hour out is only an inconvenience [inferred].
- story: In Beyer et al.'s example, frequent bad releases cost more error allowance than rare server failures, so fixing releases was worth more.
- sources: Xu, System Design Interview, ch. 1 pdf pp. 9–10, 12–13, 16, 22–24; ch. 2 pdf p. 38; Nygard, Release It!, ch. 13 pp. 229–230; Beyer et al., SRE Workbook, ch. 2 pp. 19–20, 37–38; ch. 3 p. 59; ch. 12 pp. 257–258
- from: sdi.downtime-budget, releaseit.downtime-cost-vs-nines, sre.reliability-target-number, sdi.lose-a-data-center, sre.site-loss

### Teams
- ask: How many teams will build and change this at once?
- drives: How much component structure to build in, and where team and system boundaries fall.
- branches:
  - if one small team (about five developers for Martin, under ten people for Evans) -> one program and one shared model work.
  - if several teams -> well-isolated parts with stable interfaces, about one team each. Rare skill can justify a team of its own (Hunter).
  - if teams can change their part without waiting on others -> Forsgren et al. found this the largest contributor to continuous delivery; shape teams to fit the architecture you want.
  - if many people will build it -> let a few own what users see and can do, and the rest build to it (Brooks).
- skip when: One small team for the system's whole life [inferred].
- story: On OS/360, Brooks let 150 implementers write the external specification; it was three months late anyway, lower in quality, and added an estimated year of debugging.
- sources: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50
- from: cleanarch.team-count, ddd.how-many-models, microservices.granularity-by-teams, accelerate.team-changes-alone, mmm.few-minds-own-the-concepts

### Screens or rules
- ask: Is this mostly data-entry screens, or are the business rules complex?
- drives: Rules in each screen over a shared database, or in their own designed layer.
- branches:
  - if it is simple entry and display with few rules, and nobody is an experienced modeller -> logic in small, separate screens over a relational database, using the most automated tools; expect duplicated rules and no way out but replacement.
  - if the rules are complex -> give the business logic its own layer from the first iteration, or it usually stays stuck in the screens.
  - if the team is small and the model simple -> well-named modules are enough; let a minimal overall structure emerge rather than imposing one.
- skip when: Evans allows no exemption, because logic tied to screens cannot be moved out later.
- story: In Evans's scenario, an inexperienced team uses model-driven design on a simple, short project and is cancelled before delivering.
- sources: Evans, Domain-Driven Design, ch. 4 pdf pp. 79–80; ch. 16 pdf pp. 385–386
- from: ddd.smart-ui-or-domain-layer, ddd.upfront-structure

## The domain

### Core
- ask: Which part of the business is the reason to build custom software at all?
- drives: Where design effort and the best developers go, and what is bought or kept generic.
- branches:
  - if a part is distinctive and central -> keep it small and separate, built by strong in-house developers; Forsgren et al. found low performers more often relied on other companies' custom software.
  - if nobody can describe that part's value in about a page -> the core has not been found yet.
  - if most businesses need it (accounting, time zones) -> keep the core developers off it; buy it, follow a published model, or build only today's need.
- skip when: Nothing in the product is special; Evans then suggests buying.
- story: On a loan system, strong developers built database plumbing while a novice tangled the mission-critical loan module.
- sources: Evans, Domain-Driven Design, ch. 15 pdf pp. 351, 353, 356; Forsgren et al., Accelerate, ch. 5 pdf pp. 87–88
- from: ddd.core-domain, accelerate.core-built-in-house, ddd.generic-parts-sourcing

### Words
- ask: Does each business word mean the same to every user group and to developers?
- drives: Names in code come from one shared glossary; groups using a word differently get separate models.
- branches:
  - if developers and experts keep separate vocabularies -> translators become bottlenecks and the software stops fitting together; Hunt & Thomas judge such projects very hard to succeed.
  - if two groups attach different rules to one word (billing and bill-paying both say "charge") -> each gets its own model, translated where they meet.
  - if the experts find the model too abstract -> the model is wrong; do not keep two languages.
- skip when: The developers are the experts and the only users [inferred].
- story: An invoicing team reused another team's Charge object; days later the bill-payment module's tax report crashed.
- sources: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210
- from: ddd.shared-language, pragprog.one-word-one-meaning, ddd.one-meaning-per-term

### Kinds of rule
- ask: Which rules would hold even without software, and which are today's changeable policy?
- drives: What goes in the protected core, what in the automated flow, and what becomes editable data.
- branches:
  - if a rule would exist on paper too (a bank's interest on a loan) -> keep it with its data in a core that knows nothing of screens, databases or frameworks.
  - if it exists only inside the automated flow (no estimate until the credit score is confirmed) -> it is application logic that changes with the process.
  - if a rule is today's policy ("only supervisors and HR may see this record") -> build for the lasting need ("authorised users") and keep the policy as data.
- skip when: The system has few rules of its own [inferred].
- story: The year-2000 problem came from copying two-digit years throughout systems instead of keeping one date abstraction.
- sources: Martin, Clean Architecture, ch. 20 pdf pp. 186–189; Hunt & Thomas, Pragmatic Programmer, ch. 7 pp. 203, 208–209
- from: cleanarch.rules-without-software, pragprog.need-versus-policy, pragprog.abstract-the-convention

### Never broken
- ask: Which rules must never break, even briefly, and which can be fixed afterwards?
- drives: What is saved and locked together, the database's isolation level, and which rules are checked later.
- branches:
  - if a rule ties a small group together (an order's lines must stay within its approval limit) -> save and lock the group as one unit.
  - if a rule spans such units, or an apology is affordable (back-order oversold stock) -> accept the write and check afterwards. Kleppmann: the apology's cost is a business decision.
  - if an action checks something and then writes (one doctor stays on call) -> use a unique constraint, lock the rows checked, or serializable isolation; many databases default to weaker isolation that misses this.
  - if a step cannot be undone (paying out cash) -> check before that step.
- skip when: Every action touches one record; Kleppmann says transactions may then be unnecessary.
- story: Two on-call doctors go off call at once; each transaction sees two on call, and nobody is left.
- sources: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527
- from: ddd.consistency-boundaries, ddia.prevent-or-apologize, ddia.multi-record-changes, ddia.check-then-write-race

## What "working" means

### Must-do actions
- ask: Which few things must users always be able to do, and how fast?
- drives: Which flows are designed first, which get the strictest targets, and what is left out.
- branches:
  - if the core actions are separable (publish a post; read my feed) -> design each as its own flow, pinning down details that change storage.
  - if requirements come only from managers -> watch the users do the job, and write down why they do things.
  - if a feature is not among the critical few, or does not fit the product's basic concepts -> leave it for later, or out.
  - if the product has many features -> start with its most common need; Evernote's first target was reaching the service and syncing.
  - if one request waits on many backend calls -> it is as slow as the slowest; set targets at high percentiles measured at the client, as Amazon does at 99.9%.
- skip when: A single-operation service [inferred]. A batch job cares about throughput, not response time.
- story: Amazon has observed that 100 ms of extra response time cuts sales by 1%.
- sources: Xu, System Design Interview, ch. 3 pdf pp. 43–44, 50; Beyer et al., SRE Workbook, ch. 2 p. 39; ch. 3 p. 45; Hunt & Thomas, Pragmatic Programmer, ch. 7 pp. 203–204; Brooks, Mythical Man-Month, ch. 4 p. 46; Kleppmann, Data-Intensive Applications, ch. 1 pp. 14–15
- from: sdi.must-work-actions, sre.critical-user-tasks, pragprog.watch-the-real-work, mmm.leave-out-misfit-features, ddia.response-time-target

### Staleness
- ask: How old can the data a user sees get before it counts as broken?
- drives: Cache expiry, which reads may use lagging copies, and batch or continuous processing.
- branches:
  - if users must see their own changes -> read what they can edit from the up-to-date copy, or send all their reads there for a minute after they write.
  - if hours are fine -> periodic batch jobs. If minutes (AdWords click data under 5 minutes old) -> batches miss matches that straddle two batches, so process continuously.
  - if a cache and the database must agree -> expect drift, because updating both is not one transaction.
  - if a background job lacks input or may produce bad output -> let it wait; Beyer et al. find stale data almost always better than wrong data.
- skip when: Nothing is copied, cached or computed in the background [inferred].
- story: A user posts a comment, reloads, hits a lagging copy, and thinks the comment was lost.
- sources: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16
- from: sre.data-age-limit, ddia.stale-reads, sdi.how-stale, sre.late-vs-wrong-data

### Degrade in order
- ask: Under overload or a failed dependency, which features must keep working, and which go first?
- drives: Reduced modes decided in advance, per-feature fallbacks, request priority labels, and reserved capacity.
- branches:
  - if the order is decided in advance -> the system gives way at chosen points (Gmail's plain HTML mode, Blogger going read-only), not wherever it is weakest.
  - if a feature can carry on without a dependency (orders without a stock check) -> design that fallback; if not, fail at once and stop calling the dependency for a while.
  - if some requests or customers matter more -> label them by class from the start, each with its own target (premium 99.99%, free 99.9%).
  - if one caller could swamp a shared part -> give critical callers their own servers or pools.
- skip when: Requests all worth the same [inferred]. Adkins et al. let small organisations automate load shedding later.
- story: An Amazon $100 Xbox offer sold out in five minutes, and nothing else sold meanwhile as millions reloaded the page.
- sources: Adkins et al., Secure and Reliable Systems, ch. 8 pp. 151–152, 180; Nygard, Release It!, ch. 5 pp. 115–119, 121–122, 131; also p. 88; Beyer et al., SRE Workbook, ch. 2 pp. 39–40
- from: bsrs.degrade-order, releaseit.business-rules-when-dependency-down, sre.request-classes, releaseit.protect-critical-callers

### Seeing it work
- ask: How will you see, from outside, that each key feature works in production?
- drives: Availability defined per feature, and what is measured from the first release.
- branches:
  - if "up" is checked only from inside (process running, log scraping) -> a hung system still looks healthy; run fake user transactions against each feature from outside.
  - if measured only at your own servers -> cheapest, but blind to requests that never arrive.
  - if choosing measures -> for requests, successes and two latency limits; for record processing, freshness, correctness and coverage; for storage, durability of what users read.
  - if traffic is tiny (10 requests an hour) -> one failure is a 10% error rate; add synthetic traffic or lower the target.
- books differ: Beyer et al. start a first version with existing server logs and move closer to users later; Nygard counts log scraping among inside checks that miss a hung system.
- skip when: Xu: on a small site, logs and metrics are good practice, not a necessity.
- story: An airline's monitoring showed flight search healthy because its status page ran on idle threads while real work hung.
- sources: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26
- from: releaseit.define-working-per-feature, sre.where-success-measured, sre.component-kind-measures, sre.low-traffic, sdi.health-numbers

## Data

### Data shape
- ask: Is the data mostly records linked to each other, or self-contained items loaded whole?
- drives: The data model, and so the kind of database.
- branches:
  - if records relate to each other, especially many-to-many -> relational, which Xu calls the best option for most developers. A document store pushes joins into application code.
  - if each record is a tree loaded whole (a résumé), or is stored and fetched whole as JSON -> a document store fits; keep documents small.
  - if almost anything can link to anything -> a graph model.
  - if super-low latency or a massive volume is needed -> Xu says non-relational may fit.
- skip when: None of Xu's non-relational conditions holds, so relational stands [inferred].
- story: Kleppmann's résumé grows from plain text into many-to-many links once company pages and recommendations are added.
- sources: Xu, System Design Interview, ch. 1 pdf p. 8; Kleppmann, Data-Intensive Applications, ch. 2 pp. 34–35, 38–39, 41
- from: sdi.relational-or-not, ddia.data-relationships

### Copies and the official record
- ask: Will the same data live in several places, and which copy is official?
- drives: The official store, how other copies follow it, whether it is an event log, and how conflicts are settled.
- branches:
  - if application code writes to each store itself -> concurrent updates can silently leave them permanently different; feed the copies the official store's changes in order instead.
  - if you need the history (money, audit), or a bad deploy might write bad data -> keep an append-only log of events and fix mistakes with new entries.
  - if people make changes offline or in several regions at once -> conflicts surface later; "latest timestamp wins" silently loses writes.
- skip when: One database with no cache, index or warehouse copy [inferred].
- story: Amazon's shopping cart once settled conflicts by keeping additions but not removals, so removed items reappeared.
- sources: Kleppmann, Data-Intensive Applications, ch. 11 pp. 452–454, 457–463; ch. 5 pp. 168–174
- from: ddia.source-of-truth, ddia.history-or-current-state, ddia.offline-or-multi-region-writes

### Data loss
- ask: How much saved data could you afford to lose, and how would you recover it?
- drives: Whether writes wait for a second machine, how failover happens, and how backups are protected and restored.
- branches:
  - if no confirmed change may be lost -> make one copy confirm each write; writes stall while it is down.
  - if a small loss is tolerable -> copy in the background, knowing that promoting a lagging copy discards writes.
  - if backups are not integrity-checked on restore -> an insider can alter one and then force a restore from it.
  - if data can only be restored whole -> recovering 0.01% means reading the other 99.99%.
- skip when: Data that can be rebuilt from elsewhere, such as a cache [inferred].
- story: GitHub promoted a stale MySQL replica that reissued used keys; the keys were also in Redis, and private data reached the wrong users.
- sources: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209
- from: ddia.lose-recent-writes, bsrs.restore-from-loss

### Things that pile up
- ask: What keeps piling up while the system runs, and what removes or limits it?
- drives: Purge jobs, retention rules, session limits, and a cap on every list read.
- branches:
  - if records accumulate -> the application must purge them, planned for the first release. Reports go to a separate store, never the live database.
  - if a record can collect any number of related records (orders, audit trails) -> cap every read, and test with production-sized data.
  - if the server keeps state for each visitor -> keep it small and disposable, time it out about one standard deviation past the average gap between clicks, and throttle cookie-less bots.
- skip when: Nothing accumulates between deployments [inferred].
- story: A message table meant for 1,000 rows held ten million, and over 100 servers ran out of memory reading it.
- sources: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198
- from: releaseit.what-piles-up, releaseit.cap-every-list, releaseit.per-visitor-server-state

## Boundaries

### One program or many
- ask: Can it all start as one program, or must some part run or ship separately now?
- drives: Separation in code only, as separate deployables, or as network services, and along which lines.
- branches:
  - if nothing needs separating yet -> keep components separate in the source code but ship one program; Martin says this may last the project's whole life.
  - if some parts need far more throughput, or teams block each other -> promote only those, to separate deployables, then services.
  - if services must still be deployed together -> there is no delivery gain (Forsgren et al.); check that each part can ship alone.
  - if splitting -> Hunter gives each stored thing and each central action its own service, describable in one sentence without "and".
  - if the parts are steps of one workflow -> a feature that changes every step forces coordinated releases of all of them.
- books differ: Martin starts with one program and grows services only where needed; Hunter says neither approach is better in itself; Forsgren et al. say only independent deployment matters. Martin's default fits one server; Hunter's trade-offs fit several teams needing separate releases.
- skip when: One server carries the load comfortably (Martin) and one small team needs no separate releases [inferred].
- story: Company P's server-farm design made one new field touch three executables and eight message handlers; P never sold a system needing more than one server.
- sources: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90
- from: cleanarch.separate-running-pieces, microservices.one-program-or-many, accelerate.release-independently, microservices.split-by-nouns-and-verbs, cleanarch.cross-cutting-features

### Change stays local
- ask: If a requirement or the way people reach the system changed, how much would change?
- drives: Where module and layer lines go, what data crosses them, and what enforces them.
- branches:
  - if a new way in is plausible (a phone app, voice, an API) -> each use case takes and returns plain data that knows nothing of HTML, HTTP or database rows.
  - if the design leans on something outside your control (a phone number as customer ID) -> remove that dependence.
  - if the side effects of a change are hidden -> each fix has a 20–50% chance of a new defect (Brooks); keep interfaces between modules few and precise.
  - if the layers rely on discipline alone -> they wear away near deadlines; one public interface per component lets the compiler refuse shortcuts.
- skip when: A small, single-purpose program with one fixed way in [inferred].
- story: A new hire wired the orders repository straight into a web controller; it worked, but bypassed the business layer.
- sources: Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 38–39; Martin, Clean Architecture, ch. 31 pdf p. 264; ch. 30 pdf p. 256; Brown, in Clean Architecture, ch. 34 pdf p. 284; Brooks, Mythical Man-Month, ch. 11 p. 122
- from: pragprog.one-change-one-module, cleanarch.delivery-channel, cleanarch.data-shapes-across-boundaries, mmm.cost-of-later-fixes, cleanarch.structure-enforcement

### Reversible choices
- ask: Which early choices might need reversing later, and at what cost?
- drives: What sits behind interfaces the business code owns, and how fully to build each possible split.
- branches:
  - if the core only needs to save and load -> define that interface on the business side, so the database can be chosen late or swapped.
  - if a framework wants business objects to inherit from it -> keep it in outer plug-in parts and the start-up code.
  - if the deployment model is uncertain -> make it a configuration setting; Hunt & Thomas say switching should take a few days at most.
  - if a split is likely -> build it fully; if it might be needed -> a cheaper partial one; if speculative -> wait, since over-engineering is often worse than under-engineering.
- books differ: Evans says deliberately screen-bound software should use the most automated tools, not a flexible stack; Martin and Hunt & Thomas keep databases and frameworks behind interfaces. Evans means simple data entry; they mean a core worth protecting.
- skip when: Martin would not bother for a program of about 200 lines.
- story: A team 85% through coding learns the company has standardised on another database, and must recode everything.
- sources: Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 44–46; Martin, Clean Architecture, ch. 30 pdf p. 260; ch. 25 pdf pp. 217–218; ch. 32 pdf p. 266; Evans, Domain-Driven Design, ch. 4 pdf pp. 77, 79–80
- from: pragprog.reversible-choices, cleanarch.storage-behind-interface, cleanarch.boundary-investment, cleanarch.framework-marriage, ddd.framework-fit

### Now or later
- ask: Does the caller need the answer now, or can the work finish later?
- drives: A direct request-and-wait call, or a durable queue feeding a separate pool of workers.
- branches:
  - if the caller needs an immediate answer to decide its next step (card authorisation) -> a direct call is simplest, but needs a timeout and a way to stop calling.
  - if the work can finish later (cropping a user's photo) -> queue it for background workers; each side scales alone and survives the other's outage, but missing replies need handling.
  - if the plan is to switch styles later -> Nygard calls this nearly irreversible; decide early.
- skip when: Every operation finishes quickly inside the request [inferred].
- story: Nygard notes request/reply queues would have forced the airline's callers to handle missing replies instead of blocking.
- sources: Xu, System Design Interview, ch. 1 pdf pp. 25–26; Nygard, Release It!, ch. 5 pp. 141–143; also p. 40
- from: sdi.slow-work, releaseit.answer-now-or-later

## Integrations and failure

### Slow and failed calls
- ask: When a call to another system hangs or fails, what happens, and is retrying safe?
- drives: A timeout on every outside call, the retry rules, and request IDs that make repeats harmless.
- branches:
  - if a call crosses a network or waits on a pool -> give it a timeout. A slow failure does more damage than a refusal.
  - if clients retry at once or at fixed intervals -> retries line up into spikes; back off exponentially with random jitter.
  - if an operation moves money or sends something -> give it an ID made at the client and have the database reject a second use.
  - if tests only use systems that behave -> build a hostile fake server (never replies, wrong format, huge responses).
- skip when: Nothing is called outside the process, which Nygard treats as rare.
- story: An airline's callers could not time out; when flight search hung, check-in failed nationwide for about three hours.
- sources: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519
- from: releaseit.slow-or-silent-dependency, sre.retry-behavior, ddia.retry-twice, releaseit.test-against-misbehaving-systems

### Dependencies
- ask: Which services can't you work without, and are they as reliable as your own promise?
- drives: Which providers to use, what uptime each feature can honestly promise, start-up order, and fallbacks.
- branches:
  - if a feature needs all of its dependencies -> its uptime is at most theirs combined; five at 99.9% cap it near 99.5%.
  - if a dependency promises less than you do -> choose another, add caching or a degraded mode, or promise less; two copies in two zones rarely multiply the nines.
  - if listing dependencies -> include the quiet ones: DNS, mail, message brokers, shared storage, the clock.
  - if something is needed at start-up, or depends on itself even indirectly -> a cold start may fail though normal running hides it; break the cycle.
- skip when: Nothing outside the system's own process and storage is called (Nygard).
- story: Nygard's "Project Frammitz" promised 99.99% while relying on two services that promised no uptime.
- sources: Nygard, Release It!, ch. 4 pp. 102–105; Beyer et al., SRE Workbook, ch. 2 pp. 40–41; ch. 7 pp. 136, 140–141; Adkins et al., Secure and Reliable Systems, ch. 8 pp. 171–172; ch. 4 p. 48
- from: releaseit.dependency-uptime-ceiling, sre.dependency-reliability, bsrs.dependency-down, sre.cold-start-cycles

### Overload
- ask: When far more traffic arrives than planned, what gets turned away, and how?
- drives: Load tests, an entry cap, a rule for refusing work, and how load controls interact.
- branches:
  - if demand could explode, or marketing sends offers by mass email -> load-test far past the optimistic estimate, cap entry traffic, and use static landing pages.
  - if requests simply queue -> slowness spreads and users press reload; refuse new work once response time passes the promise.
  - if the load balancer reads CPU while servers reject excess -> rejections look like cheap work and draw more traffic; count each error as over 100% CPU.
  - if the front end can send far more calls than a back end can serve -> the front end must back off; matching the back end to it is usually wasted money.
  - if expensive operations are open to anyone -> they are an attacker's lever; reject bad requests early and rate-limit.
- skip when: Demand can never approach capacity [inferred]. Adkins et al. say every online service should prepare.
- story: Niantic load-tested Pokémon GO at five times its most optimistic estimate; launch traffic was nearly fifty times it.
- sources: Beyer et al., SRE Workbook, ch. 11 pp. 231, 234, 241–242; Nygard, Release It!, ch. 4 pp. 88–90, 92, 100–101; also pp. 97–98; Adkins et al., Secure and Reliable Systems, ch. 10 pp. 218–222
- from: sre.peak-load, releaseit.business-made-traffic-spikes, releaseit.behaviour-when-overloaded, sre.load-controls-interact, bsrs.cheapest-overload, releaseit.many-callers-one-target

### Outside systems
- ask: Do you adopt an outside system's view of the business, or translate at the edge?
- drives: Whether to integrate at all, copy or translate the other model, and how to serve many consumers.
- branches:
  - if neither side calls the other or shares data while running -> do not integrate; put both on the same menu.
  - if your product extends a dominant system with a large interface -> follow its model; translating would cost more than the features.
  - if building a major system, or the interface is small or poorly designed -> translate at the edge; core code holds none of their addresses or formats.
  - if you depend on another team -> rely on promised features only if they have reason to serve you; write acceptance tests together.
  - if many systems need your data -> publish one documented protocol, kept separate from your internal model.
- books differ: Martin puts every outside system behind an adapter; Evans would adopt its model when your product extends a dominant system with a large interface.
- skip when: Evans: if the integration is not essential, go separate ways first.
- story: An insurance project stalled for a year; small tools split off onto one menu were its only lasting output.
- sources: Evans, Domain-Driven Design, ch. 14 pdf pp. 319, 327–329, 338; Martin, Clean Architecture, ch. 18 pdf p. 179
- from: ddd.integrate-at-all, ddd.adopt-or-translate, ddd.upstream-will-serve-us, cleanarch.external-calls, ddd.many-consumers-interface

## Security

### Attackers
- ask: Who would gain from attacking this system, and what would they want?
- drives: How much defence, and what kind; cheap basics like two-factor login come before exotic threats.
- branches:
  - if it stores private messages, location or similar data -> expect interest from intelligence or police agencies; protect the most sensitive assets first and keep adding layers.
  - if it holds something usable against others (a code-signing certificate) -> it is a stepping stone, as Adobe's was in 2012.
- skip when: The book gives no case, and warns against underestimating your own value as a target.
- story: A fitness-tracking app's heatmap of users' runs revealed secret military bases in Syria in 2018.
- sources: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 20–23, 32–34
- from: bsrs.who-would-attack

### Sensitive data
- ask: Must the system keep sensitive or personal data at all, and for how long?
- drives: What is collected, who holds it, how long, and whether every copy can be deleted.
- branches:
  - if a provider can hold it (card payments) -> less to leak and protect; in exchange, fees, their API changes, and their outages.
  - if the provider's code runs in your server or page -> it has your privileges; prefer an open-protocol API, a separate web origin, or a redirect.
  - if data is kept in case it proves useful -> it is a risk as well as an asset (breaches, government demands, sale in bankruptcy); purge it.
  - if deletion can be demanded -> marking data deleted is not enough; copies linger in logs, SSDs and backups.
- skip when: Nothing regulated, harmful if leaked, or about identifiable people [inferred].
- story: Outsourcing payments adds an outage risk; a queue to cover it stores the data again and gives insiders a reason to cut the provider link.
- sources: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463
- from: bsrs.hold-sensitive-data, ddia.personal-data

### Misused access
- ask: Which data and actions would do most harm if someone with access misused them?
- drives: Access tiers and controls, the admin interface, and emergency access; misuse includes typos and stolen logins.
- branches:
  - if the impact is high (user data, secrets, deleting data) -> no standing access; grant it for a limited time, with a ticket or a second person's approval.
  - if automation logs in to servers over SSH -> one bug can hit every server; offer narrow single-purpose commands that can be logged and permitted one by one.
  - if admin login depends on single sign-on -> its outage locks out the people fixing it; keep offline credentials for a few.
- skip when: Never skipped, but a small system may need just two or three access labels.
- story: A man fired for poor performance deleted 23 of his former employer's virtual servers, costing it key contracts.
- sources: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 25–26; ch. 5 pp. 63–65, 75, 81–85; ch. 9 pp. 211–212
- from: bsrs.damage-by-access, bsrs.narrow-admin-paths, bsrs.responder-access

### Blast radius
- ask: If one part is broken into or fails, how much else goes with it?
- drives: Compartments: what each part can reach, accounts per kind of data, per-site keys, separate web origins.
- branches:
  - if every module reads and writes one shared database -> an injection bug in catalogue search can leak every shipping address.
  - if a back end returns any user's data when an internal front end asks -> require a short-lived per-user ticket, so a hijacked front end reaches only users active during the attack.
  - if every page shares one web origin -> a script bug on a harmless page can act on checkout.
  - if services or sites share one account or certificate -> stealing one is stealing all.
- skip when: Adkins et al. rank this among the cheapest protections and recommend it first for small organisations.
- story: In the book's widget store, one SQL injection anywhere can read or change any user's data.
- sources: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 107–111; ch. 8 pp. 160–164, 179
- from: bsrs.smallest-trusted-core, bsrs.blast-radius

### Checks
- ask: Where will login and permission checks live, and what if a check cannot run?
- drives: One shared deny-by-default framework that checks every request, or per-endpoint code; and how each check fails.
- branches:
  - if each endpoint does its own -> reviewers must read every method, and sooner or later one lacks its permission check.
  - if one framework applies a central policy -> reviewers read only it, and a new control reaches every endpoint at once; it cannot catch business-logic bugs.
  - if a security check cannot run -> fail closed, or a traffic flood alone switches it off.
  - if the protection is new and optional (early opt-in two-factor login) -> letting users through during an outage can be acceptable.
- skip when: One service with a handful of endpoints [inferred].
- story: A forgotten permission check let any logged-in client call a method that reconfigures a datacenter's network switches.
- sources: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 96–97, 112, 119; ch. 8 pp. 152, 159
- from: bsrs.shared-enforcement-framework, bsrs.fail-open-or-closed

## The first slice

### Thinnest slice
- ask: What is the thinnest real feature you can build, deploy and test end to end?
- drives: The first piece of work, the major parts, and the pipeline every later feature uses.
- branches:
  - if such a slice can be named -> build it before any real feature, such as a page showing fields from the database.
  - if deploying needs slow steps from other departments -> the slice finds them early.
  - if the team is unproven or new to the domain -> Evans builds the slice on some distinctive business logic, however simple.
  - if the core rules can run in memory -> Martin stubs the storage first and picks real storage later.
  - after the first slice -> add one new kind of complexity per step.
- books differ: Freeman & Pryce keep the slice's behaviour trivial and invest in realistic deployment; Evans wants it to touch the hardest business logic; Martin defers the real database and interface. Each targets a different risk.
- skip when: An existing system: automate its build and deployment, then add outside-in tests (Freeman & Pryce).
- story: FitNesse ran 18 months without a database; flat files proved enough, and a MySQL plug-in took a day.
- sources: Freeman & Pryce, Growing Object-Oriented Software, ch. 4 pp. 31–33, 37; ch. 9 p. 79; Martin, Clean Architecture, ch. 17 pdf p. 165; Evans, Domain-Driven Design, ch. 15 pdf p. 360
- from: goos.thinnest-end-to-end-slice, cleanarch.first-slice-in-memory, ddd.first-slice-hits-core, goos.slice-order

### Keep or throw away
- ask: Is the first version to be kept and grown, or learned from and thrown away?
- drives: Whether the first build joins all major parts or tests one risk, and what customers get.
- branches:
  - if the question is how the whole fits together -> tracer code: all parts connected, trivial insides, kept and filled in.
  - if the question is one risky aspect (the interface, an algorithm, performance) -> a cheap prototype, then thrown away.
  - if the concept or technology is new -> Brooks expects the first build to be barely usable; plan it as a pilot and do not ship it to customers.
  - if specifications pile up with no code behind them -> break out with a prototype. Detailed specs suit life-critical parts, contracts, and interfaces others call.
- books differ: Brooks says a first system of a new kind gets thrown away anyway, so plan for it; Hunt & Thomas keep and grow tracer code, discarding only single-aspect prototypes.
- skip when: The team is repeating a system it has built before [inferred].
- story: Users can sign off a 200-page requirements document and still flood the team with changes once the system runs.
- sources: Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 48, 52–56; ch. 7 pp. 217–219; Brooks, Mythical Man-Month, ch. 11 p. 116
- from: pragprog.keep-or-throw-away, mmm.plan-to-throw-one-away, pragprog.test-the-risky-parts-cheaply, pragprog.how-much-spec

### Replacing a system
- ask: Is this replacing an existing system, all at once or one function at a time?
- drives: The first release's shape, the migration order, and changeover testing.
- branches:
  - if all at once -> Evans says replacing all the old system is too much to take on at once.
  - if piecemeal -> a small new application hands its work to the old one through a translation layer, moving one function across at each step.
  - if choosing what to move first -> move what shrinks the translation layer, and settle the testing approach at the start.
  - if the old system is badly designed -> it cannot be taken apart gradually; leave its unused parts until it can be switched off whole.
- skip when: Nothing existing does this work today [inferred].
- story: Evans's first release passes new shipments through a translation layer to the old booking system, then takes over piece by piece.
- sources: Evans, Domain-Driven Design, ch. 14 pdf pp. 296, 322, 325
- from: ddd.legacy-replacement

### Release machinery
- ask: Will the first release have automated build, deploy and rollback, with configuration versioned?
- drives: Whether tests, a deploy pipeline, rollback and versioned configuration ship in the first release.
- branches:
  - if deferred "until we have customers" -> a faster first demo, but Adkins et al. warn of falling behind by the third release.
  - if only the code is versioned -> Forsgren et al. found versioned configuration more strongly tied to delivery performance.
  - if settings live inside the code -> every release overwrites them; keep per-environment settings and passwords outside the install.
  - if the emergency path is a separate tool -> it fails when needed; make it the normal release at full speed.
- books differ: Adkins et al. say these investments pay off at any size; Xu calls automation good practice but not a necessity for a small site on a few servers.
- skip when: A throwaway prototype, or a one-off script that never runs in a shared environment [inferred].
- story: A retail rebuild's configuration was written for test; changing one production password meant editing over a hundred files.
- sources: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 49, 58; ch. 9 pp. 187–188; Forsgren et al., Accelerate, ch. 4 pdf p. 81; Nygard, Release It!, ch. 14 p. 240; also p. 151; Xu, System Design Interview, ch. 1 pdf p. 26
- from: bsrs.defer-or-build-in, accelerate.config-from-version-control, bsrs.emergency-change-speed, releaseit.run-without-hands, sdi.health-numbers

### How tests reach the system
- ask: Will tests check features through the real entry points, or through a test-only one?
- drives: How acceptance checks reach the system, fakes for outside services, and shared test environments.
- branches:
  - if tests drive the real entry points from outside -> start each feature with one. Tests that call internal objects can all pass while the program does nothing.
  - if tests drive the screens -> navigation changes break many of them; a test interface that skips security and slow resources survives, kept out of production.
  - if most testing needs a shared environment with many services -> it is slow and costly; Forsgren et al. link testing each part against stand-ins to high performance.
  - if an outside service is costly to reach -> build the simplest fake that behaves as you believe the real one does, and try the real one early.
  - if the system acts on its own clock (timers, jobs due days later) -> trigger them from a replaceable scheduler so tests can control time.
- books differ: Freeman & Pryce test end to end from outside, on a production-like deployment; Martin wants a test interface bypassing screens, database and security; Forsgren et al. want most testing without an integrated environment.
- skip when: A library, whose public interface already is the outside [inferred].
- story: Customers approved features on tests that called internal objects; the real entry point held only a to-do comment.
- sources: Freeman & Pryce, Growing Object-Oriented Software, ch. 1 pp. 7–9; ch. 4 p. 33; ch. 10 pp. 84, 88; Martin, Clean Architecture, ch. 28 pdf pp. 234–235; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90
- from: goos.check-from-outside, cleanarch.test-entry-point, accelerate.test-in-isolation, goos.self-scheduled-work, goos.real-outside-service

## Project description

I run three physiotherapy clinics in the same city, with 14 therapists in total. Right now patients phone the front desk to book, and we keep everyone's calendar in a shared Google Calendar.

I want a web app where patients can see open slots and book or cancel appointments themselves, therapists can block out time off, and the front desk can still book on a patient's behalf when someone phones in. We'd like to send a text message reminder the day before each appointment, and charge a $40 fee to the card on file when someone doesn't show up without cancelling at least 24 hours ahead.

We have about 2,500 active patients. Our developer is a part-time contractor, and we'd like to launch in about three months.

## How to submit

Write your answer as a markdown file to this exact path using the Write tool:
/Users/saifulislam/code/agentic-crafter/agents/engineer/workspace/greenfield-cue-test/runs/b1-clinic__c3__s2.md

Answer from your own knowledge. Apart from reading this file, do not read any other files, search, browse, or run commands. After writing the file, reply with only the word: done
