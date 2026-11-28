# AWS Builders' Library cards (web sources)

Articles from https://aws.amazon.com/builders-library/<slug>/, fetched 2026-11-27 and saved as text in the skill's sources/ folder. No page numbers; cards name the article section. Written by Amazon engineers about Amazon's own systems (2019–2021); each article notes the opinions are the author's.

### bl.avoid-fallback
- phase: integrations
- ask: When a dependency fails, will the system switch to a different mechanism to get the same result (a fallback path), and how often will that path actually run before the day it is needed?
- drives: Whether alternate code paths exist at all; how they are exercised; whether failure goes back to the caller instead; whether data is pushed ahead of time so no fallback is needed.
- branches:
  - if the plan is a fallback path that only runs during failures -> Amazon almost never uses them: it is hard to test, can itself fail, often widens the outage and lengthens recovery, and hides latent bugs for months or years ("Distributed fallback").
  - instead -> make the primary path more reliable; let the caller handle the error (retry, as AWS SDKs do); push needed data to where it is used ahead of time, as EC2 instances hold IAM credentials valid for hours ("How Amazon avoids fallback").
  - if a fallback must exist -> turn it into failover: run both paths continuously in production and treat both as valid sources, so the second one is always exercised ("Convert fallback into failover").
  - dropping a feature during a failure is different from falling back; in the story below, losing shipping speeds would have been a partial outage, and the fallback made it total.
- books differ: Release It! designs fallback modes for features whose dependency is down, e.g. switching to optimistic locking when the lock manager is unavailable (see releaseit.business-rules-when-dependency-down). Amazon argues such alternate mechanisms usually make things worse unless they run all the time. Both agree on failing fast with a clear error when a feature cannot work. Chip Huyen's model gateway, by contrast, routes requests to alternative models when the primary API fails (see genai.model-gateway).
- skip when: [inferred] A single-machine application, where Amazon itself accepts letting the process crash ("Single-machine fallback").
- story: Around 2001 Amazon's web servers cached shipping-speed data and fell back to querying the supply-chain database directly if the cache failed. Months later the caches failed together, every web server hit the database, the database locked up, the whole site went down, and fulfilment centres worldwide stopped ("Distributed fallback").
- source: AWS Builders' Library, "Avoiding fallback in distributed systems" (December 2019), section "Introduction" (also "Distributed fallback", "How Amazon avoids fallback") [doc bl-fallback]
- evidence: "This article covers fallback strategies and why we almost never use them at Amazon."

### bl.static-stability
- phase: operate
- ask: If a data center or zone is lost, or a control system (autoscaling, configuration service) is impaired, does the system keep working with what it already has, or does it need to react, by launching capacity or fetching new configuration, before it recovers?
- drives: How much spare capacity runs all the time; whether recovery depends on a control plane being up during the failure; whether components keep their last known good state.
- branches:
  - if the plan is to scale up in the surviving zones after one fails -> that depends on reacting during the impairment; Amazon calls this less effective than being prepared beforehand ("Static stability").
  - if the service is a stateless fleet across three zones -> overprovision so the remaining zones can carry the full load without launching anything; with three zones that is 50 percent extra ("Static stability patterns").
  - if a dependency stops delivering updates -> keep doing what was being done before, on the last information received, rather than stopping ("Introduction").
  - [inferred] the spare capacity is the price of not needing a working control plane in the middle of an outage; compare sre.site-loss and bsrs.dependency-down.
- skip when: [inferred] Availability targets low enough that a recovery measured in tens of minutes is acceptable.
- source: AWS Builders' Library, "Static stability using Availability Zones" (December 2019), section "Introduction" (also "Static stability", "Static stability patterns", "Conclusion") [doc bl-static-stability]
- evidence: "In a statically stable design, the overall system keeps working even when a dependency becomes impaired."

### bl.shuffle-sharding
- phase: boundaries
- ask: When customers share a fleet of servers or queues, will one customer's flood or poison request take down everyone, a fixed shard of customers, or only the few resources that customer was assigned?
- drives: How customers are mapped to workers (all share all, fixed shards, or a random small subset each); how a targeted or misbehaving customer is isolated.
- branches:
  - if every worker serves every customer -> efficient and redundant, but a poison request or flood aimed at one customer can take down the whole fleet ("What is shuffle sharding?").
  - if customers are split into fixed shards -> an incident is limited to that shard, but every other customer in the same shard is hit too ("What is shuffle sharding?").
  - if each customer gets its own random combination of a few workers (shuffle sharding) -> two customers rarely share all their workers, so most customers sharing any one worker still have healthy ones. Route 53 gives each domain 4 of 2,048 virtual name servers, about 730 billion combinations, and no two domains share more than two ("Amazon Route 53 and shuffle sharding").
  - clients must retry on another of their assigned workers for this to help [inferred from the pattern].
- skip when: [inferred] Few enough tenants that each can have dedicated capacity (see saas.silo-pool-bridge).
- story: During a DDoS attack on one Route 53 customer's domain, that domain's four virtual name servers spike, no other customer notices, and the attacked customer can be moved to dedicated attack capacity ("Amazon Route 53 and shuffle sharding").
- source: AWS Builders' Library, "Workload isolation using shuffle-sharding" (December 2019), section "Amazon Route 53 and shuffle sharding" (also "What is shuffle sharding?", "Conclusion"); see saas.noisy-neighbour, releaseit.protect-critical-callers [doc bl-shuffle-sharding]
- evidence: "no customer domain will ever share more than two virtual name servers with any other customer domain"

### bl.cache-modes
- phase: data
- ask: If the cache is empty (after a deployment or restart) or unavailable, can the service behind it take the full load, and what does the system do with errors from that service?
- drives: Whether a cache is added at all; in-process vs external cache; behaviour when the cache is cold or down; caching of error responses; cache security.
- branches:
  - before adding one -> be sure the data is reused across requests and the gain in cost, latency or availability is worth the new risks; operate the cache as carefully as the rest of the fleet ("Amazon best practices and considerations").
  - if the cache is in each server's memory -> servers disagree with each other, load on the dependency still grows with fleet size, and a new or redeployed server starts empty and bursts requests at the dependency ("Local caches").
  - if the cache is a separate fleet -> those problems shrink, but the service must survive the cache being unavailable, and the cache fleet must scale without mass invalidation ("External caches", "Amazon best practices and considerations").
  - if the dependency returns errors -> make sure something is in the cache anyway (the last good value, or the error itself with its own TTL); without it, callers keep hammering a failing service ("Other considerations").
  - caches holding sensitive data need encryption in transit and at rest, and can be poisoned or used for timing attacks ("Other considerations").
- skip when: [inferred] The dependency can already serve the full load at acceptable latency and cost.
- story: Amazon's 2001 outage in bl.avoid-fallback began with every web server's cache failing at once. The library's constant-work article makes the general point: an empty or overwhelmed cache can push its full load onto the source and cause a cascading failure.
- source: AWS Builders' Library, "Caching challenges and strategies" (December 2019), section "Amazon best practices and considerations" (also "Local caches", "External caches", "Other considerations") [doc bl-caching]
- evidence: "Be skeptical of the value a cache will bring, and carefully evaluate that the benefits will outweigh the added risks"

### bl.queue-backlog
- phase: operate
- ask: When work arrives faster than consumers can process it, how long will the backlog take to clear, whose work waits behind it, and is anything still useful by the time it is processed?
- drives: Queue layout per workload; what is measured (age of the oldest message, not only errors); what happens to old messages; backpressure on producers; dead-letter queues.
- branches:
  - expect two modes -> with no backlog, latency is low; once arrivals outpace processing, latency keeps growing and clearing the backlog can take a long time ("Introduction").
  - if users care most about fresh data -> process new work first and the backlog as capacity allows (LIFO-ish), or move old messages to a separate backlog queue worked after the live one ("Sidelining old traffic").
  - if a periodic full sync (anti-entropy sweep) exists -> drop messages older than the last sweep instead of processing them ("Dropping old messages").
  - if one workload can swamp the rest -> separate queues per customer when there are few, otherwise shuffle-sharded queues, plus limits on threads per workload ("Separating workloads into separate queues", "Limiting threads").
  - if a workload builds an unreasonable backlog -> reject more of its work at the producer (backpressure), or delay it into a surge queue ("Sending backpressure upstream", "Using delay queues").
  - messages that cannot be processed go to a dead-letter queue with an alarm on any arrival; long-running work must heartbeat or it will be redelivered and processed twice in parallel ("Using dead-letter queues", "Heartbeating long-running messages"). See ddia.queue-or-log.
- skip when: [inferred] Low, steady volumes where the consumer always keeps up.
- source: AWS Builders' Library, "Avoiding insurmountable queue backlogs" (December 2019), section "Introduction" (also "Amazon's approach") [doc bl-queue-backlogs]
- evidence: "a queue-based system has two modes of operation, or bimodal behavior."

### bl.rollback-safety
- phase: operate
- ask: If a release changes how data is written or exchanged, can it still be rolled back once some hosts have written the new format, and while old and new versions run side by side?
- drives: Splitting format changes into two deployments; verifying every host took the first one; testing upgrade and downgrade on a multi-server test environment; the serialization format.
- branches:
  - if one release both reads and writes a new format -> hosts still on the old version cannot read what the new ones write, and rollback is impossible once new data exists; protocol changes are the most common reason a rollback fails ("Problems with protocol changes").
  - two-phase deployment -> first ship code that reads both formats and still writes the old one; only after it is everywhere, ship the change that writes the new format ("Two-phase deployment technique").
  - if the deploy tool counts success at a minimum number of healthy hosts -> check that every host took the first phase, or the stragglers fail in the second ("Precautions with two-phase deployments").
  - if the test environment has one server per service -> deployments there are atomic and never run two versions at once; test with several servers across zones, upgrading and downgrading ("Verifying that a change is safe for rollback").
  - avoid custom serialization formats; established ones (JSON, Protocol Buffers and others) already solve compatibility ("Best practices for serialization"). See ddia.compatibility-both-ways.
- skip when: [inferred] A single process on one machine with no persisted or exchanged data.
- source: AWS Builders' Library, "Ensuring rollback safety during deployments" (December 2019), section "Conclusion" (also "Two-phase deployment technique", "Precautions with two-phase deployments") [doc bl-rollback-safety]
- evidence: "When we discover that a change isn’t safe for rolling back, typically we can divide it into two changes"

### bl.quota-experience
- phase: operate
- ask: Beyond setting a per-customer rate limit, can customers see how close they are to it and adjust, can bursts borrow unused capacity, and can operators change throttling rules within minutes to target a specific client?
- drives: Usage visibility for customers; burst allowances; throttling rules that load dynamically; matching rules on request attributes.
- branches:
  - if quotas are set and left -> Amazon found rate-based quotas alone are not always enough; customers also need visibility, controls, burst sharing and API shapes that help them stay under quota ("Conclusion").
  - if throttling rules load only at process start -> changing them in an emergency becomes awkward; load them dynamically and change them carefully ("Quotas" discussion).
  - if a buggy or runaway client floods the service -> admission control should be able to match on user agent, URI or source address, not only the customer ID ("Quotas" discussion; see microservices.trace-every-request for named callers).
- skip when: [inferred] Internal services with a handful of known callers.
- source: AWS Builders' Library, "Fairness in multi-tenant systems" (November 2020), section "Conclusion" (also the section on quotas); see saas.noisy-neighbour, sdi.rate-limit-algorithm [doc bl-fairness]
- evidence: "implementing rate-based quotas is not always enough to provide a good customer experience"

### bl.constant-work
- phase: operate
- ask: Does a critical path do more work when more things change or when the system is under stress (event per change, retries, deltas), or the same work every cycle regardless?
- drives: Push of deltas vs periodic full state; whether the system has modes; how it behaves when many changes arrive at once.
- branches:
  - if each change triggers its own event or workflow -> a burst of changes means more work, the system slows, clients retry, and it slows further ("Reliability, constant work…", Hyperplane example).
  - constant-work alternative -> write all state to one file, and have every node fetch and load the whole file every few seconds whether or not anything changed; it then behaves the same with one change or hundreds (Hyperplane example).
  - the pattern's features: no scaling with load, no modes, and if anything less work under stress. Caches look similar but have modes: empty or overwhelmed, they can cascade a failure (see bl.cache-modes).
  - the price is doing maximum work all the time; it fits small, critical state such as configuration [inferred].
- skip when: [inferred] State too large to move in full each cycle.
- source: AWS Builders' Library, "Reliability, constant work, and a good cup of coffee" (February 2021), section on the AWS Hyperplane configuration example; see sre.config-safe-change [doc bl-constant-work]
- evidence: "Whether one load balancer changed or hundreds, it behaves the same."
