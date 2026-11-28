# Cards — System Design Interview – An Insider's Guide (2nd ed.)

Read: ch. 1 "Scale From Zero to Millions of Users", ch. 2 "Back-of-the-Envelope Estimation", ch. 3 "A Framework for System Design Interviews" (pdf pp. 5–50); the extracted text carries no printed page numbers, so every page below is a PDF page index.

### sdi.scale-and-growth
- phase: scale-and-stakes
- ask: How many people will use this at launch, and how many do you expect after 3 months, 6 months and a year?
- drives: Whether to start with everything on one machine and make that machine bigger when needed, or to design from the start for adding machines behind a load balancer.
- branches:
  - if traffic is low and expected to stay modest -> run on one server and scale it up (more CPU, more RAM); the book calls this a great option at low traffic because it is simple
  - if growth will outrun what one machine can hold -> design for adding servers (scaling out), because a single server has a hard ceiling and no failover
  - if the honest answer is "young startup" rather than "established company with millions of users" -> design for the startup's problems; the book says the right design differs between the two
  - if growth is expected -> state what would have to change at the next step up, e.g. going from 1 million to 10 million users
- skip when: Rarely skip asking, since this answer decides whether most of the other cards apply. But once the answer is "small and staying small", the book's own position is that one scaled-up server is the right design, and it names over-engineering as a red flag, so the scaling discussion should stop there. [inferred]
- source: Alex Xu, System Design Interview, ch. 3 "A Framework for System Design Interviews", pdf p. 42, 43, 49, 50; ch. 1 "Scale From Zero to Millions of Users", pdf p. 9
- evidence: "What are the anticipated scales in 3 months, 6 months, and a year?" (pdf p. 43)

### sdi.must-work-actions
- phase: what-working-means
- ask: What are the two or three things a user must be able to do for this product to count as working, described in enough detail to build?
- drives: Which flows get designed first and in depth, and the details (ordering, limits, content types) that change storage and processing.
- branches:
  - if the core actions are separable (the book's news feed: "publish a post" and "read my friends' feed") -> design them as separate flows, each with its own path through the system
  - if details are left open (ordered by time or ranked by weight? text only, or images and video too? how many friends per user?) -> pin each one down or write down an explicit assumption; the book's example settles on newest-first, media included, up to 5,000 friends
  - if a feature is not among the critical few -> leave it for later; the book says to design the most critical components first and not to go deep on any one part before the overall sketch is agreed
- skip when: When a written, agreed spec already lists the core actions and their details; even then the book warns against assuming your own assumptions are correct. [inferred]
- source: Alex Xu, System Design Interview, ch. 3 "A Framework for System Design Interviews", pdf p. 43, 44, 50
- evidence: "this approach is likely to lead you to design the wrong system" (pdf p. 43)

### sdi.relational-or-not
- phase: data
- ask: Is the data mostly records that refer to each other and get combined in queries, or mostly self-contained items that are stored and fetched whole? (relational vs. non-relational / NoSQL)
- drives: A relational (SQL) database versus a non-relational store (key-value, document, column or graph).
- branches:
  - if the data is ordinary related records and none of the conditions below apply -> relational; the book calls it the best option for most developers, with over 40 years of track record and support for joins
  - if the product needs super-low latency -> consider a non-relational store
  - if the data is unstructured, has no relations, or is only ever serialized and deserialized whole (JSON, XML, YAML) -> non-relational fits; these stores generally do not support joins
  - if the volume of data is massive -> non-relational may be the right choice
- skip when: When none of the four non-relational conditions holds; the book's default is relational, so there is nothing left to decide. [inferred]
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 8
- evidence: "For most developers, relational databases are the best option because they have been around for over 40 years" (pdf p. 8)

### sdi.read-write-ratio
- phase: data
- ask: Will this data be read much more often than it is created or changed?
- drives: Whether to add read-only copies of the database and a cache in front of it.
- branches:
  - if reads far outnumber writes -> one primary database takes every write and several read-only copies serve reads in parallel; the book says this is the usual shape, so copies usually outnumber primaries
  - if some data is read often but changed rarely -> put a cache tier in front of the database: check the cache first, and on a miss read the database and store the result in the cache
  - if that cached data must survive a restart -> keep it in a durable store as well; a cache lives in memory and loses everything when it restarts
  - if writes dominate -> read copies add no write capacity, because every insert, update and delete must still go to the primary
- skip when: When one database comfortably carries the expected reads; replicas and caches then bring their own staleness and sync problems without a speed gain. [inferred]
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 12, 15
- evidence: "Most applications require a much higher ratio of reads to writes" (pdf p. 12)

### sdi.downtime-budget
- phase: scale-and-stakes
- ask: How much downtime a year can the business accept? (availability; an SLA if it is promised to customers)
- drives: How much redundancy to build: a second copy and automatic failover for the web servers, the database and the cache, or none. For scale, the book's table puts 99% uptime at about 3.65 days of downtime a year, 99.9% at about 8.77 hours and 99.99% at about 53 minutes; the big cloud providers promise 99.9% or more.
- branches:
  - if a full outage whenever one machine fails is acceptable -> a single server is fine; it has no failover, so when it goes down the whole product goes with it
  - if the web tier must stay up -> run two or more web servers behind a load balancer; when one fails its traffic moves to the others, and more servers can be added as load grows
  - if the data must stay available and survive losing a machine or a site -> replicate the database; when the primary dies, a replica is promoted to take its place
  - if a cache sits in the request path -> one cache server is a single point of failure; run several across data centers and overprovision memory
- skip when: Prototypes and internal tools where an hour of outage costs only inconvenience; redundancy at every tier is then cost without benefit. [inferred]
- story: Promoting a replica sounds automatic, but the book notes that in production the replica may be behind the old primary, and the missing data has to be recovered by running data-recovery scripts.
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 9, 10, 12, 13, 16; ch. 2 "Back-of-the-Envelope Estimation", pdf p. 38
- evidence: "If one server goes down, the website/app goes down with it completely." (pdf p. 9)

### sdi.where-session-lives
- phase: boundaries
- ask: Where will the system remember a signed-in user between one request and the next? (stateful vs. stateless web tier)
- drives: Whether per-user state such as the login session lives on the web server that happened to serve the user, or in a shared store that any server can read.
- branches:
  - if state stays on the serving machine -> all of a user's requests must return to that same server (sticky sessions); adding or removing servers becomes much harder, and so does surviving a server failure
  - if state lives in a shared store (a relational database, Memcached/Redis, or NoSQL) -> any web server can answer any request, and servers can be added or removed automatically as traffic changes (autoscaling)
  - if the shared store must grow with the user base -> the book picks NoSQL for it because it is easy to scale
- skip when: When there will only ever be one web server, so a request has nowhere else to land. [inferred]
- story: In the book's stateful example, user A's session lives on server 1; a request from A that reaches server 2 fails authentication because server 2 has never seen that session.
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 20, 21, 22
- evidence: "The issue is that every request from the same client must be routed to the same server." (pdf p. 20)

### sdi.slow-work
- phase: boundaries
- ask: Is there work that takes a long time and does not have to finish before the user gets a response? (asynchronous processing via a message queue)
- drives: Whether to put a durable queue between the servers that accept requests and a separate pool of workers that do the slow work.
- branches:
  - if yes (the book's case: cropping, sharpening or blurring a user's photo) -> web servers post a job to the queue and move on; workers pick jobs up and do them in the background
  - if the backlog grows -> add workers; if the queue sits mostly empty -> remove some; the accepting side and the working side scale separately
  - if either side may be down while the other is up -> the queue absorbs it: producers keep posting while workers are unavailable, and workers keep reading while producers are down
- skip when: When every operation finishes quickly inside the request and there is never a backlog to buffer; the queue is then one more component with nothing to do. [inferred]
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 25, 26
- evidence: "Photo processing workers pick up jobs from the message queue and asynchronously perform photo customization tasks." (pdf p. 25)

### sdi.peak-load-and-storage
- phase: scale-and-stakes
- ask: Roughly how big will this get, in requests per second at the busiest hour and in total stored data over the years you keep it? (back-of-the-envelope estimation)
- drives: Whether the sketched design fits: how many servers, what kind of storage, and which kind of data dominates the size.
- branches:
  - if you know the users, the share active each day, actions per user per day, item size and retention -> multiply through; the book's Twitter-like example (numbers made up for the exercise) turns 300M monthly users, half active daily, 2 posts each into about 3,500 posts per second, and takes peak as twice that, about 7,000
  - if some items carry media -> media dominates storage, about 1 MB per item against 140 bytes of text; with 10% of posts carrying media the example needs about 30 TB a day
  - if data is kept for years -> multiply by the retention period; 30 TB a day for 5 years is about 55 PB, far past any single machine
  - if the inputs are uncertain -> round hard, write the assumptions down and label every unit; the book says precision is not expected and the process matters more than the result
- skip when: When the product is plainly small (hundreds or a few thousand users); a one-line sanity check is enough and a detailed estimate will not change the design. [inferred]
- source: Alex Xu, System Design Interview, ch. 2 "Back-of-the-Envelope Estimation", pdf p. 39, 40; ch. 3 "A Framework for System Design Interviews", pdf p. 44
- evidence: "Do back-of-the-envelope calculations to evaluate if your blueprint fits the scale constraints." (pdf p. 44)

### sdi.outgrow-one-database
- phase: data
- ask: Will the data, or the traffic against it, ever be too much for the largest single database server you could buy? (sharding)
- drives: Whether to keep one database and make it bigger, or split the data across several databases by a key, and which key to split on.
- branches:
  - if it fits on one large server -> scale that server up; the book notes database servers with 24 TB of RAM exist, and that Stack Overflow in 2013 served over 10 million monthly unique visitors from one master database. The costs are a hardware ceiling, a single point of failure, and expensive machines
  - if it will not fit -> shard: every shard has the same tables but different rows, assigned by a key such as user ID; pick a key that spreads data evenly, or some shards fill early and the data has to be re-split and moved
  - if a few users or items will draw far more traffic than the rest -> their shard overloads; the book suggests giving each such key its own shard, possibly split further
  - if queries combine data that will land on different shards -> joins across shards are hard; denormalize so a query reads a single table
- skip when: When the data and query load fit comfortably on one powerful database server; the Stack Overflow example suggests that bar is higher than it first seems. [inferred]
- story: The book's celebrity problem: if the data for Katy Perry, Justin Bieber and Lady Gaga lands on the same shard, a social app's reads overwhelm that one shard.
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 28, 29, 30
- evidence: "stackoverflow.com in 2013 had over 10 million monthly unique visitors, but it only had 1 master database" (pdf p. 28)

### sdi.how-stale
- phase: data
- ask: How out of date can the information a user sees be before it causes a real problem?
- drives: Cache expiry times, and how carefully the cache and the database must be kept in step.
- branches:
  - if some staleness is acceptable -> set a longer cache expiry, though not so long that users see clearly stale data
  - if data must be close to current -> set a shorter expiry, accepting that too short makes the system reload from the database constantly
  - if cache and database must agree -> expect drift, because an update to each is not one transaction; across several regions keeping them in sync is hard (the book points to Facebook's "Scaling Memcache" paper)
- skip when: When nothing is cached or copied and every read goes to the one database, so there is no second copy to fall behind. [inferred]
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 15, 16
- evidence: "Inconsistency can happen because data-modifying operations on the data store and cache are not in a single transaction." (pdf p. 15)

### sdi.static-files-far-users
- phase: other
- ask: Will users far from your servers download many unchanging files such as images, video, scripts or stylesheets? (content delivery network, CDN)
- drives: Whether static files are served from a network of geographically spread servers instead of your own web servers, and the expiry rules for those files.
- branches:
  - if yes -> serve static files from a CDN; the server nearest each user delivers them, pages load faster, and your web servers stop serving those files
  - if some files are rarely requested -> keep them off the CDN; transfer in and out is billed, and rarely used files gain little
  - if content is time-sensitive or must change before it expires -> choose the expiry carefully, and replace files early through the vendor's invalidation API or by adding a version to the URL (image.png?v=2)
  - if the CDN goes down -> clients should notice and fetch the files from your own servers instead
- skip when: For rarely requested files, per the book. Also when users sit close to one server location and there is little static content to serve. [inferred]
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 17, 18, 19
- evidence: "Caching infrequently used assets provides no significant benefits so you should consider moving them out of the CDN." (pdf p. 18)

### sdi.lose-a-data-center
- phase: integration-failure
- ask: Must the product keep serving users if an entire data center goes offline? (multi-data-center setup)
- drives: Whether to run in more than one data center, with location-based routing and data copied between the sites.
- branches:
  - if yes -> route each user to the nearest data center by location (geoDNS), split traffic between the sites in normal operation, and send all traffic to the healthy site during an outage
  - if each region's users read local databases or caches -> copy data between data centers, or a failover can send users to a site that does not have their data; the book cites Netflix's asynchronous multi-region replication
  - if there are several sites -> test the product from each location, and rely on automated deployment to keep the sites consistent
  - if users are spread internationally -> the book adds data centers for availability and a better experience across wide geography; note that sending data between regions takes time (ch. 2)
- skip when: When users are in one region and the business can live with a rare full-site outage; the book only reaches for multiple data centers once the site has many international users. [inferred]
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 22, 23, 24; ch. 2 "Back-of-the-Envelope Estimation", pdf p. 37
- evidence: "In failover cases, traffic might be routed to a data center where data is unavailable." (pdf p. 24)

### sdi.health-numbers
- phase: other
- ask: Which numbers will tell you, day to day, that the system is healthy and the business is working? (logging, metrics, automation)
- drives: How much to invest up front in centralized error logs, metrics, and automated build, test and deploy.
- branches:
  - if it is a small site on a few servers -> logs, metrics and automation are good practice but not a necessity
  - if it serves a large business -> they become essential: collect error logs in one searchable place, and track machine metrics (CPU, memory, disk I/O), whole-tier metrics (the database tier, the cache tier) and business metrics (daily active users, retention, revenue)
  - if the system grows big and complex -> check every code check-in automatically (continuous integration) and automate build, test and deploy
- skip when: A small website running on a few servers, per the book: there it is good practice, not a necessity.
- source: Alex Xu, System Design Interview, ch. 1 "Scale From Zero to Millions of Users", pdf p. 26; ch. 3 "A Framework for System Design Interviews", pdf p. 49
- evidence: "logging, metrics, and automation support are good practices but not a necessity." (pdf p. 26)

## Added 2026-11-27 (R-013, batch 1): ch. 4 "Design a Rate Limiter" (pdf pp. 51–69), ch. 5 "Design Consistent Hashing" (pdf pp. 71–85), read in full.

### sdi.rate-limit-algorithm
- phase: integrations
- ask: Where will excess requests be limited (client, server, middleware or API gateway), and with which algorithm, given whether short bursts should be allowed?
- drives: Placement of rate limiting, the algorithm and its parameters, and how many separate limits (buckets) exist per user, endpoint or IP.
- branches:
  - if limiting is done in the client -> it can be forged and you may not control the client; limit on the server or in middleware (p. 53).
  - if an API gateway already handles authentication and similar -> add rate limiting there; if engineering time is short, a commercial gateway beats building one; if you need full control of the algorithm, build it server-side (p. 54).
  - if short bursts are acceptable -> token bucket (used by Amazon and Stripe): simple and memory-efficient, but bucket size and refill rate are hard to tune; keep separate buckets per endpoint, per IP, or one global bucket (pp. 55–57).
  - if downstream needs a steady rate -> leaking bucket (Shopify): a queue drained at a fixed rate; a burst fills it with old requests and newer ones get limited (p. 58).
  - if using fixed time windows -> bursts at the edges let through up to twice the limit (5 per minute allowed 10 in a minute straddling the boundary) (p. 59).
  - if precision matters most -> sliding-window log is exact but stores every timestamp, even for rejected requests (pp. 60–61).
  - if memory matters and an approximation is fine -> sliding-window counter; Cloudflare measured only 0.003% of 400 million requests wrongly allowed or limited (p. 62).
  - if traffic spikes suddenly (flash sales) -> an algorithm that allows bursts, such as token bucket, fits (p. 68).
- skip when: [inferred] Internal services with a handful of trusted callers and no cost per call.
- source: Xu, System Design Interview 2E, ch. 4 "Design a Rate Limiter", pdf p. 59 (also pdf pp. 51, 53–58, 60–62, 68)
- evidence: "a burst of traffic at the edges of time windows could cause more requests than allowed quota to go through"

### sdi.rate-limit-distributed
- phase: integrations
- ask: Where do rate-limit counters live, how do many servers update them without races, and what does a throttled client see and do?
- drives: An in-memory counter store with expiry, atomic increments, rule configuration, response headers, and monitoring of the limits.
- branches:
  - if counters are kept in the database -> disk is too slow; use an in-memory store with expiry (Redis INCR and EXPIRE) (p. 62).
  - if servers read, check and then increment -> concurrent requests undercount; use atomic operations (a Lua script or sorted sets) rather than locks, which slow the system badly (p. 66).
  - if several rate-limiter servers run -> share counters in a central store; sticky sessions are neither scalable nor flexible (pp. 66–67).
  - if rules change -> keep them in configuration files that workers load into a cache, as in Lyft's open-source limiter (e.g. 5 marketing messages per day, 5 logins per minute) (pp. 64–65).
  - if a request is limited -> return HTTP 429 with headers for the remaining allowance, the limit, and when to retry; some requests (orders during overload) can be queued for later instead of dropped (pp. 64–65).
  - if users are far from the data centre -> limit at edge locations and synchronise counters with eventual consistency (pp. 67–68).
  - if the limiter's cache fails -> the requirement is that the rest of the system keeps working (p. 52).
  - if the limits are live -> monitor whether rules drop valid requests (too strict) or fail during spikes, and adjust (p. 68).
- skip when: [inferred] A single-server deployment, where an in-process counter is enough.
- source: Xu, System Design Interview 2E, ch. 4 "Design a Rate Limiter", pdf p. 66 (also pdf pp. 52, 62, 64–65, 67–69)
- evidence: "Locks are the most obvious solution for solving race condition. However, locks will significantly slow down the system."

### sdi.consistent-hashing
- phase: data
- ask: When data or cache keys are spread across servers, how much has to move when a server is added or removed, and how evenly is the load shared?
- drives: The key-to-server mapping, the number of virtual nodes, and how data is rebalanced.
- branches:
  - if keys are placed with hash(key) mod N -> changing N moves most keys, not just the departed server's, causing a storm of cache misses (pp. 73–74).
  - if using consistent hashing (servers and keys on a hash ring, each key going to the next server clockwise) -> only about k/n keys move when the pool changes (pp. 75–78).
  - if each server sits at a single point on the ring -> partitions end up uneven and keys can pile onto one server; give each server many virtual nodes; 100 to 200 per server brought the spread to roughly 10% to 5% of the mean, at the cost of more metadata (pp. 79–82).
  - if a server joins or leaves -> only the keys between it and the previous server on the ring are affected (pp. 82–83).
  - if a few keys are very hot (celebrity accounts on one shard) -> spreading data more evenly reduces the hotspot (p. 85).
- skip when: [inferred] A fixed pool of servers that never changes size, or a single database.
- story: Amazon's Dynamo, Apache Cassandra, Discord, Akamai's CDN and Google's Maglev load balancer all use consistent hashing (p. 85).
- source: Xu, System Design Interview 2E, ch. 5 "Design Consistent Hashing", pdf p. 74 (also pdf pp. 73, 75–85)
- evidence: "most keys are redistributed, not just the ones originally stored in the offline server"

## Added 2026-11-27 (R-013, batch 2): ch. 6 "Design a Key-Value Store" (pdf pp. 87–108), ch. 7 "Design a Unique ID Generator in Distributed Systems" (pdf pp. 110–117), ch. 8 "Design a URL Shortener" (pdf pp. 119–130), read in full.

### sdi.cap-choice
- phase: data
- ask: When the network splits replicas apart, should the store refuse requests to stay consistent, or keep answering and accept that some answers will be stale?
- drives: Whether writes block or proceed during a partition, the error users see, and how replicas catch up afterwards.
- branches:
  - if hoping to have consistency and availability together -> a real network will partition, so a distributed store must tolerate partitions and choose between the other two (pp. 90–91).
  - if correctness matters more than answering (a bank balance) -> choose consistency: block writes to the cut-off replicas and return errors until the partition heals (p. 92).
  - if answering matters more -> choose availability: keep accepting reads (possibly stale) and writes, and sync the cut-off replica once the partition is resolved (p. 92).
- skip when: [inferred] Data on a single machine, with no replicas to disagree.
- source: Xu, System Design Interview 2E, ch. 6 "Design a Key-Value Store", pdf p. 91 (also pdf pp. 90, 92)
- evidence: "Since network failure is unavoidable, a distributed system must tolerate network partition."

### sdi.quorum-tuning
- phase: data
- ask: With data copied to N replicas, how many must acknowledge a write (W) and how many must answer a read (R), and where do the replicas live?
- drives: Replication factor, read and write quorums, the consistency model, and replica placement across data centres.
- branches:
  - if W or R is 1 -> the operation returns fast, after any one replica; above 1 it waits for the slowest replica it needs (p. 95).
  - if W + R > N (typically N = 3, W = R = 2) -> every read overlaps the latest write, so strong consistency holds; with W + R ≤ N it doesn't (pp. 95–96).
  - if reads must be fast -> R = 1, W = N; if writes must be fast -> W = 1, R = N (p. 96).
  - if the system must stay highly available -> strong consistency blocks operations while replicas agree; Dynamo and Cassandra choose eventual consistency and let clients reconcile conflicting values (p. 96).
  - if replicas are chosen by walking the hash ring -> skip virtual nodes belonging to a server already chosen, and put replicas in different data centres, because nodes in one data centre tend to fail together (p. 94).
- skip when: [inferred] A single primary database with synchronous standby, where the database already decides.
- source: Xu, System Design Interview 2E, ch. 6 "Design a Key-Value Store", pdf p. 95 (also pdf pp. 94, 96)
- evidence: "The configuration of W, R and N is a typical tradeoff between latency and consistency."

### sdi.replica-conflicts-and-failures
- phase: data
- ask: How will replicas detect and resolve conflicting writes, decide that a node is down, and catch up after short and long outages?
- drives: Versioning (vector clocks), failure detection (gossip), temporary failover (sloppy quorum, hinted handoff), anti-entropy (Merkle trees), and the storage write and read paths.
- branches:
  - if two replicas accept conflicting writes -> keep each change as a version with a vector clock to tell ancestors from conflicts; this pushes resolution logic into clients, and the clocks must be truncated as they grow (Amazon reports no trouble from that) (pp. 97–99).
  - if one node reports another as down -> require at least two independent sources; gossip heartbeats scale better than every node pinging every other (pp. 99–101).
  - if a node is briefly unavailable -> use the first W and R healthy nodes (sloppy quorum) and hand data back when it returns (hinted handoff) (p. 101).
  - if a replica is lost for good -> resync with Merkle trees so the data transferred is proportional to the differences, not the total; one setup used a million buckets for a billion keys (pp. 102–103).
  - if a whole data centre can fail -> replicate across data centres (p. 103).
  - if designing the storage node -> writes go to a commit log, then an in-memory table, flushed to sorted files on disk; reads check memory, then a Bloom filter to find which files may hold the key (pp. 105–107).
- skip when: [inferred] Single-leader replication, where the leader orders all writes and conflicts cannot arise.
- source: Xu, System Design Interview 2E, ch. 6 "Design a Key-Value Store", pdf p. 99 (also pdf pp. 97–98, 100–107)
- evidence: "it is insufficient to believe that a server is down because another server says so"

### sdi.unique-ids
- phase: data
- ask: How will many servers generate unique IDs, and must those IDs be numeric, fit in 64 bits, and sort by creation time?
- drives: The ID scheme (database auto-increment, UUID, ticket server, time-based IDs such as Snowflake), clock handling, and ID-generator availability.
- branches:
  - if using one database's auto-increment -> it doesn't scale across servers or data centres (p. 110).
  - if each database steps its counter by the number of servers -> IDs don't increase with time across servers, and adding or removing servers breaks the scheme (p. 112).
  - if using UUIDs -> no coordination is needed and they scale with the servers, but they are 128 bits, not time-ordered, and may be non-numeric (pp. 112–113).
  - if using a central ticket server (Flickr) -> simple numeric IDs for small and medium systems, but a single point of failure, and running several brings synchronisation problems (pp. 113–114).
  - if IDs must be 64-bit, numeric and time-sortable at scale -> split them: 1 sign bit, 41 bits of milliseconds since a custom epoch (about 69 years), 5 bits data centre, 5 bits machine, 12 bits sequence (4,096 per millisecond per machine) (pp. 114–116).
  - if data-centre and machine IDs are set at start-up -> review any change carefully, since a mistake causes duplicate IDs; keep server clocks synchronised (NTP) and the generator highly available (pp. 115, 117).
- skip when: [inferred] A single database with modest write volume, where its own sequence is enough.
- source: Xu, System Design Interview 2E, ch. 7 "Design a Unique ID Generator in Distributed Systems", pdf p. 110 (also pdf pp. 112–117)
- evidence: "auto_increment does not work in a distributed environment because a single database server is not large enough"

### sdi.short-codes
- phase: data
- ask: When the system hands out short codes or links that point at something longer, how are codes generated, how long must they be, and how do redirects behave?
- drives: Code length, generation method, de-duplication, redirect status code, caching, and abuse limits.
- branches:
  - if sizing the code -> pick the smallest length n where 62^n covers the expected total (365 billion URLs over 10 years needs 7 characters, about 3.5 trillion) (pp. 124–125).
  - if generating codes by hashing -> truncating a hash to 7 characters causes collisions; resolving them means a database check per request, which a Bloom filter can speed up (pp. 125–126).
  - if generating codes from a unique ID -> convert the ID to base 62; no collisions are possible (pp. 126–128).
  - if the same long URL is submitted again -> look it up and return the existing short code (p. 128).
  - if redirecting -> a 301 (permanent) lets browsers cache it and cuts server load; a 302 (temporary) sends every click through the service, so clicks and their sources can be tracked (p. 122).
  - if reads far outnumber writes -> cache the mapping in front of the database (p. 129).
  - if anyone can create links -> rate-limit creation to stop floods of requests (p. 130).
- skip when: [inferred] Internal identifiers that users never type or share.
- source: Xu, System Design Interview 2E, ch. 8 "Design a URL Shortener", pdf p. 122 (also pdf pp. 124–130)
- evidence: "302 redirect is a better choice as it can track click rate and source of the click more easily"

## Added 2026-11-27 (R-013, batch 3): ch. 9 "Design a Web Crawler" (pdf pp. 132–149, full), ch. 10 "Design a Notification System" (pdf pp. 151–164; pp. 157, 158, 160–164 read, the rest seen in [E-014]), ch. 11 "Design a News Feed System" (pdf pp. 166–176, full).

### sdi.fetch-from-many-hosts
- phase: integrations
- ask: When the system must fetch from many outside hosts it doesn't control (crawling, syncing, scraping, polling partners), how does it order the work, avoid overwhelming any one host, and keep what it fetched fresh?
- drives: Per-host queues, prioritisation, recrawl scheduling, frontier storage, and respect for each host's published rules.
- branches:
  - if workers pull from one shared FIFO queue -> most links point back to the same host, so parallel workers flood it, which the host may treat as a denial-of-service attack; route each host's URLs to its own queue, served one request at a time with a delay (pp. 140–142).
  - if some targets matter more -> score them (PageRank, traffic, update frequency) into priority queues picked with a bias towards high priority; prioritisation in front, per-host politeness behind (pp. 142–143).
  - if fetched data goes stale -> recrawl based on each page's update history, and important pages first and more often, rather than recrawling everything (pp. 144–145).
  - if the backlog holds hundreds of millions of items -> keep most on disk with in-memory buffers for enqueue and dequeue, flushed periodically (p. 145).
  - if the host publishes rules (robots.txt) -> check and obey them, caching the file and refreshing it periodically (p. 145).
  - if spreading work across servers -> partition the URL space so each downloader owns a subset, and place servers near the hosts they fetch from (pp. 145–146).
- skip when: [inferred] A handful of trusted partner APIs with their own rate limits and SLAs.
- source: Xu, System Design Interview 2E, ch. 9 "Design a Web Crawler", pdf p. 141 (also pdf pp. 140, 142–146)
- evidence: "Generally, a web crawler should avoid sending too many requests to the same hosting server within a short period."

### sdi.crawler-robustness
- phase: integrations
- ask: When ingesting content from an uncontrolled source such as the open web, how will the system cope with duplicates, endless traps, slow or dead hosts, malformed input and its own crashes?
- drives: Content and URL de-duplication, trap limits, timeouts, DNS caching, checkpointed state, input validation, and pluggable modules.
- branches:
  - if the same content arrives under different addresses -> compare hashes rather than full documents; about 29% of web pages are duplicates (pp. 137, 147).
  - if already-seen items could be queued again -> keep a "seen" set (a Bloom filter or hash table), or load rises and loops can become infinite (p. 138).
  - if a source generates endless items (a directory structure that repeats forever) -> cap URL length, watch for hosts with abnormally many pages, and exclude or filter them by hand; no automatic answer fits all (pp. 147–148).
  - if hosts respond slowly or not at all -> set a short maximum wait and move on (p. 146).
  - if DNS lookups block worker threads (10–200 ms each) -> keep a DNS cache refreshed periodically (p. 146).
  - if a long run is interrupted -> save crawl state and data so it can resume; handle exceptions without crashing, and validate data (pp. 146–147).
  - if pages build their links with JavaScript -> render them on the server before parsing (p. 149).
  - if new content types are expected -> add downloaders and processors as plug-in modules rather than redesigning (p. 147).
- skip when: [inferred] Ingesting from trusted, schema-checked internal sources.
- source: Xu, System Design Interview 2E, ch. 9 "Design a Web Crawler", pdf p. 137 (also pdf pp. 138, 146–149)
- evidence: "29% of the web pages are duplicated contents"

### sdi.notification-pipeline
- phase: integrations
- ask: When many services must notify users by push, SMS and email, how is sending organised so that nothing is lost, users aren't overwhelmed, and providers can be swapped?
- drives: Notification servers behind an internal API, queues and workers per channel, a notification log, deduplication, templates, opt-in settings, per-user limits, retries and queue monitoring.
- branches:
  - if one notification server does everything -> it is a single point of failure, hard to scale and a bottleneck; separate the database and cache, run several servers, and put message queues and workers between them and the providers (pp. 157–158).
  - if anyone can call the send API -> restrict it to internal or verified callers (appKey/appSecret for push), and validate addresses and numbers first (pp. 158, 161).
  - if providers may change or be unavailable in a market (FCM isn't available in China) -> keep the integration easy to plug in and out (p. 157).
  - if a notification must not be lost -> persist it in a notification log and retry from the queue, alerting developers if failures persist (pp. 160–161).
  - if the same notification can arrive twice -> drop events whose event ID was already seen; exactly-once delivery is not possible (p. 160).
  - if users get too many -> check their per-channel opt-in before every send and cap notifications per user, or they will switch notifications off entirely (p. 161).
  - if messages share a format -> use templates with parameters for consistency and fewer errors (p. 161).
  - if queues grow -> watch the number of queued notifications and add workers (p. 161).
- skip when: [inferred] One application sending a few transactional emails through a single provider.
- source: Xu, System Design Interview 2E, ch. 10 "Design a Notification System", pdf p. 160 (also pdf pp. 157–158, 161)
- evidence: "Notifications can usually be delayed or re-ordered, but never lost."

### sdi.fanout
- phase: data
- ask: When one write must appear in many readers' views (feeds, timelines, inboxes), is the work done when it is written (push) or when it is read (pull), and how are accounts with huge audiences handled?
- drives: Fanout model, fanout workers behind a queue, what the per-reader cache stores, how much of it is kept, and cache layering.
- branches:
  - if pushing at write time -> feeds are real-time and fast to read, but writers with many followers are slow to fan out (the hotkey problem), and work is wasted on inactive readers (p. 172).
  - if pulling at read time -> nothing is wasted and there is no hotkey problem, but reads are slow (p. 172).
  - if both matter -> push for most users and let followers pull from celebrity accounts; spread hot keys with consistent hashing (p. 172).
  - if building per-reader caches -> store only IDs with a configurable length limit (most people read only the latest), and hydrate users and posts from their own caches at read time (pp. 173, 175).
  - if users mute others or share selectively -> apply those filters during fanout (p. 173).
  - if posting is open to all users -> require authentication and rate-limit posting to stop spam (pp. 171–172).
  - if caching -> layer it: feed IDs, content (with a hot tier), social graph, user actions, counters; serve media from a CDN (pp. 174–175).
- skip when: [inferred] Small audiences where a query at read time is fast enough.
- story: Twitter's move from read-time timeline queries to write-time fanout and then to a hybrid for high-follower accounts is the same trade-off (see ddia.load-shape).
- source: Xu, System Design Interview 2E, ch. 11 "Design a News Feed System", pdf p. 172 (also pdf pp. 171, 173–175)
- evidence: "We adopt a hybrid approach to get benefits of both approaches and avoid pitfalls in them."

## Added 2026-11-27 (R-013, batch 4): ch. 12 "Design a Chat System" (pdf pp. 178–198), ch. 13 "Design a Search Autocomplete System" (pdf pp. 200–218), read in full.

### sdi.server-push
- phase: integrations
- ask: When the server must push updates to clients the moment they happen (chat, live status, collaborative edits), which transport carries them, and how are the long-lived connections placed, tracked and recovered?
- drives: Polling vs long polling vs WebSocket, which services hold state, connection assignment (service discovery), connection capacity, and presence detection.
- branches:
  - if clients poll on a timer -> most answers are "nothing new", wasting server resources (p. 180).
  - if using long polling -> the message may land on a different stateless server from the waiting client, the server can't tell when a client has gone, and quiet users still reconnect after every timeout (p. 182).
  - if using WebSocket -> one persistent two-way connection that starts as HTTP and passes firewalls on ports 80/443; use it for sending as well as receiving, and manage connections carefully on the server (p. 183).
  - if the rest of the product is request/response (sign-up, profile) -> keep it as stateless HTTP behind a load balancer; only the connection service holds state (pp. 184–185).
  - if clients must be spread across connection servers -> use service discovery (e.g. ZooKeeper) to assign a server by location and capacity, and to reassign clients when a server dies (pp. 190, 198).
  - if sizing -> about 1 million concurrent connections at roughly 10 KB each fits in 10 GB on one box in theory, but one server is a single point of failure (p. 185).
  - if showing online status -> mark users offline only after missed heartbeats (e.g. a heartbeat every 5 seconds, offline after 30 without), not on every brief disconnect; publish changes per friend pair, and for very large groups fetch status only when a member opens the group (pp. 195–197).
- skip when: [inferred] Updates that can tolerate minutes of delay, where periodic polling is simpler.
- source: Xu, System Design Interview 2E, ch. 12 "Design a Chat System", pdf p. 182 (also pdf pp. 180, 183–185, 190, 195–198)
- evidence: "WebSocket is the most common solution for sending asynchronous updates from server to client."

### sdi.message-storage-and-sync
- phase: data
- ask: How are messages (or any append-only per-conversation stream) stored, ordered, and delivered to every device and group member, including those who are offline?
- drives: The store for profile data vs message history, partition key, how message IDs are generated, per-device sync state, and per-recipient inboxes.
- branches:
  - if storing profiles, settings and friend lists -> a relational database with replication and sharding (p. 187).
  - if storing chat history -> the volume is huge (Messenger and WhatsApp processed 60 billion messages a day), recent messages are read most, search and jump-to-message need random access, and reads roughly equal writes for one-to-one chat; a key-value store fits (HBase at Facebook Messenger, Cassandra at Discord) (p. 187).
  - if ordering messages -> use a message ID, not a creation timestamp, since two messages can share a timestamp; a sequence local to each conversation is enough and easier than a global generator (pp. 187–189).
  - if storing group messages -> make the conversation ID the partition key, since every group query is within one conversation (p. 188).
  - if a user has several devices -> each device keeps the highest message ID it has and fetches anything newer (p. 192).
  - if delivering to a small group -> copy each message into every member's inbox queue so clients check only their own; WeChat caps groups at 500, and this doesn't suit large groups (p. 193).
  - if the recipient is offline -> store the message and send a push notification (p. 191).
- skip when: [inferred] Low-volume messaging where one relational table with an index is enough.
- source: Xu, System Design Interview 2E, ch. 12 "Design a Chat System", pdf p. 187 (also pdf pp. 188–193)
- evidence: "We cannot rely on created_at to decide the message sequence because two messages can be created at the same time."

### sdi.precompute-top-k
- phase: data
- ask: When users need instant answers drawn from a large, slowly changing aggregate (top suggestions, rankings, leaderboards), what is precomputed, how often is it rebuilt, and how is it served and split across servers?
- drives: The precomputed structure, the rebuild pipeline (logs, aggregation, workers), caching layers including the browser, sampling, a filter layer, and the sharding scheme.
- branches:
  - if answers must appear while the user types -> aim for about 100 ms or the interface stutters; a request per keystroke is about 24,000 queries per second for 10 million daily users (pp. 201–202).
  - if computing top results with a query over a frequency table -> it becomes the bottleneck as data grows (p. 205).
  - if using a prefix tree (trie) -> cap the prefix length and cache the top k results at every node, making lookups constant-time at the cost of space (pp. 209–210).
  - if updating the structure on every query -> it slows serving and is unnecessary; log raw events, aggregate them (weekly, or more often for real-time products), rebuild with workers, and swap in the new version (pp. 210–212, 215).
  - if results change slowly -> serve from an in-memory cache in front of the store, and let browsers cache responses (Google caches suggestions privately for an hour) (pp. 214–215).
  - if logging every request costs too much -> sample one in N (p. 215).
  - if some results must never appear -> filter them in front of the cache and delete them from the source asynchronously so the next rebuild excludes them (p. 216).
  - if sharding by first letter -> far more queries start with "c" than "x"; split by historical distribution using a shard-map lookup (pp. 216–217).
  - if trending items must appear within minutes -> weekly rebuilds are too slow; this needs streaming and more weight on recent data (p. 218).
- skip when: [inferred] Small datasets where a direct query answers within the latency budget.
- source: Xu, System Design Interview 2E, ch. 13 "Design a Search Autocomplete System", pdf p. 209 (also pdf pp. 201–202, 205, 210–218)
- evidence: "Trading space for time is well worth it as fast response time is very important."

## Added 2026-11-27 (R-013, batch 5): ch. 14 "Design YouTube" (pdf pp. 220–242), ch. 15 "Design Google Drive" (pdf pp. 244–262), read in full. Ch. 16 is a reading list and was not carded.

### sdi.upload-pipeline
- phase: integrations
- ask: How do large user uploads (video, images, documents) get in, get processed, and become available: through your servers or straight to storage, whole or in chunks, processed in one step or as a pipeline?
- drives: Use of managed blob storage and CDN, signed upload URLs, chunked and resumable uploads, a processing pipeline of tasks with queues between stages, and error handling per stage.
- branches:
  - if considering building storage or a CDN -> don't; Netflix uses Amazon's cloud and Facebook uses Akamai's CDN (p. 223).
  - if clients upload through your API servers -> instead have the API issue a pre-signed URL (S3) or shared access signature (Azure) so clients upload straight to the right place in storage, and only authorised users can (pp. 238–239).
  - if files are large or connections unreliable -> split uploads into chunks so they can run in parallel and resume after failure, with the server splitting for old clients that can't (pp. 236, 241).
  - if users are global -> accept uploads at locations near them, using the CDN as upload centres (pp. 236–237).
  - if each upload needs several processing steps that vary by customer (inspection, encodings, thumbnails, watermarks) -> describe them as a graph of tasks from configuration, scheduled onto workers by priority, with intermediate data kept so failed steps can be retried (pp. 229–236).
  - if each stage waits on the previous one -> put message queues between stages so they run in parallel (pp. 237–238).
  - if processing completes later -> record completion events in a queue whose workers update metadata; update metadata in parallel with the upload (pp. 224–227).
  - if something fails -> retry recoverable errors a few times and then return an error code; stop at once on non-recoverable ones such as a malformed file (p. 240).
- skip when: [inferred] Small uploads (avatars, small attachments) that fit comfortably in one API request.
- source: Xu, System Design Interview 2E, ch. 14 "Design YouTube", pdf p. 223 (also pdf pp. 224–241)
- evidence: "Building scalable blob storage or CDN is extremely complex and costly."

### sdi.cdn-cost
- phase: scale-and-stakes
- ask: When the system serves large media, what will content delivery cost, and which content actually needs the CDN?
- drives: The bandwidth cost estimate, which items are served from the CDN vs your own storage, which versions are pre-processed, regional placement, and content protection.
- branches:
  - if estimating -> 5 million daily users watching 5 videos of 300 MB at $0.02 per GB comes to about $150,000 a day in CDN transfer (p. 222).
  - if popularity is long-tailed (a few items get most views) -> serve only the popular items from the CDN and the rest from your own high-capacity storage servers (p. 239).
  - if many items are rarely viewed -> keep fewer pre-encoded versions and encode short ones on demand; send region-specific content only to its region (p. 240).
  - if at very large scale -> building your own CDN and partnering with internet providers (as Netflix does) can cut bandwidth charges (p. 240).
  - if optimising -> analyse historical viewing patterns first (p. 240).
  - if creators fear theft -> protect content with DRM, AES encryption with an authorisation policy, or visible watermarks (p. 239).
- skip when: [inferred] Text-heavy products where media bandwidth is a small share of cost.
- source: Xu, System Design Interview 2E, ch. 14 "Design YouTube", pdf p. 239 (also pdf pp. 222, 240)
- evidence: "Only serve the most popular videos from CDN and other videos from our high capacity storage video servers"

### sdi.file-sync
- phase: data
- ask: When users' files must stay in sync across devices, how are files split, transferred, versioned, kept consistent, announced to other devices and stored cheaply?
- drives: Block-level storage, delta sync, compression and encryption, a relational metadata store, upload status, conflict handling, change notification, de-duplication, version limits and cold storage.
- branches:
  - if large files change often -> split them into blocks (Dropbox uses up to 4 MB), hash each, and transfer only the changed blocks, compressed by file type and encrypted before storage (pp. 253, 255–256).
  - if large uploads can be interrupted -> offer resumable uploads (pp. 248–249).
  - if every device must show the same file at the same time -> keep metadata strongly consistent: a relational database for ACID, and caches invalidated on every write (p. 256).
  - if history matters -> store each version as a read-only row and rebuild any version from its blocks (p. 257).
  - if two users change the same file -> the first change processed wins; the second user gets a conflict showing both copies to merge or choose from (pp. 251–252).
  - if other devices must learn of changes -> long polling fits, since updates flow one way and rarely (Dropbox's choice); offline devices catch up from a queue when they reconnect (pp. 253–254, 259–260).
  - if storage costs climb -> de-duplicate identical blocks by hash, cap stored versions while favouring recent ones, and move data untouched for months to cold storage (p. 260).
  - if letting clients upload straight to storage -> it's faster, but chunking, compression and encryption must be rewritten for every platform, and client-side encryption can be tampered with; centralised block servers avoid both (p. 262).
  - if a notification server fails -> its clients (over a million connections per machine at Dropbox in 2012) must reconnect elsewhere, which is slow (p. 261).
- skip when: [inferred] Files that are uploaded once and never edited.
- source: Xu, System Design Interview 2E, ch. 15 "Design Google Drive", pdf p. 255 (also pdf pp. 248–262)
- evidence: "Instead of uploading the whole file to the storage system, only modified blocks are transferred."
