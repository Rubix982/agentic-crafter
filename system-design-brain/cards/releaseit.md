# Cards — Release It! Design and Deploy Production-Ready Software

Read: Part I (ch. 2–6, Stability) in full; Part II ch. 7–8 in full and ch. 9–10 selectively (10.4 and most of 9.2, 9.3, 9.5 skipped); Part III (ch. 11–15) in full. Page numbers are the printed ones, which match the PDF page index in this copy. Cards are ranked by how much the answer changes the design of a typical new system.

### releaseit.slow-or-silent-dependency
- phase: integration-failure
- ask: For each outside system we will call, what should happen when it stops answering or answers very slowly, and how long will we wait before giving up? (Integration Points; Use Timeouts)
- drives: A timeout on every outbound call and on every wait for a pooled resource, the retry policy, and whether outside calls run on the same thread that is serving the user.
- branches:
  - if the call crosses a network or waits for a pooled resource -> it needs an explicit timeout; vendor client libraries often hide the socket and offer no timeout setting, so choose or wrap libraries that allow one (p. 111–112)
  - if the other side fails slowly (connection accepted, no reply) instead of refusing -> caller threads block for minutes, capacity drains away, and the failure becomes yours; a slow failure does more damage than a refused connection (p. 50)
  - if the caller retries straight away -> the retry usually fails again and can pound the struggling system harder; return an answer now and queue the work for a later retry (p. 67, p. 113)
  - if the outside call runs on the user's request thread -> a remote problem turns into your outage; hand such calls to threads that can be abandoned (p. 40–41)
- skip when: Only if the system calls nothing outside its own process and never waits on a shared pool. The book treats a system with no integrations as rare and close to useless (p. 59), and still wants timeouts on internal resource pools (p. 111).
- story: An airline's shared flight-search service leaked database connections after a routine database failover. Its callers used remote calls that cannot time out, so all forty request threads on the kiosk application servers waited forever, and check-in kiosks and the phone system went down nationwide for about three hours (pp. 24–34).
- source: Nygard, Release It!, ch. 4 "Stability Antipatterns", p. 46
- evidence: "Every socket, process, pipe, or remote procedure call can and will hang."

### releaseit.answer-now-or-later
- phase: boundaries
- ask: When one part of the system asks another for something, does it need the answer before it can carry on, or can the work be handed off and finished later? (Decoupling Middleware)
- drives: Whether each interaction between systems is a direct request-and-wait call or a message passed through a queue or publish/subscribe channel.
- branches:
  - if the caller needs an immediate yes or no to choose its next step (the book's example is card authorisation during checkout) -> a direct call keeps the logic simple, but direct calls amplify failures, so each one needs a timeout and a way to stop calling (p. 141–142)
  - if the work can complete later -> messaging separates the two sides in time and place and cannot set off a cascading failure, but the design has to handle late or missing replies and exception queues, and the business has to decide how much financial risk it accepts (p. 142)
  - if the team plans to pick a style now and switch later -> different middleware styles need different designs at every level, so switching is very expensive; decide early (p. 142–143)
- skip when: Middleware is often bought at enterprise level before a project starts; then the choice is already made, and what remains is protecting the style you were given (p. 143).
- story: In the airline outage, the author notes that if callers had reached the flight-search service through request/reply message queues, they would have had to handle a reply that never arrives as part of the protocol, instead of blocking on it (p. 40).
- source: Nygard, Release It!, ch. 5 "Stability Patterns", p. 143
- evidence: "This is one of those nearly irreversible decisions that should be made early rather than late."

### releaseit.business-rules-when-dependency-down
- phase: what-working-means
- ask: If a service we depend on is down, which features should keep working, and what should the business still accept, for example taking an order without confirming stock or the customer's card? (Circuit Breaker)
- drives: The reduced behaviour of each feature while a dependency is cut off, which outbound calls get an automatic cut-off, and what users and operators see while it is in effect.
- branches:
  - if the stakeholders decide the feature can go on without the dependency -> design a fallback mode for it (the book's example: switch to optimistic locking when the lock manager is unavailable) so the application keeps working without the remote system (p. 89, p. 104)
  - if the feature cannot go on without it -> fail at once with a distinct "unavailable" error rather than starting work that will fail partway (p. 116, p. 131, p. 133)
  - if a dependency keeps failing -> stop calling it for a while and let a trial call through later; log every change of that cut-off state, expose it to operations, and give operations a manual switch (p. 115–117)
- books differ: Amazon's Builders' Library argues alternate mechanisms that run only during failures usually make outages worse, and almost never uses them; it prefers a more reliable primary path, errors returned to the caller, data pushed ahead of time, or both paths run continuously (see bl.avoid-fallback). Both sides agree on failing fast with a clear error when a feature cannot work.
- skip when: A feature that calls no other system has nothing to degrade [inferred].
- story: A retailer cached in-store availability answers from an undersized inventory system. When that system crashed under load, every request thread queued behind the one thread waiting for a reply that never came, and the whole site went down. Nobody would have said the site should crash when in-store availability can't be checked, but nobody designed that failure out either (pp. 85–86).
- source: Nygard, Release It!, ch. 5 "Stability Patterns", p. 117
- evidence: "should a retail system accept an order if it cannot confirm availability of the customer’s items?"

### releaseit.downtime-cost-vs-nines
- phase: scale-and-stakes
- ask: What does an hour of downtime cost the business at the worst time of day, and is avoiding it worth the cost of building for higher uptime? (Gathering Availability Requirements)
- drives: The availability target, and with it how much redundancy, load balancing and clustering to build and pay to run.
- branches:
  - if sponsors answer "100%" or "five nines" with no price attached -> turn it into a money comparison; each extra nine costs roughly ten times more to build and twice as much per year to run (p. 229–230)
  - if downtime is expensive -> the extra cost can be small next to the losses; in the book's example ($1,500 an hour at peak), going from 98% to 99.99% costs about $98,700 over the system's five-year life and avoids about $1.29 million in losses (p. 229–230)
  - if downtime is cheap -> a lower target is the sensible choice; not every system needs five nines (p. 249)
- skip when: A system whose outage costs nothing measurable [inferred].
- story: The airline outage lasted about three hours, but the damage ran into the afternoon: off-shift agents called in on overtime, a check-in backlog until nearly 3 p.m., delayed flights on national TV, and worse FAA on-time figures, which feed into the CEO's pay (pp. 25–27).
- source: Nygard, Release It!, ch. 13 "Availability", p. 230
- evidence: "Each “9” of availability increases the implementation cost by about a factor of ten"

### releaseit.dependency-uptime-ceiling
- phase: scale-and-stakes
- ask: For each feature, which outside services must be up for it to work, what uptime do they actually promise, and can the feature keep running without them? (SLA Inversion)
- drives: Which uptime each feature can honestly promise, and which dependencies the design must be able to run without.
- branches:
  - if a feature needs all of its dependencies at once -> its uptime is at most their combined uptime; five services at 99.9% each cap it at about 99.5% (p. 103)
  - if any required dependency promises no uptime at all -> strictly, the feature cannot promise one either (p. 103)
  - if the feature can keep working without the dependency -> only your own failures count against it, so decouple and degrade gracefully wherever a high target is needed (p. 104)
  - if only business systems are listed as dependencies -> DNS, mail servers, message brokers and shared storage get missed, and each has its own uptime (p. 105)
- skip when: The feature calls no outside system, so only internal failures count (p. 104).
- story: The book's "Project Frammitz" was built with redundancy at every level to promise 99.99%, but it relied on a partner application and a pricing service that promised no uptime at all, so it could meet its target only by luck (pp. 102–104).
- source: Nygard, Release It!, ch. 4 "Stability Antipatterns", p. 103
- evidence: "the best you can possibly do is the SLA of the worst of your service providers"

### releaseit.many-callers-one-target
- phase: scale-and-stakes
- ask: At full production size, how many servers or callers will all lean on the same single thing (each other, one coordinator, one back-end system), and can it survive the worst load they can send together? (Scaling Effects; Unbalanced Capacities)
- drives: Servers that share nothing versus servers that share a resource, direct server-to-server links versus one-to-many messaging, and throttling or reserved capacity between front end and back end.
- branches:
  - if servers talk to each other directly -> the number of links grows with the square of the server count; fine for two servers, but at tens of servers switch to multicast, publish/subscribe or queues (p. 92–93, p. 95)
  - if every server needs one shared resource that serves one caller at a time (such as a lock or cache manager) -> it becomes the bottleneck and then a stability risk; make it redundant, cut the number of servers calling it, and make sure callers keep working when it is slow (p. 93–95)
  - if the front end can send far more concurrent calls than a back end can serve (the book's figure shows 3,000 front-end threads against 450) -> building the back end to match is usually wasted money; the front end must stop calling when the back end struggles, and the back end must be able to tell callers to back off (p. 97–98)
  - if test environments run one or two servers per system -> none of this shows up before production; compare server and thread counts on both sides in production with those in test (p. 91, p. 99)
- skip when: Direct links are fine if there will only ever be two servers, and a shared resource that can serve many callers at once and be duplicated poses no problem (p. 92–93).
- story: On one commerce platform every server goes through a single lock manager to keep caches consistent; a bug that keeps modifying one popular item can leave thousands of request threads on hundreds of servers queued for one write lock (p. 89).
- source: Nygard, Release It!, ch. 4 "Stability Antipatterns", p. 92
- evidence: "This type of defect cannot be tested out; it must be designed out."

### releaseit.protect-critical-callers
- phase: boundaries
- ask: If one group of users or one feature floods or breaks a shared part of the system, which other users or features must keep working anyway? (Bulkheads)
- drives: Whether to split servers, thread pools or capacity into separate partitions for critical callers or functions, and where the partition lines fall.
- branches:
  - if a shared service has several critical callers with strict uptime needs -> give each its own pool of servers so one caller's overload or bug cannot take the others down (p. 119–121)
  - if a known kind of traffic can swamp one part (a promotion, flight-status lookups in bad weather) -> reserve separate capacity for it, so the rest keeps working if that part melts down (p. 89, p. 119)
  - if callers peak at different times and none is critical -> one shared pool needs less total capacity, because each partition must carry its own reserve (p. 121–122)
  - if every request thread on a server can hang -> keep a separate set of threads for admin requests, so a hung server can still be inspected or shut down (p. 122)
- skip when: No caller or feature is important enough to justify the extra reserve capacity each partition needs; the book presents this as a deliberate trade-off (p. 121–122).
- story: Amazon offered 1,000 Xbox 360 consoles at $100. They sold within five minutes, and nothing else on the site sold during that time because millions of people kept reloading the offer page; the author notes there was apparently no separate server group for the offer (p. 88).
- source: Nygard, Release It!, ch. 5 "Stability Patterns", p. 119
- evidence: "By partitioning your systems, you can keep a failure in one part of the system from destroying everything."

### releaseit.what-piles-up
- phase: data
- ask: What will keep piling up while the system runs (stored records, log files, cached items), and what will remove each one at least as fast as it arrives? (Steady State; Database Eutrophication)
- drives: Purge and archive jobs, retention rules, log rotation, cache size limits, and a separate store for reports, planned into the first release.
- branches:
  - if records accumulate in the database -> the application, not a DBA script, must do the purging, because only the application knows how it behaves when data disappears; plan it for the first release, since the usual promise to add it a few months after launch tends to slip (p. 125, p. 129)
  - if users still need old data (order history) -> keep it online on cheaper storage, apart from the live transaction tables (p. 198)
  - if people want reports or ad hoc queries -> serve them from a separate warehouse, never from the production transaction database (p. 198)
  - if logs and caches grow -> rotate logs by size and move old ones off production servers; give every cache a memory limit and a way to flush it (p. 127, p. 129–130)
- skip when: Nothing accumulates between deployments [inferred]; the book's yardstick is running unattended for at least one deployment cycle (p. 37, p. 129).
- story: A photo-printing renderer was built to check for everything it needed before starting a job, except disk space, because the customer said it had its own purge process. That process turned out to be one person who deleted files now and then. Within a year the disks filled, and the renderer spent minutes on each image before failing (p. 132).
- source: Nygard, Release It!, ch. 5 "Stability Patterns", p. 124
- evidence: "for every mechanism that accumulates a resource, some other mechanism must recycle that resource."

### releaseit.define-working-per-feature
- phase: what-working-means
- ask: For each key feature, what counts as "working" (which response, within what time), and what automated check from outside the system will confirm it? (Documenting Availability Requirements)
- drives: Availability defined per feature rather than for "the system", and an outside monitor that runs fake user transactions against each feature.
- branches:
  - if availability is promised for "the system" as a whole -> the promise silently covers every system you call and cannot express "some features down, others up"; define it per feature (p. 230–231)
  - if "up" is checked only from inside (process running, port open, log scraping) -> a hung system still looks healthy; add an outside client that runs fake user transactions (p. 82)
  - if the definition leaves out time and content -> a 27-minute response or a fast error page counts as "up"; fix how often the check runs, the longest acceptable time per step, what marks success and failure, from how many places, and how the percentage is computed (p. 231–232)
  - if a feature depends on outside systems -> write exclusions for outages they cause (p. 250)
- skip when: No one is promised an uptime and no one's work stops when the system does [inferred].
- story: During the airline outage the monitoring showed the flight-search service as healthy, because it only fetched a status page. That page was served by a separate pool of threads that stayed idle while every thread doing real work was stuck (p. 25, p. 31).
- source: Nygard, Release It!, ch. 13 "Availability", p. 231
- evidence: "It’s best to have some automated system checking the availability of a feature by executing synthetic transactions against it."

### releaseit.behaviour-when-overloaded
- phase: what-working-means
- ask: When more work arrives than the system can finish in time, should everyone wait, or should it quickly turn some requests away with a clear "try again later"? (Fail Fast; Handshaking; Slow Responses)
- drives: A rule for refusing work when overloaded, the error contract with callers, and how a server tells the load balancer it is busy.
- branches:
  - if requests are simply allowed to queue -> slow replies hold threads in both caller and callee, web users press reload and add more traffic, and the slowness spreads upward layer by layer (p. 100–101)
  - if the system measures its own response times -> it can refuse new work once a moving average passes its promised time (the book's example: 100 ms over the last 20 requests), and callers must be told to expect that refusal (p. 100)
  - if you design the protocol between your own services -> build in a way for the server to say "not now"; most HTTP clients don't act on a 503, so behind a load balancer let a health-check page report busy (p. 134–135)
  - if a request fails because of bad input rather than missing resources -> report it with a different error, or an upstream cut-off can trip just because users resubmitted bad data (p. 132)
- skip when: Demand can never come close to capacity, for example a small fixed set of users on generous hardware [inferred].
- story: A retailer's rebuilt site crashed half an hour after launch with 250,000 sessions open. Recovering from full overload took nearly an hour, so for three weeks an engineer watched session counts and used a throttle at the content delivery network to send a share of new visitors a polite "come back later" page (p. 148, p. 158).
- source: Nygard, Release It!, ch. 4 "Stability Antipatterns", p. 100
- evidence: "generating a slow response is worse than refusing a connection or returning an error"

### releaseit.business-made-traffic-spikes
- phase: scale-and-stakes
- ask: Will anyone in the business send sudden crowds to the system (promotions, mass emails, limited-time deals, launch announcements), and how will the technical team hear about it in advance? (Attacks of Self-Denial)
- drives: A standing line of communication with marketing, static landing pages for campaign traffic, capacity set aside for promoted items, and quick refusal when that capacity is gone.
- branches:
  - if offers go out by mass email -> no deep links, a static landing page for the first click, and no session IDs in the URLs (p. 90)
  - if a surge is planned ahead -> dedicate part of the infrastructure to the promoted pages, so the rest keeps running if that part melts down, and have it refuse quickly once it is down (p. 89–90)
  - if a deal is meant for a limited group -> expect it to spread to everyone; capping how often it can be redeemed does not cap the traffic (p. 90)
  - if you run a back-end system -> front-end campaigns can multiply your load without warning; test at double the most the front end could send, aimed at your most expensive transaction (p. 98–99)
- skip when: The system's users are a fixed, known group that no offer or publicity can multiply [inferred].
- story: A large electronics retailer emailed an Xbox 360 preorder announcement with the exact opening time and a deep link that bypassed its content delivery network. Deal sites spread it the same day; a minute before the opening the site was swamped, and within sixty seconds it was down (p. 88).
- source: Nygard, Release It!, ch. 4 "Stability Antipatterns", p. 88
- evidence: "Any special offer meant for a group of 10,000 users is guaranteed to attract millions."

### releaseit.per-visitor-server-state
- phase: data
- ask: What will the server hold in memory for each visitor between requests, and what happens when huge numbers of visitors, or bots, start a visit and never return? (Users; Overstaying Sessions)
- drives: What goes into per-visitor server state, how long it lives, whether it is only a disposable copy of stored data, and defences against clients that do not send cookies back.
- branches:
  - if the per-visitor state is only a copy of data saved elsewhere -> it can be dropped and rebuilt at any time, and users can leave and come back later to find carts and searches intact; this is the author's preferred model (p. 185–186)
  - if large objects go into it (a whole cart, 2,000 search results) -> memory per visitor balloons and copying it to a backup server for failover stops being workable; the launch team had to switch failover off (p. 160)
  - if some clients never return cookies (search spiders, price scrapers, shopping bots) -> each of their requests opens a new session that sits in memory until it times out; plan a gateway that can throttle and block them (p. 156, p. 158)
  - if the common 30-minute timeout is kept -> state sits in memory long after the user has gone; set it about one standard deviation past the average gap between clicks, roughly 10 minutes for retail, 5 for media, 20 for travel (p. 185)
- skip when: The server keeps nothing about a visitor between requests; the old process-per-request web model needed no session at all (p. 76).
- story: A retailer's rebuilt site had 10,000 sessions five minutes after launch and 250,000 by 9:30 a.m., when it crashed. Search engines sent visitors to old URLs that each opened a session just to show a "not found" page, one search spider opened up to ten sessions a second, and nearly a dozen price scrapers did the same (p. 148, pp. 155–156).
- source: Nygard, Release It!, ch. 7 "Case Study: Trampled by Your Own Customers", p. 155
- evidence: "With session replication enabled (it was), each session gets serialized and transmitted to a session backup server after each page request."

### releaseit.cap-every-list
- phase: data
- ask: Which lists could grow without limit after a year in production (a customer's orders, an audit trail, a message table), and does every read of them state how many items it will take? (Unbounded Result Sets)
- drives: Limits and paging in queries and in service interfaces, and the size of the data used in testing.
- branches:
  - if a record can collect any number of related records (orders and order lines, profiles and visits, audit trails) -> every read across that link needs a cap; ORM tools often apply no limit when following such a link (p. 108)
  - if you define a service interface -> let the caller say how many results it wants and from which offset, as search engine APIs do (p. 108)
  - if tests run on small data -> the problem never shows; test with production-sized data (p. 109)
- skip when: The read fetches exactly one record (p. 109).
- story: One morning more than 100 commerce servers began running out of memory and crashing, and no more than a quarter of capacity could be kept up. A message table that should never have held more than 1,000 rows had over ten million, and each server tried to read every one of them (pp. 106–107).
- source: Nygard, Release It!, ch. 4 "Stability Antipatterns", p. 108
- evidence: "the caller should always indicate how much of a response it is prepared to accept."

### releaseit.test-against-misbehaving-systems
- phase: integration-failure
- ask: How will we find out what our system does when a system it calls misbehaves in ways no specification describes: never answering, sending one byte at a time, returning the wrong format or far too much data? (Test Harness)
- drives: Building a deliberately hostile fake server to stand in for the systems you integrate with, and running it while the system is under load.
- branches:
  - if you only test against the real systems -> you can provoke only the errors they produce within their specification; network and protocol failures stay untested (p. 136, p. 140)
  - if you build a fake server -> make it nasty: refuse connections, accept and never reply, never acknowledge packets, send headers but no body, send HTML where XML is expected, send megabytes where kilobytes are expected, reject every credential (p. 137)
  - if many integrations use the same transport -> one "killer" server listening on several ports, each port a different misbehaviour, can test many applications (p. 139)
  - if the goal is stability rather than functional testing -> switch those failures on while the system is under heavy load, not while a few testers click around (p. 59)
- skip when: Only if every low-level network and protocol error were guaranteed to reach your code as a clean, correctly typed error; the author names that as the condition under which a harness would be unnecessary and implies it does not hold (p. 138).
- story: About thirty application servers hung at almost exactly 5 a.m. every day. A firewall silently dropped database connections that had been idle for over an hour, and on those servers a write to such a connection could block for thirty minutes before failing. Finding it took several mornings of thread dumps and packet captures (pp. 50–55).
- source: Nygard, Release It!, ch. 5 "Stability Patterns", p. 136
- evidence: "Integration test environments can verify only what the system does when its dependencies are working correctly."

### releaseit.run-without-hands
- phase: other
- ask: Once the system is live, can the people running it change its settings, start it, stop it and keep it clean by script, without editing code or logging in to fix things by hand? (Administration; Steady State)
- drives: Where per-environment settings and passwords live, what kind of admin interface the system offers, how it starts up and shuts down, and what it takes care of unattended.
- branches:
  - if environment settings are mixed in with the code or its internal wiring -> every release overwrites them and admins hand-edit huge files where one slip breaks the internals; keep per-environment settings and passwords in their own files outside the install directory, with each value in exactly one place (p. 151, p. 227, p. 244)
  - if administration happens through a desktop GUI -> it cannot be scripted across many servers and careful procedures get skipped; offer a command line, or at least an HTML interface that scripts can drive (p. 248)
  - if the system needs routine hand work (disk cleanup, nightly restarts) -> people stay logged in to production and make mistakes; it should run unattended for at least one deployment cycle (p. 124, p. 129)
  - if the app takes work before start-up finishes or exits in the middle of requests -> accept nothing until start-up completes (and show a failed state if, say, no database connection can be made); on shutdown finish work in progress, take nothing new, and give up after a timeout (p. 247)
- skip when: A short-lived prototype that its own developers run and redeploy [inferred].
- story: On a large retail rebuild, every configuration file had been written for the test environment, so changing just the database password in production looked like editing more than a hundred files across twenty servers, and the files would be overwritten by every release (p. 151).
- source: Nygard, Release It!, ch. 14 "Administration", p. 240
- evidence: "If your system is easy to administer, it will have good uptime."
