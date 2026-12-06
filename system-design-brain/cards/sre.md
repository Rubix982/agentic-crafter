# Cards — The Site Reliability Workbook

Read: ch. 2 "Implementing SLOs" (pp. 17–42, full); ch. 3 "SLO Engineering Case Studies" (pp. 43–60, full); ch. 5 "Alerting on SLOs" (pp. 75–76, 81–82, 86–91); ch. 7 "Simplicity" (pp. 131–141, full); ch. 11 "Managing Load" (pp. 225–243, full); ch. 12 "Introducing Non-Abstract Large System Design" (pp. 245–261, full); ch. 13 "Data Processing Pipelines" (pp. 263–299, full). Printed page = PDF page − 32.

### sre.reliability-target-number
- phase: what-working-means
- ask: What share of user requests must succeed, and be fast enough, for users to stay happy, given that 100% is not an option? (service level objective, SLO)
- drives: How much redundancy, rollout caution and release speed the design has to support, and whether a total outage can be caught in time or must be made structurally unlikely. The book's default is a four-week rolling window measured in whole weeks, so every window holds the same number of weekends (p. 29).
- branches:
  - if "100%" -> the book calls this the wrong target: change is the top cause of outages, so a 100% goal means the service can never be updated and the team can only react. Push for a number below 100, owned by someone allowed to trade features against reliability (the CTO in a small company, the product manager in a large one) (pp. 19–20).
  - if a modest target is acceptable (The Home Depot uses 99.5% for an MVP or for apps store staff don't use) -> a simpler design will do. Each extra nine costs more while users notice less and less (p. 19; ch. 3 p. 59).
  - if 99.99% or higher (The Home Depot keeps this for shared infrastructure) -> at 99.999% a total outage uses up the month's allowance in 26 seconds, which is faster than monitoring can raise an alert. The design has to make a full outage very unlikely, for example by sending every change to about 1% of users first, which stretches the same budget to 43 minutes (ch. 5 p. 89).
  - if the system will have planned maintenance windows -> decide now whether they count as downtime. Evernote counted them, because most of its users never saw the announcements and experienced maintenance as unexplained downtime (ch. 3 pp. 46–47).
- skip when: Throwaway prototypes or one-off scripts that no user or other system relies on. [inferred]
- story: In the book's worked example, a bad release cost 13% of the four-week error allowance, and a 20-hour restore of a database kept on one server would cost 65%. The service had two or three bad releases a year against one server failure in five years, so the numbers showed that fixing the release process was worth more than the database work (pp. 37–38).
- source: Beyer et al., SRE Workbook, ch. 2 "Implementing SLOs", p. 19 (also pp. 20, 29, 37–38; ch. 3 "SLO Engineering Case Studies", pp. 46–47, 59; ch. 5 "Alerting on SLOs", p. 89)
- evidence: "as you go from 99% to 99.9% to 99.99% reliability, each extra nine comes at an increased cost"

### sre.data-age-limit
- phase: what-working-means
- ask: How old can the data a user sees get before it counts as broken? (data freshness)
- drives: Whether results can be computed in periodic batches or need continuous stream processing, and how data from different sources is joined. The book writes such targets in one of three forms: X% of data processed within Y; the oldest data no older than Y; the job finished within Y (ch. 13 p. 269).
- branches:
  - if hours or days are fine (monthly feature-usage reports; a new product showing up in recommendations within 12 hours) -> periodic batch jobs that scale by adding machines are enough (p. 251; ch. 13 pp. 265–266).
  - if minutes (AdWords: click-through data under 5 minutes old, 99.9% of the time) -> batch processing fails. Small batches that don't overlap miss any match where the search lands in one batch and its click in the next. The book switches to a continuously running joiner that looks up each click's search in a store keyed by query ID (pp. 248, 251–252).
  - if the limit may tighten later -> choose a processing interface that supports both batch and streaming, so switching later costs less (ch. 13 p. 278).
- skip when: The system serves only data written synchronously by the user's own requests, and nothing is computed in the background. [inferred]
- story: Dressy wanted new products to appear in recommendations within 12 hours. In practice a new model sometimes went more than 24 hours without being published, and the recommendations started failing intermittently (ch. 13 pp. 266, 268).
- source: Beyer et al., SRE Workbook, ch. 12 "Introducing Non-Abstract Large System Design", p. 251 (also pp. 248, 252; ch. 13 "Data Processing Pipelines", pp. 265–266, 268–269, 278)
- evidence: "this type of batch process can’t meet our SLO of joined log availability within 5 minutes"

### sre.concrete-sizing
- phase: scale-and-stakes
- ask: What do the expected traffic and record sizes come to in actual disks, memory, machines and network bandwidth? (non-abstract large system design)
- drives: Whether the design fits on one machine or has to be split, which resource forces the split (disk operations, RAM or network), and which key the data is divided by.
- branches:
  - if one machine looks big enough -> still ask what happens when it fails. CPU, memory, storage, power, network and cooling are each a single point of failure, and even a power cycle would hurt users noticeably (pp. 250–251).
  - if the arithmetic hits a limit -> it names the bottleneck. In the example, 500,000 queries/s at about 2 KB each is 86.4 TB/day. At about 200 operations/s per hard disk, writes alone need roughly 2,500 disks, so the number of small writes per second forces the redesign, not the storage space (p. 250).
  - if the data must be split across machines -> split each store by a key that is known before every read and write. The example splits the joiner by query ID and the per-ad lookup tables by ad ID (pp. 255–256).
  - if the inputs are uncertain -> round up generously (each record treated as 2 KB) and use scientific notation to avoid unit mistakes. The assumptions don't need to be perfect, because the reasoning is what the exercise is for (pp. 246, 250).
- skip when: The whole workload is orders of magnitude below what one ordinary machine handles, and a short outage is acceptable. [inferred]
- source: Beyer et al., SRE Workbook, ch. 12 "Introducing Non-Abstract Large System Design", p. 246 (also pp. 250–251, 255–256)
- evidence: "turning a whiteboard design into concrete estimates of resources at multiple steps in the process"

### sre.peak-load
- phase: scale-and-stakes
- ask: How much traffic must the system handle at its busiest moment, allowing for the chance that your estimate is far too low?
- drives: How much spare capacity to provision, whether the entry point needs a hard cap on accepted traffic, and whether excess requests are queued, rejected or sent elsewhere.
- branches:
  - if the peak is predictable (a retailer's Black Friday) -> size for that known peak and write it down as a target. The Home Depot set its traffic objective from expected peak capacity (ch. 3 p. 52).
  - if demand could explode (a viral launch) -> load-test well past the optimistic estimate and keep a way to cap how much traffic the entry point accepts. Google held back Pokémon GO's incoming traffic until the backends could recover (pp. 231, 234).
  - if adding capacity takes weeks (owned hardware) -> plan to drop excess requests and spill overflow to other sites, so the system serves what it can instead of failing everyone (p. 239).
  - if you need a headroom number -> Spotify provisions components to run at 50% CPU at peak. The book recommends that user-facing services keep spare capacity for both overload and redundancy, well away from bottlenecks like CPU (p. 237; ch. 13 p. 295).
- skip when: Internal tools with a small, known, fixed set of users. [inferred]
- story: Before launch, Niantic load-tested Pokémon GO at five times its most optimistic traffic estimate. Real launch traffic was nearly fifty times that estimate (p. 231).
- source: Beyer et al., SRE Workbook, ch. 11 "Managing Load", p. 231 (also pp. 234, 237, 239; ch. 3 "SLO Engineering Case Studies", p. 52; ch. 13 "Data Processing Pipelines", p. 295)
- evidence: "The actual launch requests per second (RPS) rate was nearly 50x that estimate"

### sre.dependency-reliability
- phase: integration-failure
- ask: Is every service your product can't work without at least as reliable as the promise you make to your own users?
- drives: Which components and providers to use; whether to add caching, store-and-forward, a degraded mode or copies in other regions; how much you can honestly promise.
- branches:
  - if the dependency's guarantee meets or exceeds yours -> use it, but design for the largest failure its published terms still allow (p. 40; ch. 13 p. 270).
  - if it is lower -> use a different component, or add defences such as caching, offline store-and-forward or graceful degradation. Or replicate: a pipeline whose storage has too little single-region uptime can copy its data across regions (p. 40; ch. 13 p. 270).
  - if the plan is to stack nines by running two copies (99.9% in each of two zones, so "99.9999%") -> the arithmetic misleads unless every shared dependency, failure domain and global control plane is listed. The copies are almost never independent (pp. 40–41).
  - if no defence is affordable -> accept lower reliability and give your own users a looser promise (ch. 13 p. 270).
- skip when: The system has no hard dependencies beyond its own process and storage. [inferred]
- story: Before The Home Depot adopted SLOs, a team building a service at three and a half nines could not tell whether the service it depended on could deliver four nines, and dependent teams were caught off guard by planned downtime (ch. 3 p. 50).
- source: Beyer et al., SRE Workbook, ch. 2 "Implementing SLOs", p. 40 (also p. 41; ch. 3 "SLO Engineering Case Studies", p. 50; ch. 13 "Data Processing Pipelines", p. 270)
- evidence: "its reliability guarantee should be at least as high as the reliability guarantee of the dependent action"

### sre.site-loss
- phase: scale-and-stakes
- ask: Must the system keep working if a whole data center or cloud region goes down?
- drives: Whether the system runs in one site or several, whether state is kept in agreement across sites, and how much write parallelism that agreement requires.
- branches:
  - if no (a single site) -> a regional outage stops the system until the region comes back. Manual failover only works if capacity can be found elsewhere at the time (ch. 13 pp. 271, 287).
  - if yes -> keep three or five replicas that agree through a consensus protocol such as Paxos. Each write waits at least one round trip, about 25 ms between sites a few hundred km apart, so one sequential process manages only about 40 writes per second (pp. 257–258).
  - if yes and writes are heavy -> throughput has to come from parallelism. 10,000 writes/s needs at least 250 processes per site. In the AdWords example, about 25,500 small tasks fit on about 64 machines with 64 GB each (pp. 258–259).
  - if traffic goes to the nearest site and that site autoscales -> all capacity can drift into one place, and if that site fails the others are swamped. Set a minimum instance count per site to keep room for failover (ch. 11 p. 242).
- skip when: Users can tolerate the system being down for as long as a regional outage lasts (hours to days). [inferred]
- story: Google's disaster tests simulate regional outages. Pipelines without planned failover were delayed until an operator noticed, and some kept processing stale data, pushing outdated or incorrect output into downstream pipelines (ch. 13 p. 271).
- source: Beyer et al., SRE Workbook, ch. 12 "Introducing Non-Abstract Large System Design", p. 258 (also pp. 257, 259; ch. 11 "Managing Load", p. 242; ch. 13 "Data Processing Pipelines", pp. 271, 287)
- evidence: "each operation needs roughly 25 milliseconds to complete"

### sre.late-vs-wrong-data
- phase: data
- ask: When background processing is missing input or might produce bad output, should it stop and wait or carry on?
- drives: Whether stages are gated on complete input, whether writes can be repeated safely, whether changes are staged and checked before they are applied, and whether you can restore and reprocess.
- branches:
  - if left to the book's default -> late beats wrong. Let a stage stall until its inputs arrive and make every stage respect its data dependencies, because reprocessing bad data prolongs the outage. Still plan to restore from a known-good version and reprocess only the affected accounts, since that recovery is slow manual work (ch. 13 pp. 284–286).
  - if a failed run will be rerun -> make writes idempotent, so a rerun gives the same result. If output must be checked before it lands, write the proposed changes to a temporary place, validate them in a separate step, and only then apply them (two-phase mutation) (ch. 13 p. 279).
  - if there is no known-correct output to compare against -> build "golden data", for example test accounts with precomputed expected results, and check it as it flows through production (ch. 13 p. 269; ch. 2 p. 26).
  - if money depends on the data (billing; Spotify's royalty-bearing events) -> give completeness its own target and audit published counts against delivered counts. Spotify settles for best effort on its other events (ch. 13 pp. 269, 292–293).
- skip when: There is no background or multi-stage processing, and every write is applied synchronously in the user's request. [inferred]
- story: Every stage of a pipeline reported healthy, but one stage added a field it expected the next job to handle. The downstream job didn't expect the field and dropped it, so users never saw the data. Checks at each stage miss this; only end-to-end correctness checks catch it (ch. 13 p. 270).
- source: Beyer et al., SRE Workbook, ch. 13 "Data Processing Pipelines", p. 284 (also pp. 269–270, 279, 285–286, 292–293; ch. 2 "Implementing SLOs", p. 26)
- evidence: "Stale data is almost always better than incorrect data."

### sre.critical-user-tasks
- phase: what-working-means
- ask: Which few tasks must users always be able to complete (for a shop: search, add to cart, pay)? (critical user journeys)
- drives: What the system has to measure end to end, and which paths get the strictest targets.
- branches:
  - if a task takes many steps (a purchase) -> server logs alone can't tell a failure from a user who wandered off. Plan to join log events, run scripted browser checks, or instrument the client (p. 39).
  - if the users are other teams or systems -> define success at the interface they actually use. For Spotify's internal consumers that interface is the hourly data bucket, so its targets are set per bucket (ch. 13 p. 289).
  - if the product has many features -> start with one application and its most common need. Pick five or fewer kinds of measurement covering the most critical functions. Evernote's first target was simply whether users could reach the service and sync (pp. 22, 24; ch. 3 p. 45).
- skip when: Single-purpose services with one operation, where the task is the operation. [inferred]
- source: Beyer et al., SRE Workbook, ch. 2 "Implementing SLOs", p. 39 (also pp. 22, 24; ch. 3 "SLO Engineering Case Studies", p. 45; ch. 13 "Data Processing Pipelines", p. 289)
- evidence: "A critical user journey is a sequence of tasks that is a core part of a given user’s experience"

### sre.component-kind-measures
- phase: what-working-means
- ask: For each part of the system, which kind of success matters: answering requests, processing records in the background, or keeping data safe for later?
- drives: Which success measures each part is built and instrumented to report. The book recommends stating each one as good events divided by total events, which gives a 0–100% scale and an error allowance of 100% minus the target (p. 20).
- branches:
  - if it answers requests -> measure the share of requests that succeed and the share faster than a threshold. Use two latency thresholds to catch the slow tail, because if 10% of requests take 10 seconds many users are unhappy even when the typical request is fast (p. 24).
  - if it processes records -> measure freshness (share of data updated recently enough), correctness (share of input records that produce the right output) and coverage (share of jobs or records actually processed) (p. 24).
  - if it stores data -> measure durability, weighted by what users actually read. Ten years of readable records don't help a user who wants today's records when those are the ones unavailable (p. 25).
  - if it degrades gracefully under load -> also count the share of responses served without degradation, such as the game still being playable with generic images when the user-data store is down (p. 24).
- skip when: Single-component systems where the one applicable kind is obvious. [inferred]
- source: Beyer et al., SRE Workbook, ch. 2 "Implementing SLOs", p. 24 (also pp. 20, 23, 25)
- evidence: "90% of requests are faster than 100 ms, and 99% of requests are faster than 400 ms"

### sre.request-classes
- phase: what-working-means
- ask: Do some requests, customers or records matter more than others?
- drives: Whether requests carry a class label from the start, whether each class gets its own target, and whether important work gets its own queues so it is handled first when resources run short.
- branches:
  - if yes -> label requests by class and give each its own target. Examples: premium customers 99.99% and free 99.9%; requests that block page load 90% within 100 ms, CSV downloads 90% started within 5 s (pp. 39–40).
  - if there are many request types -> group them into a few buckets that share targets rather than one target per type. The book's five buckets are critical, high-fast, high-slow, low, and no target (ch. 5 pp. 89–90).
  - if the work is background processing -> put higher-priority data in separate queues or jobs so it is processed first when capacity is short. Spotify splits its delivery-time target into high, normal and low tiers that customers choose (ch. 13 pp. 269, 292).
- skip when: All requests are worth the same to users and to the business. [inferred]
- source: Beyer et al., SRE Workbook, ch. 2 "Implementing SLOs", p. 39 (also p. 40; ch. 5 "Alerting on SLOs", pp. 89–90; ch. 13 "Data Processing Pipelines", pp. 269, 292)
- evidence: "Not all requests are considered equal."

### sre.retry-behavior
- phase: integration-failure
- ask: How will callers behave when a request fails or hangs? (retries with backoff and jitter; deadlines)
- drives: The client retry policy, which layer owns retries, per-request time limits, and cancellation.
- branches:
  - if clients retry immediately or at fixed intervals -> errors that arrive together line up the retries into synchronized spikes. Use exponential backoff with random jitter (ch. 11 pp. 233, 235).
  - if several layers each retry -> one failure turns into many calls. The book lists this multiplication as something to look for when diagramming a system (ch. 7 p. 136).
  - if requests have no deadline -> servers hold resources for every stuck request until a very large default limit, latency climbs, and memory can run out. Servers should end requests that take too long, clients should cancel requests they no longer need, and the API should document a default deadline (ch. 11 p. 243).
  - if one failed request matters to the user -> have clients retry with backoff, or capture the request and run it later, so a single failure does less harm (ch. 5 p. 88).
- skip when: Single-process systems with no calls over the network. [inferred]
- story: Pokémon GO's app retried once immediately and then at a constant interval. When a shared backend restarted and returned a burst of quick errors, client retries lined up into spikes 20 times the previous global peak. Meanwhile the load balancer retried requests to the slow backends, which degraded Google's front ends enough to halve the load balancer's worldwide capacity (ch. 11 p. 233).
- source: Beyer et al., SRE Workbook, ch. 11 "Managing Load", p. 233 (also pp. 235, 243; ch. 5 "Alerting on SLOs", p. 88; ch. 7 "Simplicity", p. 136)
- evidence: "These error responses served to effectively synchronize client retries, producing a “thundering herd” problem"

### sre.load-controls-interact
- phase: integration-failure
- ask: If the system will route traffic by load, add machines automatically, and turn away excess requests, how will those mechanisms affect each other?
- drives: The signal each mechanism reads, the order its thresholds trigger in, upper and lower bounds, kill switches, and quota per service.
- branches:
  - if the load balancer reads CPU and servers reject excess requests -> rejected requests look like cheap work and attract more traffic. Count each error as if it used more than 100% CPU, so the balancer sees the site as full (ch. 11 pp. 241–242).
  - if both autoscaling and request-dropping are used -> set thresholds so the system scales up before it starts dropping requests it could have served (ch. 11 p. 242).
  - if autoscaling follows CPU -> a bug that burns CPU, or a failing dependency that leaves requests stuck, makes the autoscaler grow until the quota is gone, while adding load to the failing dependency. Set minimum and maximum bounds, keep a fast, documented kill switch, and check that backends can absorb the extra load. Spotify also caps instance counts and throttles instances that burn CPU without doing work (ch. 11 p. 238; ch. 13 p. 296).
  - if several services share one quota -> one service scaling up can starve the others. Limit its scaling or give each service its own quota (ch. 11 p. 238).
- skip when: Fixed-size deployments that use only one load-management mechanism. [inferred]
- story: Dressy's region A hit its CPU limit first and began rejecting requests. Its CPU cost per request appeared to fall, so the load balancer sent it more traffic: 400 requests/s against 40 for each of the other regions. Most of region A's requests failed with 503s while the other two regions sat nearly empty (ch. 11 pp. 240–241).
- source: Beyer et al., SRE Workbook, ch. 11 "Managing Load", p. 242 (also pp. 238, 240–241; ch. 13 "Data Processing Pipelines", p. 296)
- evidence: "the load balancer didn’t know that the “efficient” requests were errors"

### sre.where-success-measured
- phase: what-working-means
- ask: Where will you observe whether a user's action actually worked?
- drives: What measurement to build in from the start (client telemetry, outside probes, health-check pages) and which failures stay invisible. For a first version the book says to use what already exists, such as server logs, rather than probes that take weeks or client code that takes months, and to move closer to the user later (p. 25).
- branches:
  - if at your own servers -> this is the cheapest option, but it misses every request that never reaches them (p. 21).
  - if from an outside probe -> it catches network and load-balancer failures but may miss problems that hit only some users. Evernote probed every minute from outside its own environment and only counted a node as down when a second probe in another location also failed (p. 21; ch. 3 p. 46).
  - if on the user's device -> this comes closest to what users experience, but it needs client code changes and a telemetry service that has its own reliability requirements (p. 21).
  - if the system is a multi-stage pipeline -> measure from input to what the user finally sees. Targets for each stage force tighter alerts that don't reflect users and miss data lost between stages (ch. 13 p. 270).
- skip when: Every user interaction passes through a single component you control end to end, with no load balancer, network path or client logic in between. [inferred]
- story: During Pokémon GO's traffic surge, the overloaded front-end proxies refused connections, and those refusals never appeared in the monitoring for incoming requests. True demand turned out to be 200% higher than anything observed before. Afterwards both companies concluded that load should be measured as close to the client as possible (ch. 11 pp. 233, 235).
- source: Beyer et al., SRE Workbook, ch. 2 "Implementing SLOs", p. 21 (also p. 25; ch. 3 "SLO Engineering Case Studies", p. 46; ch. 11 "Managing Load", pp. 233, 235; ch. 13 "Data Processing Pipelines", p. 270)
- evidence: "This measurement will miss requests that fail to reach the backend."

### sre.low-traffic
- phase: what-working-means
- ask: How many requests per hour will the system really see, counting nights and weekends?
- drives: Whether a percentage target means anything, whether to generate synthetic traffic, and whether clients should retry or queue a failed action for later.
- branches:
  - if very few (10 requests per hour) -> one failed request is a 10% hourly error rate. Under a 99.9% target that allows only seven failures in 30 days, and a single failure would page someone at once (ch. 5 p. 86).
  - if failures are rare, valuable and not retried -> a high target may be right and every failure worth investigating, but alerts arrive too late. Change the product so that one failure matters less (ch. 5 pp. 86–87).
  - if you need more signal -> generate synthetic traffic, but the system has to be designed for it: stateful services can only be partly covered, and synthetic successes can hide real users' failures. Alternatively, combine related small services that share a failure domain into one measurement, or have clients retry with backoff or save the request to run later (ch. 5 pp. 87–88).
  - if users would put up with an occasional single failure -> lower the target (for example from 99.9% to 99%) or lengthen the window. The book treats this as a product decision, not a monitoring tweak (ch. 5 p. 88).
- skip when: Traffic is steady and high enough that a single failure barely moves the percentage. The book says the standard approach works in that case (ch. 5 p. 86).
- source: Beyer et al., SRE Workbook, ch. 5 "Alerting on SLOs", p. 86 (also pp. 87–88)
- evidence: "a single failed request results in an hourly error rate of 10%"

### sre.cold-start-cycles
- phase: boundaries
- ask: Could the whole system start up from nothing if every part were down at the same time?
- drives: The dependency graph between components, bootstrap data cached locally, and an explicit list of who may depend on core services.
- branches:
  - if any component depends on itself, even indirectly -> normal running can hide it because some replica is always up, but a cold start becomes impossible. Break the cycle; Google did it by keeping a local list of nearby lookup-server addresses on every production machine (ch. 7 pp. 136, 140–141).
  - if anyone can add a dependency on a core service -> keep an explicit allowlist of which services may call it, and shrink that list over time (ch. 7 p. 141).
  - if diagramming shows the same remote data fetched more than once in one request -> fetch it once and pass it along. The book calls repeated lookups a "system smell" (ch. 7 pp. 135, 139).
- skip when: Strictly layered systems with no shared infrastructure service (naming, configuration, authentication) that could depend back on them. [inferred]
- story: Google's production DNS was reached through a load balancer that found the DNS servers through a lookup service, and clients located that lookup service through the same DNS. It only kept working because a copy was always running somewhere. One SRE compared the team to cave dwellers who could light a fire only from a torch carried from the last campfire (ch. 7 pp. 140–141).
- source: Beyer et al., SRE Workbook, ch. 7 "Simplicity", p. 136 (also pp. 135, 139–141)
- evidence: "When a component depends on itself (often indirectly), system integrity can be gravely compromised"

## Added 2026-11-27 (R-004): ch. 16 "Canarying Releases" (pp. 335–351, full). Phase "operate" = how the system is changed and run.

### sre.canary-before-full-rollout
- phase: operate
- ask: Will a change reach all of production at once, or first a small, time-limited slice that is compared against the rest? (canarying)
- drives: Whether the deploy pipeline needs traffic splitting by version, metrics broken down by version, an automatic good/bad decision, and a rollback to the last good version.
- branches:
  - if a release deploys instantly everywhere -> any defect deploys everywhere too; the book accepts this only if you can detect and fix defects quickly (p. 338).
  - if a small share of traffic goes to the canary -> damage to the error budget is proportional to the traffic exposed: a release failing 20% of requests costs 1% overall on a 5% canary (p. 343).
  - if there is no way back to the last known good version -> the only fix is to patch and redeploy during the outage, which prolongs user impact (p. 340).
  - if you build a canary process -> it needs three things: a way to deploy to a subset, an evaluation that calls the change good or bad, and that evaluation wired into the release process (p. 339).
- skip when: The book accepts deploying everywhere at once "if you can detect and resolve the defects quickly" (p. 338).
- story: The book's example deploys a release that fails 20% of requests with no rollback option; the only way out is to find the defect in production, patch it and redeploy during the outage (p. 340).
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 338 (also pp. 339–340, 343)
- evidence: "If a release deploys instantly everywhere, any defects will deploy in the same way."

### sre.canary-size-and-duration
- phase: operate
- ask: How large should a canary be, how long should it run, at what time of day, and how many at once?
- drives: Canary population size, duration matched to release cadence, scheduling at peak load, staged rollouts, and a one-canary-at-a-time rule.
- branches:
  - if you release daily -> a canary cannot last a week; if you deploy continuously (20 times a day) -> it must be much shorter; if weekly -> fairly long canaries are possible (p. 344).
  - if several canaries could run at once -> don't; tracking system state gets hard exactly when you need to reason fast, and overlapping canaries contaminate each other's signals (p. 344).
  - if requests are diverse -> the canary needs more traffic and time to see a representative sample; the more homogeneous the requests, the less traffic is needed (p. 344).
  - if defects could be performance-related -> they usually show only under heavy load, so a canary at an off-peak hour will likely miss them (p. 344).
  - if a metric is useful but not clear-cut -> use stages: a small first stage judged on the clearest signals (crashes, failed requests), then larger stages (pp. 347–348).
  - if past canary results exist -> set the parameters from typical failure rates rather than hypothetical worst cases (pp. 344–345).
  - if the system processes long work units (rendering, video encoding) -> the canary must last at least one work unit, and each unit should stay within one pool, canary or control (pp. 348–349).
- skip when: [inferred] Nothing to size if there is no canary stage; the book also warns against over-modelling and recommends "the simplest model that meets your technical and business objectives" (p. 343).
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 344 (also pp. 343, 345, 347–349)
- evidence: "We strongly advise running only one canary deployment at a time."

### sre.canary-metrics
- phase: operate
- ask: Which few metrics decide whether a canary is good or bad, and how strict is "acceptable"?
- drives: The canary evaluation's metric list, its thresholds, and how often they are reviewed.
- branches:
  - if SLIs already exist -> start from them; they tend to be strongly tied to service health and the work is already done (p. 345).
  - if choosing among many metrics -> rank them by how well they show problems users would notice and keep the top few, perhaps no more than a dozen; more brings diminishing returns and upkeep (p. 345).
  - if a metric moves without users noticing (CPU use) -> it makes canaries flaky, and flaky canaries get disabled or ignored by operators (p. 346).
  - if some errors come from users rather than the system (a 404 from a broken link shared online) -> exclude 4xx codes and add black-box checks for the URLs that must exist (p. 346).
  - if a machine metric includes other processes -> measure what the serving process spent on the request instead (pp. 346–347).
  - if thresholds are too strict -> false alarms; too loose -> bad releases pass; revisit them as the service changes (p. 345).
- skip when: [inferred] Never fully; a canary with no metrics is only a slow rollout.
- story: For the book's example web service, HTTP return codes and response latency were the best metrics; CPU usage was a poor one because higher usage doesn't necessarily hurt users and makes the canary noisy (p. 346).
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 345 (also pp. 346–347)
- evidence: "Select the top few metrics to use in canary evaluations (perhaps no more than a dozen)."

### sre.canary-compare-populations
- phase: operate
- ask: Will the canary be compared with a control running at the same moment, or with how the system behaved before the change?
- drives: Whether monitoring can break every metric down by canary vs control, and the aggregation windows of those metrics.
- branches:
  - if comparing before and after the change -> time itself changes the metrics (a Monday release compared with a weekend), so degradation is hard to attribute (p. 347).
  - if monitoring only sees the service as a whole -> a 5% canary failing 20% of requests shows up as a 1% overall error rate, easy to mistake for noise; break metrics down by population (p. 349).
  - if metrics are aggregated over a longer window than the canary (errors per hour for a 30-minute canary) -> unrelated earlier errors can make a good canary look bad; use windows no longer than the canary (pp. 349–350).
  - if using blue/green deployment -> on its own it is a before/after comparison; split traffic gradually between both environments at once to turn it into a real A/B canary (p. 350).
- skip when: [inferred] A one-instance system cannot run canary and control side by side; there the before/after risk has to be accepted.
- story: An unrelated event causes some errors; a 30-minute canary is then judged on errors per hour and flagged as bad, because the hourly window still contains the earlier errors (p. 350).
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 347 (also pp. 349–350)
- evidence: "time is one of the biggest sources of change in observed metrics"

### sre.canary-isolation
- phase: operate
- ask: Do the canary and the control share backends, data stores, networks or clients, so that one can affect the other?
- drives: How a failed canary is investigated, and whether absolute SLO checks run alongside the A/B comparison.
- branches:
  - if they share infrastructure -> a bad canary can damage the control, and trouble in the shared parts can be wrongly blamed on the canary (pp. 346, 348).
  - if clients carry state between requests -> a canary response can change the client's next request, which may land on the control and change its behaviour (p. 348).
  - if the canary process says stop -> the canary is not necessarily at fault; investigate (p. 348).
  - if both groups could degrade together -> also watch absolute measures such as the SLOs, since an A/B comparison alone would show no difference (p. 348).
  - if the fleet has outliers (oversubscribed machines, different kernels) -> a larger canary population reduces their effect (p. 346).
- skip when: [inferred] Fully separate canary and control stacks with no shared state, which is rare in practice according to the book (p. 348).
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 348 (also p. 346)
- evidence: "It is important to also use absolute measures, such as defined SLOs, to ensure the system is operating correctly."

### sre.separate-change-rates
- phase: operate
- ask: Can the parts of the system that change at different rates (code, runtime, libraries, service config, feature flags, user config) be rolled out separately?
- drives: Whether there are feature flags or an experiment framework, and whether configuration goes through the same staged rollout as code.
- branches:
  - if there is only one way to deploy changes -> letting components change independently is hard (pp. 337–338).
  - if a binary carries several features -> a feature-flag framework lets you enable them one at a time and switch off a misbehaving one without waiting for a new binary (p. 338).
  - if changes are not code (configuration, data, DNS) -> apply the same staged, flag-based approach; in Google's experience most incidents are triggered by binary or configuration pushes (pp. 337–338).
- skip when: [inferred] A system that ships rarely and has a single kind of change.
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 337 (also p. 338)
- evidence: "a majority of incidents are triggered by binary or configuration pushes"

### sre.test-with-copies
- phase: operate
- ask: Instead of putting real users on a canary, could artificial load or copied ("teed") production traffic find the defects?
- drives: Whether pre-production load tests and traffic copying replace, or only supplement, a canary on live traffic.
- branches:
  - if using synthetic load -> good code coverage but poor state coverage, especially with caches, cookies or request affinity, and it misses real traffic shifts (p. 351).
  - if the system acts on the outside world (billing) -> artificial load may call card providers and charge real customers; skipping those paths leaves them untested (p. 351).
  - if copying production traffic to a test deployment -> traffic is representative but setup is more complex, and in stateful systems the copies interfere, for example by inflating a shared cache's hit rate (p. 351).
- skip when: [inferred] Stateless, read-only services, where both techniques are safe and closer to production.
- source: Beyer et al., The Site Reliability Workbook, ch. 16 "Canarying Releases", p. 351
- evidence: "Testing with synthetic load does a good job of maximizing code coverage, but doesn't provide good state coverage."

## Added 2026-11-27 (R-005): ch. 14 "Configuration Design and Best Practices" (pp. 301–314, full).

### sre.config-fewer-questions
- phase: operate
- ask: How many questions will this system's configuration ask the people who run or use it, and how many must they answer before it works at all?
- drives: The number of knobs, which settings are mandatory and which optional, and whether users describe goals or exact steps.
- branches:
  - if designing from the infrastructure side (as many knobs as possible) -> every user must answer infrastructure questions before getting back to their real goal; the book favours the user-centric view, fewer knobs, and notes it tends to win wider adoption because the software mostly works out of the box (p. 305).
  - if users can state goals ("hot green tea") rather than exact steps -> the system can improve how it meets those goals over time; exact steps lock it into following them (p. 306).
  - if a question is mandatory -> try to make it optional with a safe default (dry-run unless told otherwise); each small step is cheap alone, but an engineer's life is an endless chain of them (p. 306).
  - if an optional question has no clear use case -> remove it; add knobs only for a real need (p. 307).
  - if power users need fine control -> keep the high-level default and let them add optional overrides ("green tea, steep five minutes"), instead of making everyone configure at the lowest level (p. 308).
  - if more than a small subset of users need complex configuration -> the common use cases were probably misidentified; revisit the product assumptions and do user research (p. 308).
- skip when: [inferred] A one-off tool with a single operator who wrote it.
- story: For Google's Canary Analysis Service the team spent about a month reducing mandatory questions and finding good answers for optional ones; the result was widely adopted internally with little need for user support (pp. 313–314).
- source: Beyer et al., The Site Reliability Workbook, ch. 14 "Configuration Design and Best Practices", p. 306 (also pp. 303–305, 307–308, 313–314)
- evidence: "your system should minimize the number of mandatory configuration questions"

### sre.config-defaults
- phase: operate
- ask: What is the default answer for each optional setting, is it safe for most users, and should it be fixed or worked out from the environment?
- drives: Static vs dynamic defaults, whether defaults can be overridden, and how complaints about defaults are handled.
- branches:
  - if a single fixed value can't fit every platform (thread count, Java heap size) -> derive it from the environment (cores, container memory) and allow an override for those who must restrict resources (p. 307).
  - if many users complain about a dynamic default -> the decision logic no longer fits the user base; improve it rather than adding knobs. If only a few complain -> let them set the option by hand (p. 307).
  - if choosing any default -> most users will keep it, so a wrong default does a lot of harm; organ-donor rates differ dramatically between countries depending on which way the default is set (p. 307).
  - if the configuration language supports inheritance -> let leaf configurations revert any option to the default (p. 307).
- skip when: [inferred] Settings that only the system's own operators ever touch and that have no safe universal value.
- source: Beyer et al., The Site Reliability Workbook, ch. 14 "Configuration Design and Best Practices", p. 307 (also p. 306)
- evidence: "Experience shows that most users will use the default, so this is both a chance and a responsibility."

### sre.config-code-and-data
- phase: operate
- ask: Will configuration be plain data, code, or a higher-level language that compiles into plain data?
- drives: The configuration language, what the running system actually reads, and what can be queried or generated by other tools.
- branches:
  - if choosing between code and data -> have both but keep them apart: the system reads only static data (Protocol Buffers, YAML, JSON), and people write in a higher-level layer (a DSL, Jsonnet, a web UI) that compiles to it, for example in a post-commit hook (p. 309).
  - if the compiled data is kept -> load it into a database to query which options are used and by whom, to remove unused features or measure the impact of a buggy option (p. 310).
  - if the data is stored -> keep metadata on where it came from (the source file path) so authors can be traced (p. 310).
  - if plain JSON serves as both interface and internal format -> acceptable, but don't tie the interface format tightly to internal data structures (p. 310).
- skip when: [inferred] A handful of settings read once at start-up.
- source: Beyer et al., The Site Reliability Workbook, ch. 14 "Configuration Design and Best Practices", p. 309 (also p. 310)
- evidence: "having both code and data, but separating the two, is optimal"

### sre.config-validate-before-commit
- phase: operate
- ask: What will catch a configuration that is syntactically valid but wrong (a typo in a path, units off by a factor of a thousand) before it is committed?
- drives: Semantic validation at commit time, plus linters, syntax highlighting and an automatic formatter for the configuration language.
- branches:
  - if only syntax is checked -> a valid file can still point at a directory that doesn't exist or ask for a thousand times the memory; validate meaning as far as possible (p. 311).
  - if a misconfiguration is possible -> ask for each one whether it could be stopped when the user commits, rather than after the change is submitted (p. 311).
  - if the language is whitespace-sensitive -> an automatic formatter prevents indentation mistakes that can have large consequences (p. 311).
  - if the organisation is large -> mark deprecated shared configuration and use automatic rewriting tools to move everyone to the replacement (p. 311).
- skip when: [inferred] Never for configuration that reaches production.
- source: Beyer et al., The Site Reliability Workbook, ch. 14 "Configuration Design and Best Practices", p. 311
- evidence: "could prevent it at the moment the user commits the configuration"

### sre.config-ownership-history
- phase: operate
- ask: For any piece of configuration, can you tell who owns it, what it looked like at any moment, and exactly which edits went into the push that broke something?
- drives: Ownership rules, version control for every kind of configuration, and logs of both changes and when they were actually applied.
- branches:
  - if a piece of configuration has several owners -> tracking changes is hard; give each snippet one clear owner, for example one production group per directory (p. 312).
  - if configuration arrives through a web UI or an API -> version it as well, not only the files in Git (p. 312).
  - if configuration and software are versioned separately -> you can configure features that don't exist yet or no longer exist; consider coupling them more tightly (p. 312).
  - if a commit and its application to the system are separate events -> log both; during an incident, knowing the full set of edits in a change allows a confident rollback and lets you notify everyone whose configuration was affected (p. 312).
- skip when: [inferred] None for production; even a single owner needs history.
- source: Beyer et al., The Site Reliability Workbook, ch. 14 "Configuration Design and Best Practices", p. 312
- evidence: "Each configuration snippet for the system should have a clear owner."

### sre.config-safe-change
- phase: operate
- ask: Can a configuration change be rolled out gradually, rolled back, and stopped automatically if it locks the operators out?
- drives: Staged configuration pushes, hermetic configuration, and a confirm-or-revert step for risky changes.
- branches:
  - if configuration is pushed everywhere at once -> one bad change becomes a 100% outage; push gradually (as Kubernetes rolling updates do) so a problem can be caught and the push aborted (pp. 312–313).
  - if a change causes an outage -> rolling back is faster and more trustworthy than patching forward with a temporary fix (p. 313).
  - if the configuration refers to things outside itself (a network file share referenced from version control) -> it is not hermetic and is very hard to roll back (p. 313).
  - if a change could cut off operator access (a firewall rule, a display setting) -> make it revert on its own unless confirmed, the way screen-resolution changes count down (pp. 302, 313).
  - if the change is a binary or a dataset rather than configuration -> the same three properties apply (p. 313).
- skip when: [inferred] Configuration used only in a local development environment.
- story: Administrators often firewall themselves out of the very system they are setting up; one bad firewall rule can lock you out of your own system (pp. 302, 313).
- source: Beyer et al., The Site Reliability Workbook, ch. 14 "Configuration Design and Best Practices", p. 313 (also pp. 302, 312)
- evidence: "configuration stored in a version control system that references data on a network filesystem is not hermetic"

## Added 2026-11-27 (R-006): ch. 9 "Incident Response" (pp. 175–194, full).

### sre.declare-incidents-early
- phase: operate
- ask: At what point does a problem become a declared incident, and who is allowed to declare one?
- drives: Written criteria for declaring an incident, and whether the bug tracker or an incident process runs the response.
- branches:
  - if a growing problem is worked as an ordinary bug -> teams miscommunicate and the response stays slow; in the book's experience managed incidents are resolved faster (p. 180).
  - if an incident is declared early -> miscommunication is prevented, root cause and resolution come sooner, and the right teams are looped in, so external communication is faster (p. 180).
  - if it isn't obvious whether a page is an incident -> agree criteria in advance, drawn from past outages and known high-risk areas (p. 193).
  - if someone declares an incident -> they typically become Incident Commander until they hand it over (p. 177).
- skip when: [inferred] A one-person service with no other team to coordinate with, where the bug and the incident are the same thing.
- story: A Google Home client release fetched training data 50 times more often than expected. Over about two weeks it was mitigated three times with quota increases but never declared an incident; at 100% rollout on a Saturday, users lost half their requests (pp. 178–180).
- source: Beyer et al., The Site Reliability Workbook, ch. 9 "Incident Response", p. 180 (also pp. 177–179, 193)
- evidence: "Our experience shows that managed incidents are resolved faster."

### sre.incident-roles
- phase: operate
- ask: During an incident, who commands, who talks to everyone else, who works the systems, and who keeps the record?
- drives: Incident Commander, Communications Lead and Operations Lead roles, handover rules, a shared working document, and rotation for long incidents.
- branches:
  - if roles are not assigned -> the Incident Commander holds every role not yet delegated, and the communications role can fold back into it when the incident is small (p. 177).
  - if first responders each investigate on their own -> nobody coordinates; in the GKE outage a formal structure came two hours after the first page (p. 184).
  - if a more experienced commander arrives -> hand over command early rather than waiting for the scheduled shift change (p. 182).
  - if three or more people are working on it -> start a shared document of working theories, eliminated causes and useful logs, so it isn't lost in chat (p. 182).
  - if discussion gets too dense for the chat channel -> move debugging detail to the document and keep the channel for decisions; PagerDuty decides on the call, has a scribe record outcomes, and records the call (pp. 183, 190–191).
  - if the incident runs for many hours -> rotate the commander and on-call engineers (PagerDuty every four hours) for rest and fresh ideas (p. 190).
- skip when: [inferred] Small incidents one engineer can handle alone; PagerDuty says these typically need only a single on-call engineer (p. 188).
- story: GKE cluster creation failed in Europe for 6 hours 40 minutes; 41 people joined the chat channel, its log reached 26,000 words, on-call engineers came from six teams, and the postmortem had 28 action items (pp. 183–184).
- source: Beyer et al., The Site Reliability Workbook, ch. 9 "Incident Response", p. 177 (also pp. 182–184, 188, 190–191)
- evidence: "By default, the IC assumes all roles that have not been delegated yet."

### sre.mitigate-first
- phase: operate
- ask: In an outage, will responders stop the user impact before they understand the cause, and do they have blunt tools ready to do it?
- drives: Ready-made generic mitigations (roll back, drain a region, shift load), their tooling built in advance, and the response order.
- branches:
  - if an incident is active -> assess the impact, mitigate it, find the root cause, then fix the cause and write the postmortem, in that order (p. 185).
  - if you only know roughly where the problem is -> that is enough to mitigate; the details can wait (p. 185).
  - if no generic mitigation exists -> responders build a bespoke fix under pressure; generic ones (rolling back a release, draining a region, reconfiguring load balancers) are blunt and can disrupt other things, but they stop the bleeding quickly (p. 184).
  - if mitigation tools are missing -> build them before incidents, not during; browse postmortems for tools that would have helped (p. 185).
  - if a mitigation works but the cause is unknown -> hold the rollout until the cause is found; the Google Home team resumed and hit a bigger outage (p. 180).
- skip when: [inferred] None for user-facing services; customers care about the errors stopping, not about the cause (p. 185).
- story: In the GKE outage, rolling back all images to a known good state once the problem's location was found would have mitigated it by about 10 a.m.; instead the team rebuilt binaries for a new configuration, restarted the build when another bad path turned up, and the outage ended after noon (pp. 183–185).
- source: Beyer et al., The Site Reliability Workbook, ch. 9 "Incident Response", p. 185 (also pp. 180, 184)
- evidence: "you don’t have to fully understand the details—you only need to know the location of the root cause"

### sre.incident-communication
- phase: operate
- ask: Who needs to hear about an incident, through which channel, how often, and with which messages prepared in advance?
- drives: An agreed incident channel, status-update cadence, contact lists, public message templates and their approval path.
- branches:
  - if the channel is chosen during the incident -> wasted time; agree it beforehand, pick one the team already knows, and practise using it (p. 192).
  - if nobody announces the incident -> people assume nothing is being done; if nobody calls it off -> they assume it is still going; send regular status updates (p. 192).
  - if public posts may be needed -> prepare two or three ready-to-use templates and know who reviews and approves them; at Google, teams ask the PR team (p. 192).
  - if experts must be pulled in fast -> keep contact lists ready; the GKE "all hands on deck" email went to lists prepared beforehand (p. 192).
  - if audiences differ -> leaders need extent and assurance, dependent teams need an availability time, customers need proactive notice, and people with open tickets need workarounds and timelines (p. 187).
- skip when: [inferred] Internal tools with a single user group reachable in one channel.
- source: Beyer et al., The Site Reliability Workbook, ch. 9 "Incident Response", p. 192 (also p. 187)
- evidence: "people will automatically assume nothing is being done to resolve the issue"

### sre.incident-drills
- phase: operate
- ask: How will the team practise incident response before the real one arrives?
- drives: Training content, drill types and frequency, and a write-up after each drill.
- branches:
  - if training is theory only -> people respond better when it is tied to real past incidents and hands-on exercises; cover delegating and escalating, mitigation first, and the three roles (pp. 191–192).
  - if you want realism without customer impact -> stage controlled emergencies and respond as if real (Google's DiRT), or role-play (Wheel of Misfortune) (p. 193).
  - if real incidents are rare -> treat minor problems as major ones to practise the procedures and tools at low stakes (p. 193).
  - if drills feel artificial -> build them from postmortems, use the real tools, and break the test environment so people troubleshoot for real; PagerDuty also uses timed games for urgency (pp. 189, 193–194).
  - if drills are run -> run them periodically and write up what went well and badly; the outcomes are the most valuable part (p. 194).
- skip when: [inferred] None; the book recommends securing leadership support for dedicated practice time (p. 194).
- source: Beyer et al., The Site Reliability Workbook, ch. 9 "Incident Response", p. 193 (also pp. 189, 191–192, 194)
- evidence: "You can also practice incident response by intentionally treating minor problems as major ones requiring a large-scale response."

### sre.rollouts-when-people-are-there
- phase: operate
- ask: When do rollouts happen, compared with when the people who could fix a bad one are available?
- drives: Rollout days and hours, and whether there is paid on-call coverage outside them.
- branches:
  - if a rollout continues over a weekend -> fixing it depends on developers who happen to be reachable; roll out only on business days (p. 179).
  - if work outside business hours is needed -> organise a paid on-call rotation rather than relying on people giving up their free time (p. 180).
  - if a rollout had problems that were only mitigated -> postpone it until the root cause is understood (p. 180).
- skip when: [inferred] Fully automated rollouts with automatic rollback that need no human to recover.
- story: The Google Home 1.88 rollout passed 50% early on a Saturday and reached 100% the same day; developers rallied over the weekend, which the book calls both good and bad (pp. 179–180).
- source: Beyer et al., The Site Reliability Workbook, ch. 9 "Incident Response", p. 180 (also p. 179)
- evidence: "successful incident management shouldn’t rely on heroic efforts of individuals"

## Added 2026-11-27 (R-007): ch. 10 "Postmortem Culture: Learning from Failure" (pp. 195–224; intro, critique, incentives and tooling read in full; example postmortem documents pp. 197–199 and 203–211 skimmed for structure only).

### sre.postmortem-content
- phase: operate
- ask: After an outage, what must the written postmortem contain, and how soon must it be published, for it to be worth the effort?
- drives: The postmortem template, its required sections, a single owner, and a deadline for publication.
- branches:
  - if impact is described only in words or by duration -> give numbers; a well-informed estimate is better than no data, because what you can't measure you can't know is fixed (p. 200).
  - if the root cause and trigger get only a short paragraph -> dig into the lower-level detail; identifying them is one of the main reasons to write a postmortem (p. 200).
  - if conclusions are stated without data -> base every one on facts and link the data, graphs and original sources (pp. 213–214).
  - if the audience is broad -> add a glossary, explain graphs, and summarise long chat logs with the full versions linked (pp. 212, 214).
  - if publication is delayed -> details are forgotten and affected people fill the gap with guesses; the book's good example was circulated within a week, and the bad one after four months, by which time the incident had recurred (pp. 202, 214).
  - if several people own it -> name one owner, with collaborators (p. 202).
- skip when: [inferred] Incidents below the team's agreed bar for a postmortem.
- story: Retrying a failed rack decommission sent an empty list of machines to an API that treated an empty list as "no filter"; with insufficient rate limits, thousands of servers serving production traffic went offline at once. The first postmortem of it appeared four months later, after the incident had happened again (pp. 196, 202).
- source: Beyer et al., The Site Reliability Workbook, ch. 10 "Postmortem Culture: Learning from Failure", p. 200 (also pp. 196, 202, 212–214)
- evidence: "Even if there is no concrete data, a well-informed estimate is better than no data at all."

### sre.postmortem-action-items
- phase: operate
- ask: Will every postmortem produce action items that are owned, prioritised, measurable, tracked and preventative, and will anyone see that they get closed?
- drives: Action item rules, a link from each item to the central bug tracker, closure monitoring, and what the organisation rewards.
- branches:
  - if the action items only mitigate -> add preventative ones that make a repeat less likely (p. 200).
  - if an item says to make people less error-prone -> change automated systems and processes instead, which is more reliable than changing human behaviour (p. 200).
  - if items are vague ("improve", "make better") -> give each a verifiable end state, such as "add an alert when more than X% of our machines have been taken away" (pp. 200, 213).
  - if all items share one priority -> nobody knows what to do first; prioritise each one (p. 200).
  - if items have no tracking bug -> they are forgotten and outages follow; at Google every user-affecting outage must have at least one high-priority bug, with exceptions reviewed personally by the VP (p. 201).
  - if people are rewarded for writing postmortems but not for closing their items -> postmortems pile up unclosed; reward closure too, for example twice-yearly FixIt weeks with a leaderboard (pp. 215–216).
- skip when: [inferred] None for user-affecting outages.
- source: Beyer et al., The Site Reliability Workbook, ch. 10 "Postmortem Culture: Learning from Failure", p. 201 (also pp. 200, 213, 215–216, 222)
- evidence: "a postmortem without subsequent action is indistinguishable from no postmortem"

### sre.blameless-postmortems
- phase: operate
- ask: Will postmortems examine what in the system allowed the failure, without naming who is to blame, even when a senior leader asks "who"?
- drives: Review of postmortem language, who writes it, and how leaders and peers talk about failures.
- branches:
  - if individuals are named as causes -> people become risk-averse and may hide facts needed to prevent a repeat (p. 201).
  - if the text is dramatic ("careless ignorance", "which is ridiculous") -> it distracts and erodes psychological safety; give verifiable data for how severe something was (pp. 201–202).
  - if root causes and action items point at people -> point them at the system: what went wrong, not who, and fixes that improve the system rather than people (p. 213).
  - if a peer asks a manager a leading question ("why aren't you making sure everyone finishes the training?") -> reframe it around the gap, accept escalation as normal, and avoid relying on training that is easy to forget under pressure (p. 215).
  - if a senior leader asks who should have known -> steer to asking generally what warning signs existed and why they were dismissed (p. 219).
  - if engineers avoid being associated with postmortems -> the culture is failing; review high-profile postmortems for blame, share good ones, and show how their authors were rewarded (p. 218).
  - if one team writes it alone -> include everyone involved in the incident as authors, or contributing factors are missed (p. 215).
- skip when: [inferred] None; the chapter treats blamelessness as the foundation of the practice (p. 195).
- source: Beyer et al., The Site Reliability Workbook, ch. 10 "Postmortem Culture: Learning from Failure", p. 201 (also pp. 195, 202, 213, 215, 218–219)
- evidence: "this practice leads team members to become risk-averse because they’re afraid of being publicly shamed"

### sre.share-postmortems
- phase: operate
- ask: Who can read postmortems, and can they be found, searched and analysed years later?
- drives: Default visibility, review and reading rituals, a central searchable store with metadata, and trend reports.
- branches:
  - if postmortems stay within the team -> make them open to the whole company by default, perhaps to customers too; their value is proportional to the learning they create, and an honest one helps restore shaken trust (p. 202).
  - if few people read them -> announce drafts, present one at all-hands meetings, hold cross-team reviews and reading clubs, and publish a weekly outage report plus a periodic "greatest hits" (pp. 217–218).
  - if training new engineers -> re-enact a past postmortem (Wheel of Misfortune) with the original Incident Commander present (p. 218).
  - if postmortems are free-form documents -> use a template, let tooling pre-fill roles, timeline, chat logs, affected services, severity and how the incident was detected, and add machine-readable tags (pp. 202, 220–221).
  - if they are stored centrally with metadata -> trends become visible: postmortems per month, mean duration, time to detect and resolve, blast radius, and the most vulnerable systems (pp. 221–222).
- skip when: [inferred] Incidents involving security details that must stay restricted until fixed.
- story: Google keeps thousands of postmortems dating back to 2009 in one searchable tool; all incident postmortems are pushed there automatically (p. 221).
- source: Beyer et al., The Site Reliability Workbook, ch. 10 "Postmortem Culture: Learning from Failure", p. 202 (also pp. 217–218, 220–222)
- evidence: "The value of a postmortem is proportional to the learning it creates."

### sre.repeating-incidents
- phase: operate
- ask: When incidents keep repeating, what does that say about how action items, priorities and the service itself are being handled?
- drives: A cross-incident review, the balance between feature work and reliability fixes, and time set aside for postmortem work.
- branches:
  - if failures mirror earlier ones -> ask whether action items close too slowly, feature velocity beats reliability fixes, the wrong items were captured, the service is overdue for a refactor, or people are patching over a deeper problem (p. 219).
  - if a systemic problem shows up -> step back, look at overall service health, and bring the postmortem authors of each similar incident together to decide how to prevent repeats (p. 220).
  - if teams lack time to write postmortems -> quality drops and repeats become more likely; prioritise and track postmortem work and allow time for the action plan (p. 219).
- skip when: [inferred] A first-of-its-kind incident.
- source: Beyer et al., The Site Reliability Workbook, ch. 10 "Postmortem Culture: Learning from Failure", p. 219 (also p. 220)
- evidence: "Postmortems are letters you write to future team members"

### sre.empty-means-everything
- phase: operate
- ask: What stops a single automated operation, such as a retry, a cleanup or a decommission, from acting on far more than intended?
- drives: The meaning of empty inputs in destructive APIs, rate limits on maintenance automation, and limits on how much one operation may touch.
- branches:
  - if an empty list or filter can mean "no filter" -> a retry after a partial run can act on everything; make empty mean "act on nothing" (p. 196).
  - if maintenance automation has loose rate limits -> one bug takes thousands of production servers offline at once instead of a few (p. 196).
  - if writing preventative action items -> forbid any single operation from affecting machines across namespace or class boundaries (p. 213).
- skip when: [inferred] Operations that cannot destroy or disable anything.
- story: After a rack's disks had been wiped but the rest of the decommission failed, a retry fetched the rack's active machines (now none), passed the empty list as a filter, and the API sent every satellite machine to diskerase (p. 196).
- source: Beyer et al., The Site Reliability Workbook, ch. 10 "Postmortem Culture: Learning from Failure", p. 196 (also p. 213)
- evidence: "an empty list is treated as "no filter", rather than "act on no machines""

## Added 2026-11-27 (R-008): ch. 8 "On-Call" (pp. 147–174; intro, pager load, flexibility and team dynamics read in full; Google and Evernote team-setup narratives pp. 149–153, 155 skimmed, p. 154 read for alert priorities; pp. 168–170 part-time scenario skimmed).

### sre.pager-budget
- phase: operate
- ask: How many pages per on-call shift is acceptable, how fast must each kind of alert be answered, and how long is a shift?
- drives: A pager budget, alert priority classes with response times, shift length, and the split between on-call and project time.
- branches:
  - if every alert pages -> check whether each one needs a human now; many are better as automatic repair or a ticket (p. 157).
  - if setting response times -> match them to severity: a revenue-impacting outage in 5 minutes (laptop within arm's reach, no travel), a stuck batch system in 30 minutes (a short errand is fine), failing backups for a prelaunch service as a ticket in work hours (p. 157).
  - if setting a budget -> Google SRE allows at most two distinct incidents per 12-hour shift, which forces care about adding pages (p. 163).
  - if classifying events -> Evernote uses three levels: P1 pages, is actionable and affects the SLO; P2 is an email for the next business day; P3 is informational, in dashboards (p. 154).
  - if the rotation pages at least daily -> cap shifts at 12 hours; tired people make mistakes, and many countries limit working hours by law (p. 167).
  - if on-call crowds out everything else -> Google keeps at least 50% of SRE time for project work (p. 148).
- skip when: [inferred] Services with no on-call at all, where every alert is a ticket.
- story: A Connection SRE team with a budget of two pages per shift received about five per shift for a year; a third of shifts went over budget, follow-up was rare, and engineers left for less burdened teams (p. 157).
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 163 (also pp. 148, 154, 157, 167)
- evidence: "Google SRE’s maximum of two distinct incidents per 12-hour shift"

### sre.new-alerts
- phase: operate
- ask: What does it take to add a new paging alert, and what makes an alert worth waking someone for?
- drives: Alert review, a test period, the playbook requirement, and alerting on user-facing symptoms rather than internals.
- branches:
  - if an alert fires -> there must be an immediate action a human must take that the system can't take itself; low signal-to-noise breeds alert fatigue (p. 163).
  - if alerting is SLO- and symptom-based -> relaxing thresholds is rarely the right response to being paged, and every team on the service must agree the SLO matters (p. 163).
  - if someone proposes a new alert -> review it like code, give it a playbook entry, run it without paging (e.g. email its author) for about a week covering rollouts, provider maintenance and weekly peaks, use its trigger rate to predict pager-budget use, and approve or reject it as a team (p. 163).
  - if choosing what to alert on -> prefer user-facing indicators such as API responsiveness over low-level ones such as database row-lock waits (Evernote) (p. 154).
  - if an alert pages on an error count rather than an error ratio -> expect noise and unactionable pages (p. 171).
- skip when: [inferred] Non-paging dashboards and ticket alerts, which can be added more freely.
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 163 (also pp. 154, 171)
- evidence: "Just like new code, new alerts should be thoroughly and thoughtfully reviewed."

### sre.pager-load-sources
- phase: operate
- ask: Where is the pager load coming from (bugs in production, the alerts themselves, or the way people change things), and how long does each bug stay before it is found and removed?
- drives: Testing gaps, rollback-first habits, feature isolation, draining, a change log, and automating production changes.
- branches:
  - if bugs already sit in production -> keep the system as simple as it needs to be, update dependencies, and run destructive tests, fuzzing and load tests (p. 159).
  - if bugs keep reaching production -> for each one ask how it could have been caught earlier; don't neglect load testing; stage with production-like traffic; canary (p. 159).
  - if a bug is found in a rollout -> detect, roll back, fix, roll forward; at 99.99% you have about 15 minutes of error budget per quarter, less than a rebuild takes (pp. 160, 162).
  - if a change can't be rolled back (API-incompatible changes, lockstep releases) -> avoid it if at all possible (p. 162).
  - if one feature misbehaves -> put features behind flags so one can be switched off without the others; draining traffic from updated machines mitigates in seconds instead of minutes (p. 162).
  - if bugs appear only under unusual load, request mixes or unexpected uses (Calendar used by an airline reservation system) -> widen testing to behaviour that doesn't happen every day (p. 160).
  - if finding the cause takes long -> link pages to consoles, keep playbooks current, release small changes, keep a searchable timeline of changes, and ask for help (pp. 161–162).
  - if people make changes by hand -> make production changes through automation driven by intent configuration, which can test what humans can't (p. 161).
- skip when: [inferred] None for a rotation that pages more than its budget.
- story: When the Connection team tracked a bug for every outage, human error turned out to be the second most common cause of new production bugs; the data convinced the team to prioritise automating their semi-manual changes (pp. 160–161).
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 162 (also pp. 158–161)
- evidence: "it is better to "roll back, fix, and roll forward" rather than "roll forward, fix, and roll forward again.""

### sre.fix-the-class
- phase: operate
- ask: After a page, will the follow-up fix only this instance, or remove the whole class of problem, and is there time set aside to do it?
- drives: Root-cause expectations for every page, systemic and monitoring fixes, and reserved team time for production bugs.
- branches:
  - if the root cause is found -> it may lie in the team's processes (a code review that should have caught it), not only in the code (p. 164).
  - if the root cause can't be found -> add monitoring or logging so it can be found next time; rarely conclude "cause unknown", and never write it off as transient (p. 164).
  - if a fix is planned -> consider the point fix (rebalance this footprint), the systemic fix (automation that keeps all similar servers spread across failure domains), and the monitoring fix (a ticket alert when diversity drops) (p. 164).
  - if a systemic project needs justifying -> count pages: a 120-hour project pays for itself after 30 pages if each page costs about 4 hours (p. 164).
  - if bugs are filed but not fixed -> reserve SRE and developer time for production bugs; at Google the on-call engineer works on system-health bugs, not projects, during the shift (p. 165).
- skip when: [inferred] Truly one-off external events with nothing to change.
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 164 (also p. 165)
- evidence: "misses a golden opportunity to prevent similar alerts in the future"

### sre.page-data
- phase: operate
- ask: Is every page linked to a bug, so that you can tell which bugs and which components cause the most pages, and is pager load watched as a trend?
- drives: A placeholder bug per paging alert, reports built from those links, data-quality checks, and a pager-load trend reviewed regularly.
- branches:
  - if pager patterns are tracked by hand -> it doesn't scale; file a placeholder bug for each paging alert and have the on-call engineer link pages to it as causes become clear (p. 166).
  - if pages are linked to bugs -> you can rank bugs and components by pages caused, correlate pages with other signals (request rate, sign-ups, withdrawals), and generate a known-issues list for support (p. 166).
  - if data quality matters -> document the policy, alert (without paging) when pages weren't handled to it, and follow up with teammates at handoff (pp. 166–167).
  - if load creeps up slowly -> review a 21-day trailing average at production meetings and send a ticket alert to leads when an agreed warning threshold is crossed (p. 167).
- skip when: [inferred] Rotations that rarely page.
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 166 (also p. 167)
- evidence: "The quality of the data you collect will determine the quality of the decisions either humans or automata can make."

### sre.playbooks
- phase: operate
- ask: What does the playbook entry for each alert contain, who keeps it current, and when does it become automation?
- drives: Playbook structure, update duties, and moving repeated steps into automation or consoles.
- branches:
  - if an alert exists -> it should have a playbook entry; these cut stress, repair time and human error (pp. 152, 163).
  - if the team disagrees on general entries (one for all "RPC errors high" alerts, read with an architecture diagram) versus step-by-step ones -> at least agree on the minimal structured details every entry must have, and notice when entries grow beyond them (p. 152).
  - if a playbook entry is a fixed list of commands run every time the alert fires -> automate it (p. 152).
  - if a page fires -> the on-call engineer updates the entry with what they learned (p. 161).
- skip when: [inferred] Alerts that trigger fully automatic repair.
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 152 (also pp. 161, 163)
- evidence: "Details in playbooks go out of date at the same rate as production environment changes."

### sre.on-call-ownership
- phase: operate
- ask: When developers and operations engineers share an on-call rotation, who owns reliability, and what stops it sliding into a "survive the week" culture?
- drives: Ownership of action items and monitoring rules, whether SREs change code themselves, compensation, and team cohesion.
- branches:
  - if feature developers have the final say and follow-up waits behind features -> make it explicit that the SRE (formerly ops) team owns site operation: the reliability roadmap, full resolution of issues and monitoring rules, with developers as collaborators (p. 172).
  - if a renaming is proposed -> retitling alone fixes nothing; it helps only to signal a real change in responsibilities (p. 172).
  - if SREs depend on developers for every fix -> encourage SREs to make code changes themselves and send them to subject experts for review (p. 172).
  - if on-call engineers ignore duplicate pages -> the rotation is in tailspin; build team bonds (a "fun budget", sitting together, lunch); people take more care not to page a colleague they know at 3 a.m. (pp. 172–173).
  - if someone works reduced hours -> give them a proportionately smaller share of on-call, and compensate out-of-hours support with pay or time off per local law (p. 171).
- skip when: [inferred] A single team that both builds and runs the service, with no split rotation.
- source: Beyer et al., The Site Reliability Workbook, ch. 8 "On-Call", p. 172 (also pp. 171, 173)
- evidence: "Simply retitling your ops organization is not a panacea"

## Added 2026-11-27 (R-009): ch. 4 "Monitoring" (pp. 61–74, full).

### sre.monitoring-system-needs
- phase: operate
- ask: What must the monitoring system do: how fresh must data be, how long is it kept, which calculations does it need, and how are alerts graded and suppressed?
- drives: The choice of monitoring product or stack, data retention, counters and percentiles, dashboards per audience, alert severity and suppression.
- branches:
  - if data arrives late -> responders misread cause and effect during incidents; data more than four to five minutes stale noticeably slows response (p. 62).
  - if graphs are slow to load -> have the system precompute new time series for common queries (p. 62).
  - if planning for growth -> keep at least several months of data; summaries are enough for planning, while full detail answers "has this happened before?" but costs more (pp. 62–63).
  - if recording events -> use counters that only go up, so rates can be computed over any window, which is what SLO burn alerts need (p. 63).
  - if measuring latency -> use percentiles (50th, 95th, 99th); a mean only says things got slower, not for whom (p. 63).
  - if several audiences use dashboards -> build different views for managers and SREs, show the same data types consistently, and let people slice data ad hoc (by machine type, version, request type) (pp. 63–64).
  - if every node fails the same way, or a dependency is already alerting -> suppress the duplicate alerts, and make sure suppression ends when the event does; give alerts severities (a ticket for a low error rate lasting an hour, an emergency for 100% errors) (p. 64).
- skip when: [inferred] Tiny services fully covered by a hosted provider's default monitoring.
- source: Beyer et al., The Site Reliability Workbook, ch. 4 "Monitoring", p. 62 (also pp. 63–64)
- evidence: "Data more than four to five minutes stale might significantly impact how quickly you can respond to an incident."

### sre.metrics-or-logs
- phase: operate
- ask: Which signals belong in metrics (near real time, coarse) and which in logs (detailed, delayed), and how are the two kept consistent?
- drives: Alerting from metrics, debugging and reports from logs, metric labels, and shared instrumentation that writes both.
- branches:
  - if alerting or dashboarding -> use metrics; use logs for root causes and accurate reports, since logs nearly always give more accurate data (p. 65).
  - if you need an alert on a single rare event -> increment a counter metric and alert on it, keeping all alert configuration in one place (p. 65).
  - if a debugging field has few distinct values (HTTP status codes) -> export it as a metric label so it can be graphed and alerted on separately (pp. 65–66).
  - if a field has millions of values (entity IDs) -> keep it in logs; script the query responders need and put the command in the alert email (p. 67).
  - if each service computes SLO compliance with its own log-parsing script -> use one library that decides at request time whether an error hit users, and writes that decision to both logs and metrics (pp. 66–67).
- skip when: [inferred] Services whose only monitoring is an external uptime probe.
- story: An Ads SRE team ran about 50 services, each with a log script full of special cases to count user-facing errors; alerts from metrics often didn't match those errors, so every alert needed triage. A shared library writing the same decision to logs and metrics removed the scripts, and false positives dropped significantly (pp. 66–67).
- source: Beyer et al., The Site Reliability Workbook, ch. 4 "Monitoring", p. 65 (also pp. 66–67)
- evidence: "logs will nearly always produce more accurate data than metrics"

### sre.monitoring-as-a-system
- phase: operate
- ask: Is the monitoring itself run like a production service, with configuration as code, the same basics everywhere, loosely coupled parts, and tested alert rules?
- drives: Monitoring configuration in version control, a shared instrumentation library, separate components for collection, storage, alerting and dashboards, and tests for alerting logic.
- branches:
  - if monitoring is configured through web UIs or CRUD APIs -> prefer intent-based configuration kept as code, with review, history and rollback (pp. 67–68).
  - if every team instruments differently -> export a common set of basic metrics through a shared library or service mesh, so every new component gets dashboards and monitoring automatically (p. 68).
  - if one product does collection, storage, alerting and dashboards together -> keep those parts loosely coupled behind stable interfaces; Google moved dashboards into a separate service, which let users migrate between monitoring systems gradually (pp. 68–69).
  - if alert rules are never tested -> test in three tiers (metrics change as expected, rules produce expected alerts, alerts route to the right place), using synthetic time series or a running system with known metrics; rules may not fire for months (pp. 72–73).
- skip when: [inferred] One small service whose monitoring is entirely a hosted product.
- source: Beyer et al., The Site Reliability Workbook, ch. 4 "Monitoring", p. 67 (also pp. 68–69, 72–73)
- evidence: "Your monitoring system is as important as any other service you run."

### sre.metrics-with-purpose
- phase: working
- ask: Beyond the SLI metrics that show users are hurting, which metrics will show why, and does each metric have a purpose?
- drives: Metrics on versions and flags, per-dependency metrics, saturation of every resource, served-traffic breakdowns, and pruning metrics with no use.
- branches:
  - if an SLO alert fires -> responders first need recent intended changes: monitor the binary version, command-line flags, and the version (or build time) of dynamically pushed configuration, linked from the alert's dashboard (p. 70).
  - if dependencies can fail -> export request and response size, latency and response codes per dependency, ideally once in the RPC client library; an opaque single-method API ("Get", "Query") needs tailored metrics or a broader API (pp. 70–71).
  - if a resource can run out -> track every one (memory, disk, CPU quota, file descriptors, thread pools, queue waits, log volume, Java heap, goroutines) and alert near exhaustion where there is a hard limit or a threshold that degrades performance (p. 71).
  - if traffic has many outcomes -> break it down by status code, and count requests denied for lack of quota (p. 72).
  - if a metric is easy to export but has no use -> don't export it; alerting metrics should change sharply only in a problem state, and debugging metrics should point at causes (p. 72).
  - if writing a postmortem -> ask which metric would have shortened the diagnosis (p. 72).
- skip when: [inferred] None for services with an SLO.
- source: Beyer et al., The Site Reliability Workbook, ch. 4 "Monitoring", p. 72 (also pp. 69–71)
- evidence: "Each exposed metric should serve a purpose."

## Added 2026-11-27 (R-010): ch. 17 "Identifying and Recovering from Overload" (pp. 355–370, full). About team (human) overload, not request load.

### sre.operational-overload-signs
- phase: operate
- ask: How will you know the team is in operational overload, real or only perceived, before people burn out?
- drives: A cap on operational work, workload metrics chosen with the team, regular queue reviews, and listening sessions.
- branches:
  - if urgent work keeps pre-empting the projects that would reduce it -> the team is in operational overload; Google caps operational work at 50% of an engineer's time (p. 356).
  - if people feel overloaded but the numbers look unchanged -> treat it as overload anyway; perceived overload affects the team as much as real overload (pp. 357, 365).
  - if deciding whether the work itself must change -> first quantify it over time (tickets, pages), take a one-time snapshot of every task each person faces, and look at stressors such as reorganisations (pp. 357–358).
  - if watching for symptoms -> look for falling morale in surveys and listening sessions, long hours or working while sick, more illness, a ticket queue nobody has time to review, long times to close issues, a high share of toil, and many days to close issues from on-call (p. 366).
  - if choosing a workload metric -> choose it with the team; an imposed one (days to fix an issue) can misread how different people work (p. 367).
- skip when: [inferred] None; the book asks everyone on the team to own the early warning signs (p. 369).
- source: Beyer et al., The Site Reliability Workbook, ch. 17 "Identifying and Recovering from Overload", p. 365 (also pp. 356–358, 366–367, 369)
- evidence: "Perceived overload is, in fact, overload"

### sre.backlog-triage
- phase: operate
- ask: When the backlog has outgrown the team, how will you cut it down and keep it from growing back?
- drives: A one-off whole-team triage, rules for dropping work, a regular triage cadence, and a cap on open tickets per person.
- branches:
  - if everything feels critical -> put the whole team in a room, list every responsibility (projects, operational work, tickets), triage each item, and minimise, hand off or eliminate the low-priority ones (p. 359).
  - if dropping in-progress work feels wasteful -> that is the sunk-cost fallacy (p. 359).
  - if a task is in doubt -> drop it but mark it for a second triage; in the book's case almost none were worth resuming (p. 359).
  - if old tickets pile up -> close the obsolete, redundant and over-urgent ones, fix monitoring that files non-actionable tickets, and write self-service docs for repeated customer requests (p. 359).
  - if the backlog must stay down -> triage every two weeks and cap open tickets at about 10 per person; past that, close stale tickets, rebalance, hold a one-day fix-it, or fix the sources of tickets (p. 360).
  - if the team is still overloaded -> schedule interrupt-free time, hand a service back to its developers if necessary, and give extra priority to projects that pay down repetitive toil (p. 368).
- skip when: [inferred] A team whose queue is reviewed and under control.
- story: After two-thirds of a storage SRE team left within a short window, the remaining engineers spent one day triaging everything on a whiteboard and one day documenting procedures and adding automation, clearing several months of backlogged interrupts (pp. 358–359).
- source: Beyer et al., The Site Reliability Workbook, ch. 17 "Identifying and Recovering from Overload", p. 359 (also pp. 358, 360, 368)
- evidence: "When in doubt, we dropped a task, but marked it for a second phase of triage."

### sre.overload-recovery
- phase: operate
- ask: When a team is worn down (people lost, noisy new services, little trust left), what restores it?
- drives: Management attention, a better load metric, alert clean-up and time-limited silencing, rebalancing, and handing work back.
- branches:
  - if trust and psychological safety are gone -> relieve stress first, use participatory management, keep prioritisation with the team, and avoid micro-managing (pp. 362–363, 367).
  - if the manager is shared across several teams and not on call -> give the team a manager of its own; the shared manager didn't feel the stress and the team felt unheard (pp. 361, 363).
  - if load is measured in pages -> measure what hurts instead; one team measured the time on-callers spent closing their shift's tickets after the shift ended (p. 363).
  - if known alerts page constantly -> remove alerts that aren't user-facing, and silence the rest for a limited time (a day, up to a week) with a tracking ticket for any not fixable in minutes; tackle each as its silence expires (pp. 363–364).
  - if a new rule adds follow-up work after shifts (a three-day ticket SLO) -> expect on-callers to lose their recovery time (p. 361).
  - if the load can't be absorbed -> limit operational work to on-call time, return a service to its developers, cross-train, borrow on-call shifts from a sister team, backfill roles, and tell partner developer teams you are overloaded (pp. 364, 368).
- skip when: [inferred] Teams with healthy morale and a manageable queue.
- story: A Zürich SRE team lost two people, took on noisy new services and a three-day ticket SLO; its page count barely changed, but perceived overload turned into real overload, morale and promotions fell, and recovery took about a year (pp. 360–365).
- source: Beyer et al., The Site Reliability Workbook, ch. 17 "Identifying and Recovering from Overload", p. 365 (also pp. 361–364, 367–368)
- evidence: "the perceived overload of a few team members can very quickly lead to overload for the whole team"

## Added 2026-11-27 (R-011): ch. 6 "Eliminating Toil" (pp. 93–130; principles and strategies pp. 93–105 and both case studies' lessons pp. 118–120, 127–129 read in full; case narratives skimmed).

### sre.identify-measure-toil
- phase: operate
- ask: Which of the team's recurring work is toil, and how will you measure it so that reducing it can be prioritised and proven?
- drives: A shared definition of toil, a unit of measure, continuous tracking, and a ranked list of toil-reduction projects.
- branches:
  - if deciding whether work is toil -> look for manual, repetitive, automatable, reactive work with no lasting value that grows at least as fast as what it serves; also ask what it does to morale (pp. 94–95).
  - if judging toil by experience and intuition -> people reach different conclusions and priorities drift over the quarters a project takes; measure objectively instead (p. 96).
  - if measuring -> let the people doing the work identify it, choose an objective unit (hours, tickets, manual production changes, predictable email exchanges), count the cost of context switching, and track it before, during and after, with tooling so measuring isn't itself toil (p. 98).
  - if choosing which toil to tackle -> track toil as bugs ranked by cost to fix and time saved (p. 101).
  - if a project looks unprofitable in hours alone -> count indirect benefits too: morale, fewer interrupts, standardisation, fewer human-error outages, security, faster responses to users (pp. 96–97).
  - if looking for hidden toil -> check ticket-driven business processes (quiet because they work), production interrupts, release shepherding, migrations done by hand, cost and capacity work, and troubleshooting opaque architectures; adding nine critical four-nines dependencies turns a four-nines service into a three-nines one (pp. 98–100).
- skip when: [inferred] None; the book caps operational work at 50% and says quantifying toil is the first step to optimising time (p. 93).
- story: A new Google engineer assigned to fix broken machines found over 20,000 of them; instead of a script to clear full disks, he traced the logs to a kernel network driver, patched it, and got the kernel team's test suite changed, arguing from a cost of about $1,000 per hour (pp. 95–96).
- source: Beyer et al., The Site Reliability Workbook, ch. 6 "Eliminating Toil", p. 96 (also pp. 93–95, 97–101)
- evidence: "Experience and intuition are not repeatable, objective, or transferable."

### sre.reduce-toil-strategies
- phase: operate
- ask: For each source of toil, will you reject it, engineer it out, make it self-service, or automate the response, and who supports the effort?
- drives: The order of tactics tried, interim human-backed interfaces, self-service channels, and the business case.
- branches:
  - if a task is toil-heavy -> first consider not doing it: compare the cost of responding with the cost of not responding, or delay it and handle it in batches, which also reveals patterns (pp. 101–102).
  - if the system itself causes the toil -> change the system, working with product developers on more operable software (p. 101).
  - if a service-level SLO exists -> ignore tasks that don't threaten the error budget, and prefer SLOs on overall health over per-device ones (p. 102).
  - if requests are varied and full automation is premature -> accept structured requests through an API and let engineers handle some behind the curtain; tickets can act as a quick interface and a human fallback (pp. 102, 127–128).
  - if requests are routine -> make them self-service (a form, script, API, or pull requests to configuration) that falls back to a ticket for special cases; moving 80–90% of requests to self-service is a big win (pp. 102, 127).
  - if the business case is weak -> pair toil reduction with goals customers or leaders value (security, scalability, reliability), and get managers to defend the team from new demands meanwhile (pp. 103, 127).
  - if designing the solution -> start small with a few high-priority items, measure with a clear metric such as time to repair, and use existing third-party or open-source tools where possible (pp. 103, 105).
- skip when: [inferred] Tasks that are rare and cheap enough that the reduction effort exceeds the toil; the book says eliminating toil isn't always the best answer (p. 129).
- story: The business case for retiring Google's 14-year-old filer-backed home directories rested on security benefits (a BeyondCorp model) rather than on the storage team's toil (p. 127).
- source: Beyer et al., The Site Reliability Workbook, ch. 6 "Eliminating Toil", p. 101 (also pp. 102–103, 105, 127–129)
- evidence: "rejecting a toil-intensive task should be the first option you consider"

### sre.uniformity
- phase: operate
- ask: How much variety (special devices, one-off configurations, unsupported tools) will the system tolerate, and who pays the cost of keeping it?
- drives: Common interfaces across devices, which units are treated as interchangeable, ownership of toil from non-standard tools, and pressure toward standard options.
- branches:
  - if the environment is diverse -> it becomes much harder to manage as it grows; give devices one common interface (drain, restore, shut down) so they are interchangeable and automation scales ("cattle, not pets") (pp. 103–104).
  - if deciding what counts as interchangeable -> it can be links, switches, machines, racks or whole clusters, depending on scale (p. 103).
  - if teams want their own tools -> let them choose, but make them own the toil their unsupported or legacy choices create (p. 104).
  - if a few items don't fit the automation -> change the items to fit the code rather than the code to fit them; Google calls this "buying the gnome" (p. 128).
  - if users keep requesting the old way -> nudge them: require escalation for new legacy requests, recognise people who move off it, and publish codelabs and cookbooks (p. 129).
- skip when: [inferred] Very small fleets where a few special cases cost less than standardising.
- story: A search bug kept returning a garden gnome for "running shoes"; it turned out to be a single eBay listing with Buy It Now, so the team bought the gnome (p. 128).
- source: Beyer et al., The Site Reliability Workbook, ch. 6 "Eliminating Toil", p. 103 (also pp. 104, 128–129)
- evidence: "At scale, a diverse production environment becomes exponentially harder to manage."

### sre.safe-automation
- phase: operate
- ask: When automation acts with admin-level power, what stops it from causing the outage it was built to prevent?
- drives: Input validation, safety checks mirroring what a human would notice, independent blast-radius limits, a human fallback, and an error budget for the automation.
- branches:
  - if automation takes input -> validate it in context, even when it comes from upstream systems (p. 104).
  - if a human operator would notice warning signs -> build equivalent safeguards: timeouts, checks of current metrics, the number of ongoing outages; make monitoring readable by machines as well as people (p. 104).
  - if safety checks read from devices -> careless reads can themselves overload them, and at scale the checks can dominate the workload (p. 104).
  - if the automation meets an unsafe condition -> hand control to a human operator (p. 104).
  - if a primary risk check is complex -> add an independent second check with hard limits on how many links and devices one action may affect, opening a bug when crossed; Google kept it because it caught unusual repair rates from power outages and software bugs (p. 120).
  - if experts are relied on to catch automation errors -> test with new users too; one technician started concurrent drains on every waiting line card and caused congestion and user-visible packet loss (p. 118).
  - if the automation will sometimes fail -> agree an error budget for it and get manager support to persevere (p. 120).
- skip when: [inferred] Read-only tooling with no ability to change production.
- source: Beyer et al., The Site Reliability Workbook, ch. 6 "Eliminating Toil", p. 104 (also pp. 118, 120)
- evidence: "when automation wields admin-level powers, defensive software is crucial"

### sre.automation-pragmatics
- phase: operate
- ask: How complete must automation be before it ships, how should it be built, and who will maintain it over its long life?
- drives: Shipping simple automation early, composable components, measuring automation's effect, and planning for continuity.
- branches:
  - if more data seems needed before automating -> question it; act on simple policies and learn from the results (p. 119).
  - if a part can't be fully verified and carries no customer traffic -> skipping that check can be good enough for now (p. 119).
  - if automating a human workflow -> don't transcribe it literally; simplify the system or workflow first, and split the work into reusable components (pp. 104, 119–120).
  - if the automation works -> it will live a long time; separate intent (policy) from the engine, and train new engineers on older systems so someone can fix them (pp. 119–120).
  - if it affects other teams -> test with the people doing the work, and make sure it doesn't create toil for them, such as unnecessary tickets (p. 120).
  - if judging success -> collect feedback (surveys, UX studies) and measure latency, error rate, rework rate and human time saved, before and after (p. 105).
  - if a legacy system is involved -> avoiding replacement is choosing to accept technical debt (p. 105).
- skip when: [inferred] One-off tasks that will never recur.
- story: Google spent nearly three years (2012–2015) studying over 650 memory-error problems on network line cards before automating repair; a simple drain, reboot and reinstall policy then showed most errors were transient (p. 119).
- source: Beyer et al., The Site Reliability Workbook, ch. 6 "Eliminating Toil", p. 119 (also pp. 104–105, 120)
- evidence: "We didn’t need additional data to perform the repair, so the three-year delay in implementing the automation was unnecessary."

## Added 2026-11-27 (R-012): ch. 5 "Alerting on SLOs", remaining pp. 77–80, 83–85; ch. 1 "How SRE Relates to DevOps", pp. 8–12 (organisational context; pp. 1–7 skimmed as principles already carded elsewhere).

### sre.burn-rate-alerting
- phase: operate
- ask: How will alerts on an SLO decide when to page, when to file a ticket, and when to stay quiet: on the current error rate, over a long window, after a duration, or on how fast the error budget is burning?
- drives: Alert expressions, window sizes, burn-rate thresholds, page vs ticket severity, and alert suppression.
- branches:
  - if alerting when the 10-minute error rate exceeds the SLO -> detection is fast, but precision is poor: a 0.1% error rate for 10 minutes alerts while using 0.02% of the monthly budget, so a team could get up to 144 alerts a day and still meet the SLO (pp. 77–78).
  - if widening the window (36 hours, 5% of a 30-day budget) -> precision improves, but after an outage the alert keeps firing for 36 hours, and long windows are expensive to compute (p. 78).
  - if adding a duration ("for: 1h") -> a 100% outage alerts no sooner than a 0.2% one, after using 140% of the 30-day budget, and an error rate that dips back under the SLO resets the timer; 100% error spikes every 10 minutes used 35% of the budget without ever alerting (pp. 79–80).
  - if alerting on burn rate (how fast the budget is being used relative to the SLO; 1 means the budget runs out exactly at the window's end) -> page for fast burns, ticket for slow ones, and suppress lower alerts when a higher one fires (pp. 80, 83–84).
  - if alerts keep firing after the problem stops -> pair each long window with a short one about 1/12 its length, so the alert fires only while the budget is still burning (p. 84).
  - if starting out with a 99.9% SLO -> page at burn rate 14.4 over 1 hour and 5 minutes (2% of budget), page at 6 over 6 hours and 30 minutes (5%), and ticket at 1 over 3 days and 6 hours (10%) (p. 85).
- skip when: The book adds that low-traffic services need different treatment (see sre.low-traffic; pp. 86–88).
- story: A service with 100% error spikes lasting five minutes every ten minutes never triggered an alert with a 10-minute duration clause, although each spike used almost 12% of the 30-day budget (p. 80).
- source: Beyer et al., The Site Reliability Workbook, ch. 5 "Alerting on SLOs", p. 85 (also pp. 77–80, 83–84)
- evidence: "We have found that alerting based on multiple burn rates is a powerful way to implement SLO-based alerting."

### sre.reliability-incentives
- phase: operate
- ask: Do the organisation's incentives make people own reliability, or do they reward gaming a number and passing blame to another team?
- drives: How reliability and launch work are rewarded, whether engineers may change code and configuration across team lines, when operational support can be withdrawn, and career parity.
- branches:
  - if incentives are tied narrowly to launch or reliability numbers -> people game them, even with good intentions; give them room to make trade-offs instead (p. 9).
  - if operations engages only after launch -> involve reliability engineers at design time; such systems work better in production (p. 10).
  - if the structure lets teams pass blame to each other -> encourage engineers to change code and configuration where the product needs it, and support blameless postmortems (p. 10).
  - if a product is irredeemably hard to operate -> allow support to be withdrawn, which motivates developers to fix it; this makes little sense in a 20-person startup with one product (pp. 10–11).
  - if withdrawing support is too blunt -> deciding when something gets support can act like deciding whether, given good data on operational load (p. 11).
  - if reliability engineers are rated or paid differently from product developers -> aim for parity of esteem; renaming a team without changing its position achieves nothing (p. 12).
- skip when: [inferred] A team that builds and runs everything itself, with no separate operations group.
- source: Beyer et al., The Site Reliability Workbook, ch. 1 "How SRE Relates to DevOps", p. 9 (also pp. 10–12)
- evidence: "if there is a numeric measure, people will find a way to game it to bad effect"

## Added 2026-12-06 (R-193): canarying a path that acts on the outside world

The books give the danger (SRE Workbook p. 351) and feature flags (p. 338) but no recipe; the recipe comes from three public write-ups, fetched 2026-12-06 and saved in the skill's sources/ folder (not shipped): Pete Hodgson, "Feature Toggles (aka Feature Flags)", martinfowler.com [fowler-feature-toggles]; GitHub Blog, "Move Fast and Fix Things" (2015) [github-scientist]; Stripe Blog, "Online migrations at scale" (2017) [stripe-online-migrations]. Recall before reading: experiments/canary-recall/memory.md.

### sre.canary-side-effects
- phase: operate
- ask: When a change touches a path that acts on the outside world (charging a card, moving money, sending an email or a text), how will it meet real traffic before everyone gets it, given that its effects can be compensated but not rolled back?
- drives: Whether the new code first runs beside the old and is compared, or is switched on for internal users and then a small, consistent slice; where the flag and the operator's off switch sit; what "rollback" means for money already moved or messages already sent.
- branches:
  - if tempted to load-test it or copy live traffic into it -> do not: artificial load on a billing system can make it call card providers and charge real customers (p. 351; sre.test-with-copies).
  - if the new code can compute its result without acting on it -> run old and new on the same requests, return only the old result, record mismatches, and widen slowly: GitHub ran a rewritten merge path on 1% of requests, fixed every mismatch, and switched only after 24 hours at 100% with none (github-scientist).
  - if the new code's work is the outside call itself (the charge, the send) -> [inferred] a side-by-side run would act twice; compare what it would send (amount, recipient, idempotency key) without sending it, or point the candidate at the provider's test mode.
  - if the change moves money data to a new model -> dual write to old and new, backfill, move reads only after comparing old and new results in production, then move writes, then remove the old store; Stripe migrated live subscription data this way (stripe-online-migrations).
  - when real users get it -> put the change behind a flag, separate from the binary release (p. 338): on for internal users first, then a cohort of about 1% that consistently sees the new path, with an operator's switch that works without a new release (fowler-feature-toggles).
  - in every case -> [inferred] write the rollback plan as a compensation plan (refunds, a correcting message) and keep idempotency keys valid across old and new code, so a retry that lands on the other version does not act again.
- skip when: Read-only or internal-only paths, where synthetic load and copied traffic are safe (sre.test-with-copies).
- story: GitHub's rewrite of pull-request merges: the first mismatches were the old code timing out, then merge commits whose timestamps came from the file server's clock; after four days of fixes, tens of millions of merges matched and the new path went live (github-scientist).
- source: GitHub Blog, "Move Fast and Fix Things" (2015) (also Hodgson, "Feature Toggles", doc fowler-feature-toggles; Stripe, "Online migrations at scale", doc stripe-online-migrations; Beyer et al., The Site Reliability Workbook, pp. 338, 351) [doc github-scientist]
- evidence: "The core concept of Scientist experiments is that even if the new code path crashes, or gives a bad result, this will not affect users, because they always receive the result of the old code."
