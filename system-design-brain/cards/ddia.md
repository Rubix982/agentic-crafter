# Cards — Designing Data-Intensive Applications

Chapters read: ch. 1 (pp. 8, 10–22), ch. 2 (pp. 33–42, 63–64), ch. 5 (pp. 151–174, 192–193), ch. 6 (pp. 199–205, 216–217), ch. 7 (pp. 221–223, 231–234, 246–251, 266–267), ch. 8 (pp. 291–292, 301–303, 310–312), ch. 9 (pp. 330–336, 373–375), ch. 11 (pp. 447–448, 452–463, 476–481), ch. 12 (pp. 516–531, 540–544), and the Part III introduction. Cards are ranked by how much the answer changes the design of a typical new system.

### ddia.one-machine-or-many
- phase: scale-and-stakes
- ask: Is there anything (the amount of data, the traffic, how long the service may be down, users spread across the world) that rules out keeping the database on a single machine? (scaling up vs. distributed data)
- drives: Whether the data lives on one node that is made bigger as needed, or is spread across machines as copies and/or splits, which brings in partial failures and the coordination problems that follow from them.
- branches:
  - if nothing rules it out -> keep the data on one machine and scale it up; for most applications, restoring a backup onto a new machine fairly quickly is not catastrophic downtime, and one machine avoids the partial failures that define distributed systems.
  - if the service must keep running when a machine or a whole datacenter is lost, or even while machines are rebooted for patches -> keep copies on several machines; fault tolerance cannot be had on a single node.
  - if users are far apart and need fast responses -> keep copies of the data geographically close to them.
  - if the data or the load is more than one machine can handle -> split the data into partitions; even then, a few fairly powerful machines can be simpler and cheaper than many small virtual machines.
- skip when: the component keeps no data of its own; the author says spreading stateless services over several machines is fairly straightforward, and the extra complexity comes with stateful data systems (p. 18).
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 8 "The Trouble with Distributed Systems", p. 311 (also ch. 1 pp. 8, 17–18; ch. 5 p. 151; ch. 6 p. 216)
- evidence: "If you can avoid opening Pandora’s box and simply keep things on a single machine"

### ddia.load-shape
- phase: scale-and-stakes
- ask: Which operations will be common and which rare: how many requests per second, how many reads per write, how many people one action reaches? (load parameters)
- drives: Where the work is done, either ahead of time when data is written or on demand when it is read, and which operations the architecture is built to make cheap.
- branches:
  - if reads far outnumber writes -> do more work at write time, for example by precomputing each reader's view, so that reads are cheap.
  - if a few items reach a huge audience (accounts with tens of millions of followers) -> precomputing at write time breaks down for those items; handle them separately and assemble them at read time (a hybrid).
  - if load is expected to grow by orders of magnitude -> expect to rethink the architecture at each tenfold increase rather than build one design for every scale.
  - if the assumptions about which operations are common turn out wrong -> the scaling effort is wasted at best and counterproductive at worst.
- skip when: the product is early-stage or unproven; the author says it is usually more important to iterate quickly on features than to scale to some hypothetical future load (p. 18).
- story: Twitter first built each home timeline with a query at read time and could not keep up with about 300k timeline reads per second, so it switched to pushing each new tweet into every follower's cached timeline. That turned 4.6k tweets per second into 345k cache writes per second, and a single tweet from a user with 30 million followers into 30 million writes, which led to a hybrid.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 1 "Reliable, Scalable, and Maintainable Applications", p. 12 (also pp. 11, 13, 17–18)
- evidence: "it’s preferable to do more work at write time and less at read time"

### ddia.data-relationships
- phase: data
- ask: Is each record a self-contained bundle that is usually loaded all at once, or is it linked to many other records that are shared between users? (document vs. relational vs. graph model)
- drives: The data model, and so the kind of database: document, relational, or graph.
- branches:
  - if the data is a tree of one-to-many parts that is usually loaded whole (like a résumé page) -> a document model fits; splitting it across many tables makes the schema and the code more cumbersome, and keeping it together makes loading it faster.
  - if records refer to shared entities or to each other many-to-many (people to companies, users recommending users) -> a relational model fits; in a document store the joins move into application code, which is more code and usually slower, or the data is duplicated and the application has to keep the copies consistent.
  - if almost anything can be connected to anything -> a graph model is the most natural.
  - if documents are large and updated often -> the whole document is usually rewritten on every update, so keep documents small.
- skip when: the data is something like an analytics log of which events happened when; the author notes many-to-many relationships may never be needed there (p. 39).
- story: In the author's LinkedIn résumé example, employer and school start out as plain text. Adding company pages and recommendations from other users turns them into references to shared entities, so data that fitted a document becomes many-to-many; the author notes data tends to become more interconnected as features are added.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 2 "Data Models and Query Languages", p. 39 (also pp. 34–35, 38, 41)
- evidence: "For highly interconnected data, the document model is awkward, the relational model is acceptable, and graph models"

### ddia.prevent-or-apologize
- phase: domain
- ask: When a business rule gets broken (an item sold twice, a seat double-booked, one username given to two people), can it be put right afterwards with an apology or compensation, or must it be stopped before it happens? (strict constraints vs. compensating transactions)
- drives: Whether enforcing the rule needs synchronous coordination (every write for it goes through one up-to-date node, a serializable transaction, or consensus), or can be checked after the write, which allows asynchronous processing and running in several regions at once.
- branches:
  - if an apology is affordable (back-order oversold stock and offer a discount, rebook an overbooked passenger, charge an overdraft fee) -> accept the write and check the rule afterwards; no strict constraint is needed.
  - if a step cannot be undone (cash already paid out of an ATM) -> validate synchronously before that step, but not necessarily before every write.
  - if the rule must hold strictly, such as a unique username -> all nodes must agree on one current value, and during a network split the sites cut off from the deciding node have to refuse those requests.
  - in every case -> no record may be lost or counted twice; what gets relaxed is how quickly the rule is enforced, not whether the data is correct.
- skip when: no rule depends on what several users do at the same time [inferred].
- story: The author points out that a warehouse already needs an apology process for when a forklift truck destroys stock, so the same process can cover overselling without a strict constraint on the stock count.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 12 "The Future of Data Systems", p. 527 (also pp. 525–526; ch. 9 pp. 330–331, 336)
- evidence: "Whether the cost of the apology is acceptable is a business decision."

### ddia.source-of-truth
- phase: boundaries
- ask: Will the same information be kept in more than one place (the main database plus a cache, a search index, an analytics store), and which copy is the official one that the others can be rebuilt from? (system of record vs. derived data)
- drives: Which store is designated the system of record, and how the other stores are kept up to date: by application code writing to each one (dual writes), or by feeding them the ordered stream of changes from the system of record (change data capture or an event log).
- branches:
  - if application code writes to each store itself -> concurrent updates can reach the stores in different orders and leave them permanently different with no error raised, and one write can fail while the other succeeds.
  - if the other stores consume the system of record's changes in the order they were written -> they stay consistent with it, can be rebuilt from scratch, and new views can be added later by replaying the changes from the beginning.
  - if those other stores are updated asynchronously -> a user may not see their own change in them straight away, and that has to be handled explicitly.
- skip when: all data lives in a single database with no cache, index or warehouse copies [inferred].
- story: Two clients update the same item at almost the same moment, each writing first to the database and then to the search index. The database ends with the second value and the index with the first, and nothing reports a problem.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 11 "Stream Processing", p. 453 (also pp. 452, 454, 462, 480; Part III introduction "Derived Data", pdf p. 408)
- evidence: "The two systems are now permanently inconsistent with each other, even though no error occurred."

### ddia.retry-twice
- phase: integration-failure
- ask: If a request times out and is sent again (the user presses submit twice, or a client retries), what stops it from taking effect twice? (idempotence, end-to-end request IDs)
- drives: Whether each state-changing request carries a unique ID created at the client and checked all the way down at the database, for example with a uniqueness constraint, and which operations are designed so that repeating them is harmless.
- branches:
  - if the operation sets something to a fixed value -> repeating it has the same effect as doing it once, so retries are safe.
  - if it moves money, increments a counter or sends something -> give the operation an ID at the client, pass it through every hop, and have the database reject a second operation with the same ID.
  - if you rely on database transactions or the network connection alone to remove duplicates -> they do not catch a user who resubmits after a timeout, because each attempt arrives as a new request.
  - if the action has effects outside the database (sending an email) -> retrying the transaction repeats those effects unless they are deduplicated as well.
- skip when: every operation is naturally repeatable, like overwriting a key with a fixed value (ch. 11, p. 478).
- story: A transfer of $11 runs as a database transaction; the connection drops after the commit is sent but before the reply arrives, the client retries, and $22 moves instead. The author notes that real banks do not work like this.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 12 "The Future of Data Systems", p. 517 (also pp. 518–519; ch. 11 p. 478; ch. 7 p. 232)
- evidence: "it could happen that $22 is transferred instead of the desired $11."

### ddia.lose-recent-writes
- phase: scale-and-stakes
- ask: If the main database machine dies without warning, is it acceptable to lose the last few seconds of changes that users were already told had been saved? (synchronous vs. asynchronous replication)
- drives: Whether the database waits for at least one other machine to confirm each write or confirms immediately and copies in the background, and whether switching to a standby machine happens automatically or is done by a person.
- branches:
  - if no confirmed change may be lost -> make at least one copy synchronous (semi-synchronous); writes then stall while that copy is unavailable, which is why making every copy synchronous is impractical.
  - if a small loss is tolerable and writes must keep flowing, or there are many or distant copies -> copy asynchronously; promoting a lagging copy after a failure discards the writes it never received.
  - if other systems hold IDs or data taken from this database -> those discarded writes can leave the other systems disagreeing with it.
  - if switching over automatically -> a timeout that is too short triggers needless switchovers during load spikes and makes things worse; some teams switch over by hand for this reason.
- skip when: the data can be regenerated from another source, as with a cache [inferred].
- story: At GitHub an out-of-date MySQL replica was promoted to leader and reissued primary keys the old leader had already handed out. The same keys were used in Redis, and some private data was shown to the wrong users.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 5 "Replication", p. 155 (also pp. 154, 157–158)
- evidence: "a write is not guaranteed to be durable, even if it has been confirmed to the client"

### ddia.multi-record-changes
- phase: data
- ask: Does a single user action need to change several records together, so that stopping halfway would leave the data wrong? (multi-object transactions, atomicity)
- drives: Whether the chosen store must support transactions across several records (many distributed and NoSQL stores dropped them), or whether the action is redesigned so that it is a single self-contained write.
- branches:
  - if records refer to each other, or duplicated copies and secondary indexes must change in step -> transactions across several records keep them consistent.
  - if the store has no such transactions -> error handling becomes much harder, and duplicated data drifts away from its source after crashes or interruptions.
  - if the action can be recorded as one event that fully describes it -> appending that event is a single write that is easy to make atomic, and the other records are derived from it afterwards.
- skip when: every action reads or writes only one record; the author says such an application can probably manage without transactions (p. 266).
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 7 "Transactions", p. 231 (also pp. 222, 266; ch. 11 pp. 462–463)
- evidence: "in many other cases writes to several different objects need to be coordinated"

### ddia.check-then-write-race
- phase: data
- ask: Does any action check a condition and then write based on it ("at least one doctor stays on call", "the room is free at that time", "there is enough balance") when two people could do it at the same moment? (write skew, isolation level)
- drives: The transaction isolation level (serializable or weaker), or which explicit locks and constraints the application adds.
- branches:
  - if the rule is that one value must be unique (a username) -> a unique constraint in the database is enough.
  - if the check reads the same rows that the action then changes (the on-call doctors) -> lock those rows explicitly inside the transaction.
  - if the check is that something does not exist yet (no overlapping booking, no spending beyond the balance) -> there is no row to lock; use serializable isolation, and treat adding artificial rows just to lock them as a last resort.
  - if you rely on the database being called "ACID" -> many popular databases run with weaker isolation, and the snapshot modes of PostgreSQL, MySQL, Oracle and SQL Server do not detect this race.
- skip when: concurrent actions never touch the same data; the author says such transactions can safely run in parallel (p. 233).
- story: Alice and Bob, the two doctors on call for a shift, both ask to go off call at the same moment. Each transaction sees two doctors on call, both succeed, and the shift is left with nobody; the author adds that bugs from weak isolation have caused real financial losses and auditor investigations (p. 233).
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 7 "Transactions", p. 247 (also pp. 233, 248–251)
- evidence: "Both transactions commit, and now no doctor is on call."

### ddia.response-time-target
- phase: what-working-means
- ask: How quickly must the system answer, and for which share of requests: the typical one, or also the slowest 1 in 100 or 1 in 1,000? (response-time percentiles, tail latency)
- drives: Performance targets written as percentiles and measured from the client, and how many internal calls one user request may fan out into.
- branches:
  - if one user request needs many backend calls -> it waits for the slowest of them, so even a small share of slow backend calls makes a larger share of user requests slow; the backend's high percentiles matter most.
  - if the slowest requests come from the most valuable users (at Amazon, customers with the most purchases) -> set the target at a high percentile, as Amazon does at 99.9%.
  - if aiming at 99.99% or beyond -> Amazon judged it too expensive for the benefit, because delays that rare are dominated by random events outside your control.
  - if measuring -> measure at the client, because a request stuck in a queue behind slow ones looks fast to the server; combine measurements by adding histograms, never by averaging percentiles.
- skip when: the system is a batch job, where throughput (records per second, total job time) matters rather than response time (p. 13).
- story: Amazon has observed that 100 ms of extra response time reduces sales by 1%.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 1 "Reliable, Scalable, and Maintainable Applications", p. 15 (also pp. 13–14, 16)
- evidence: "Amazon describes response time requirements for internal services in terms of the 99.9th percentile"

### ddia.stale-reads
- phase: what-working-means
- ask: After someone saves a change, how long may it take before they and others see it? (replication lag, read-after-write consistency)
- drives: Which reads may be served from copies that lag behind (read replicas, caches, views updated in the background) and which must go to the up-to-date copy.
- branches:
  - if a delay is harmless (a sports score a few seconds old) -> serve reads from any copy, and add copies to handle more reads.
  - if users must see their own changes -> read what a user can edit (such as their own profile) from the up-to-date copy, or send all their reads there for a minute after they write.
  - if the same user moves between devices -> the record of their last write must be kept centrally, and all their devices routed to the same datacenter.
  - if refreshing a page could show newer data and then older data -> send each user's reads to the same copy every time.
- skip when: every read goes to the single up-to-date copy, with no replicas, caches or background-built views [inferred].
- story: A user posts a comment and reloads the page; the read goes to a copy that has not received the comment yet, and to the user it looks as if their comment was lost.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 5 "Replication", p. 167 (also pp. 161–165; ch. 9 p. 330)
- evidence: "Pretending that replication is synchronous when in fact it is asynchronous is a recipe for problems down the line."

### ddia.offline-or-multi-region-writes
- phase: what-working-means
- ask: Must people be able to make changes while offline, or in several regions at once, with the changes merged later? (multi-leader replication, conflict resolution)
- drives: Whether one node accepts all writes or several do, and if several, how conflicting changes are resolved.
- branches:
  - if writes must be accepted in several regions, for speed or to survive a datacenter outage -> accept writes in each region; conflicts are then found only later, when it may be too late to ask the user, so avoid them where possible by sending each user's writes to one home region.
  - if devices must work offline (a calendar on a phone and a laptop) -> each device accepts writes and syncs later, possibly hours or days later.
  - if several people edit one document live -> either lock the document while one person edits, or make each change tiny and resolve conflicts automatically, as Google Docs does.
  - if conflicts are settled by keeping the write with the latest timestamp -> the other writes are silently lost; prefer merging, keeping all versions for the application to resolve, or data types designed to merge without conflicts.
- skip when: all writes can go to one place while online; the author says a multi-leader setup rarely makes sense within a single datacenter (p. 168).
- story: Amazon's shopping cart once resolved conflicts by keeping items that had been added but not removals, so items customers had removed reappeared in their carts.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 5 "Replication", p. 170 (also pp. 168–169, 171–174; ch. 8 p. 292)
- evidence: "multi-leader replication is often considered dangerous territory that should be avoided if possible"

### ddia.history-or-current-state
- phase: data
- ask: Do you need to know how the data reached its current state (who did what, when, in what order), or only what it is now? (event sourcing, immutable event log)
- drives: Whether the system of record is an append-only log of events with the current state computed from it, or records that are updated and deleted in place.
- branches:
  - if auditability matters (money, ledgers) -> record every event and fix mistakes by adding correcting entries, the way accountants do.
  - if a bad deploy might write bad data -> an append-only log makes it much easier to find out what happened and recover than when good data has been overwritten.
  - if future features will need the data in new shapes -> build a new view from the log alongside the old one instead of migrating the existing schema.
  - if a request can be refused (the seat is already taken) -> validate it before it is recorded as an event, because consumers of the log cannot reject events afterwards.
- skip when: the dataset is small and updated or deleted very often; the author warns the full history may grow prohibitively large (p. 463).
- story: A shopper adds an item to the cart and then removes it. A database that deletes the line loses the fact that they considered the item; an event log keeps it.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 11 "Stream Processing", p. 461 (also pp. 457–460, 462–463)
- evidence: "If a mistake is made, accountants don’t erase or change the incorrect transaction in the ledger"

### ddia.personal-data
- phase: security
- ask: What personal data about people will the system collect, and how soon can each piece be deleted? (data minimization, retention)
- drives: What is collected at all, how long it is kept, and whether every place a copy ends up (logs, backups, derived stores) allows it to be really deleted.
- branches:
  - if data is collected in case it proves useful later -> it is a risk as well as an asset: breaches happen often, governments may compel access, and the data can be sold off with the company.
  - if a piece of data is no longer needed -> purge it.
  - if people can close their accounts, or the law can require data to be removed -> marking it as deleted in an append-only log is not enough, and truly deleting it is hard because copies remain in storage engines, on SSDs and in backups.
  - if access must be restricted -> the author suggests enforcing it with cryptography rather than by policy alone.
- skip when: the system holds no data about identifiable people [inferred].
- story: When a company goes bankrupt, the personal data it has collected is one of the assets that gets sold.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 12 "The Future of Data Systems", p. 541 (also p. 543; ch. 11 p. 463)
- evidence: "whenever we collect data, we need to balance the benefits with the risk of it falling into the wrong hands"

### ddia.stale-owner
- phase: integration-failure
- ask: What happens if the one worker allowed to do some job stalls, is replaced, and then resumes still believing it is in charge? (leases, fencing tokens)
- drives: How exclusive ownership (being the leader, holding a lock or lease) is granted, and whether the protected resource itself rejects requests from an owner that has since been replaced.
- branches:
  - if a single node makes all such decisions -> it is simple, but when that node fails the system either waits, waits for a person to fail over by hand, or needs a consensus algorithm.
  - if locks or leader election must survive failures -> use a coordination service such as ZooKeeper or etcd rather than developing your own algorithm.
  - if a lock or lease guards a resource -> hand out an increasing number with each grant and have the resource reject writes that carry an older number; owners checking their own lease is not enough.
- skip when: no work needs a single owner, and any worker may process any item because doing it twice is harmless [inferred].
- story: HBase once had this bug: a client holding a lease on a file paused, the lease expired and was given to another client, and when the first client resumed it also wrote to the file and corrupted it.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 8 "The Trouble with Distributed Systems", p. 303 (also pp. 301–302; ch. 9 pp. 374–375)
- evidence: "it is not sufficient to rely on clients checking their lock status themselves"

## Added 2026-11-27 (R-014): ch. 3 "Storage and Retrieval" — Summary, pp. 83–94 and 101–102 read in full; hash-index/SSTable/B-tree internals (pp. 70–82) and column-compression detail (pp. 95–100) skimmed as mechanism.

### ddia.storage-engine-choice
- phase: data
- ask: Is the workload write-heavy or read-heavy, latency-sensitive at high percentiles, or in need of strong transactional locking, and does the storage engine (B-tree or log-structured / LSM-tree) suit that?
- drives: The database or storage engine chosen, compaction settings, and what is monitored on disk.
- branches:
  - if comparing engines -> as a rule of thumb log-structured engines are faster for writes and B-trees for reads, but benchmarks are sensitive to the workload; test with your own (p. 83).
  - if writes dominate -> log-structured engines usually sustain higher write throughput, often with less write amplification, better compression and less fragmentation; write amplification also wears out SSDs (p. 84).
  - if high-percentile latency matters -> background compaction in log-structured engines can make some requests wait; B-trees are more predictable (pp. 84–85).
  - if write volume is high and sustained -> compaction can fall behind, unmerged files pile up until the disk is full and reads slow down; these engines usually don't throttle incoming writes, so monitor for it explicitly (p. 85).
  - if strong transactions with range locks are needed -> B-trees keep each key in one place, so locks attach directly to the tree (p. 85).
- skip when: [inferred] Moderate workloads on a mainstream relational database, where the default engine is fine.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 3 "Storage and Retrieval", p. 83 (also pp. 84–85)
- evidence: "You need to test systems with your particular workload in order to make a valid comparison."

### ddia.index-design
- phase: data
- ask: Which queries need an index, and which kind: secondary, clustered or covering, multi-column, multi-dimensional (geospatial), or full-text and fuzzy?
- drives: The set of indexes, the column order of compound indexes, how much row data indexes carry, and whether a spatial or search engine is needed.
- branches:
  - if queries join or filter on non-key columns (all rows for a user_id) -> add secondary indexes; they are often crucial for efficient joins (pp. 85–86).
  - if reads must avoid the extra hop to the row -> store the row in the index (clustered, as InnoDB does with the primary key) or include some columns (covering); this speeds reads but costs storage and write overhead, and adds work to keep transactions consistent (pp. 86–87).
  - if an index combines several columns -> column order matters: an index on (last name, first name) can't find people by first name alone (p. 87).
  - if queries bound two dimensions at once (restaurants within a map rectangle; observations by date and temperature) -> ordinary B-tree or LSM indexes can't do it efficiently; use a spatial index such as an R-tree (PostGIS) or a space-filling curve (pp. 87–88).
  - if users search with typos, synonyms or word variants -> exact-key indexes won't help; use a full-text engine (Lucene supports search within an edit distance) (p. 88).
- skip when: [inferred] Tiny tables that are always read whole.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 3 "Storage and Retrieval", p. 87 (also pp. 85–86, 88)
- evidence: "However, the index is useless if you want to find all the people with a particular first name."

### ddia.in-memory-data
- phase: data
- ask: Does the dataset fit in memory, and if it is kept there, must it survive a restart, and how?
- drives: Choice of an in-memory store vs a disk-based database with enough RAM, the durability mechanism, and the data structures offered.
- branches:
  - if the data is modest -> keeping it all in memory, perhaps across several machines, is quite feasible as RAM gets cheaper (pp. 88–89).
  - if losing data on restart is acceptable -> a cache-only store such as Memcached is enough (p. 89).
  - if data must be durable -> write a change log or periodic snapshots to disk, or replicate to other machines; Redis and Couchbase write to disk asynchronously, which gives only weak durability (p. 89).
  - if speed is the reason to go in-memory -> the gain comes from avoiding the work of encoding data structures for disk, not from avoiding disk reads, since the OS caches hot disk blocks anyway (p. 89).
  - if data structures such as priority queues and sets are needed -> in-memory stores like Redis offer them simply (p. 89).
  - if data may outgrow memory -> evicting cold records to disk (anti-caching) still requires all indexes in memory (pp. 89–90).
- skip when: [inferred] Datasets far larger than affordable memory.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 3 "Storage and Retrieval", p. 89 (also pp. 88, 90)
- evidence: "the performance advantage of in-memory databases is not due to the fact that they don’t need to read from disk"

### ddia.oltp-vs-analytics
- phase: data
- ask: Will analytical queries (scans and aggregates over many rows, written by analysts) run on the same database that serves users, or on a separate copy built for them?
- drives: Whether there is a data warehouse, the extract-transform-load (ETL) pipeline or change stream into it, its schema (facts and dimensions), and precomputed aggregates.
- branches:
  - if analysts query the production database -> their large scans can hurt concurrent user transactions, which is why administrators guard production databases (p. 91).
  - if separating them -> copy data into a warehouse by periodic dump or a continuous stream of changes, transformed into an analysis-friendly schema (ETL) (p. 92).
  - if the company is small with few systems and little data -> a warehouse is usually unnecessary; a conventional SQL database or even a spreadsheet will do (p. 92).
  - if designing the warehouse -> record individual events in a fact table with dimension tables for who, what, where and when (a star schema); events keep analysis flexible but the fact table grows very large (pp. 93–94).
  - if analytic queries scan many rows but few columns -> column-oriented storage suits them; writes go first to an in-memory store merged into column files in bulk (p. 101).
  - if the same aggregates are computed again and again -> materialise them (views, data cubes); they make writes costlier, so they belong in read-heavy warehouses rather than OLTP databases (pp. 101–102).
- skip when: [inferred] Products with no internal reporting beyond simple counts.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 3 "Storage and Retrieval", p. 92 (also pp. 90–91, 93–94, 101–102)
- evidence: "Data warehouses now exist in almost all large enterprises, but in small companies they are almost unheard of."

## Added 2026-11-27 (R-014): ch. 4 "Encoding and Evolution" — Summary, pp. 112–115, 120–121, 127–137 read in full; byte-level format details (pp. 116–119, 122–126) and actor frameworks (p. 138) skimmed.

### ddia.compatibility-both-ways
- phase: boundaries
- ask: When old and new versions of code run at the same time (rolling upgrades, mobile apps users haven't updated, old rows in the database), can new code read old data and old code read new data?
- drives: Schema evolution rules, handling of unknown fields, data migrations, the order in which servers and clients are upgraded, and API versioning.
- branches:
  - if deploying gradually or shipping client apps -> old and new code and data formats will coexist, so you need backward compatibility (new code reads old data) and forward compatibility (old code reads new data); forward is harder because old code must ignore what it doesn't know (p. 112).
  - if using a schema with field tags (Protocol Buffers, Thrift) -> rename fields freely but never change a tag; add new fields only as optional or with defaults; remove only optional fields and never reuse their tags; changing a type (32- to 64-bit) can truncate values in old readers (pp. 120–121).
  - if old code reads a record, updates it and writes it back -> it can silently drop a field added by newer code when decoding into model objects; preserve unknown fields (p. 129).
  - if rows were written years ago -> data outlives code; rewriting it is expensive, so prefer changes such as a new column with a null default that need no rewrite (p. 130).
  - if dumping data for backups or a warehouse -> re-encode it consistently in the latest schema, ideally in a column format such as Parquet (p. 131).
  - if evolving a service API -> assume servers upgrade before clients, so requests need backward and responses forward compatibility; across organisations you may support old versions indefinitely, versioned in the URL, the Accept header, or per API key (p. 136).
- skip when: [inferred] A single program that reads and writes its own data and is always replaced all at once, with no stored data older than the release.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 4 "Encoding and Evolution", p. 130 (also pp. 112, 120–121, 129, 131, 136)
- evidence: "This observation is sometimes summed up as data outlives code."

### ddia.encoding-format
- phase: boundaries
- ask: How will data be encoded on disk and between services: the language's built-in serialisation, a text format (JSON, XML, CSV), or a schema-driven binary format (Protocol Buffers, Thrift, Avro)?
- drives: Wire and storage formats, whether a schema registry exists, code generation, and how numbers and binary data are represented.
- branches:
  - if using the language's built-in serialisation (Java Serializable, Python pickle) -> it ties you to that language, decoding arbitrary bytes can let attackers instantiate classes and run code, and versioning is an afterthought; use it only for very transient data (pp. 113–114).
  - if using JSON -> integers above 2^53 lose precision in JavaScript (Twitter's API returns tweet IDs as both number and string), binary data needs Base64 (33% larger), and without a schema the decoding rules end up hardcoded (pp. 114–115).
  - if using CSV -> there is no schema and escaping of commas and newlines is vague, and not all parsers implement it correctly (p. 115).
  - if exchanging data with other organisations -> JSON or XML is fine; agreeing on a format matters more than its efficiency (p. 115).
  - if data is internal and large (terabytes) -> a compact binary format pays off (p. 115).
  - if choosing a schema-driven binary format -> it is compact, the schema is documentation that can't go stale, a schema store can check compatibility before deploying, and statically typed languages get generated code (pp. 127–128).
- skip when: [inferred] Small internal tools where JSON's limits are never reached.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 4 "Encoding and Evolution", p. 114 (also pp. 113, 115, 127–128)
- evidence: "it’s generally a bad idea to use your language’s built-in encoding for anything other than very transient purposes"

### ddia.remote-calls
- phase: integrations
- ask: Will calls to other services be written as if they were local function calls, and which style suits each caller: REST, RPC, or asynchronous messages through a broker?
- drives: API style per audience, how failures, timeouts and retries are surfaced in code, and where a message broker sits.
- branches:
  - if a remote call is made to look local -> it hides that requests can be lost, can time out with no way to know whether they took effect, may run twice when retried unless made idempotent, vary wildly in latency, and must encode every parameter across languages; don't pretend (pp. 134–135).
  - if using a modern RPC framework -> prefer ones that make remoteness explicit with futures or streams, such as gRPC or Finagle (p. 135).
  - if the API is public -> REST predominates: easy to debug with a browser or curl, supported everywhere, with a large ecosystem of caches, proxies and monitoring tools; binary RPC mostly serves calls within one organisation (pp. 135–136).
  - if choosing between REST and SOAP -> SOAP depends heavily on tooling, has vendor interoperability problems, and has fallen out of favour outside large enterprises (p. 133).
  - if the caller doesn't need an immediate reply -> a message broker buffers when the recipient is down or overloaded, redelivers after crashes, hides recipient addresses, fans out to many consumers, and decouples sender from receiver, at the cost of one-way, asynchronous communication (p. 137).
- skip when: [inferred] A single-process application with no network calls.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 4 "Encoding and Evolution", p. 135 (also pp. 133–134, 136–137)
- evidence: "there’s no point trying to make a remote service look too much like a local object in your programming language"

## Added 2026-11-27 (R-014): ch. 10 "Batch Processing" — Summary, pp. 389–390, 404–407, 411–417 read in full; Unix and MapReduce mechanics, map-side joins and dataflow engines (pp. 391–403, 408–410, 418–428) skimmed.

### ddia.batch-job-design
- phase: data
- ask: When a job processes a whole dataset (nightly recomputation, index building, recommendations, migrations), does it treat its inputs as read-only, keep its work local, and write its output as a new dataset rather than into the live database record by record?
- drives: Whether work is online, batch or streaming; where joined data comes from; how hot keys are handled; how results reach production; and how a bad run is undone.
- branches:
  - if classifying the processing -> online services are judged by response time with a user waiting; batch jobs by throughput, run on a schedule; stream processing sits between, acting on events shortly after they happen (pp. 389–390).
  - if the job looks up each record in a remote database -> throughput is limited by round trips, the database can be overwhelmed, and results change as the database changes; copy the data (for example from a backup via ETL) next to the job's input and join locally (pp. 404–405).
  - if a few keys carry huge amounts of data (celebrity accounts) -> one worker gets most of the work and the whole job waits for it; sample first to find hot keys and spread them (p. 407).
  - if the job writes results straight into the production database one record at a time -> it is slow, can overwhelm the database for live queries, and exposes partial results when the job fails; instead build new database files in the job and bulk-load them into read-only servers that switch over atomically and can switch back (pp. 412–413).
  - if inputs are immutable and each run replaces its output -> a bug is fixed by rolling back the code and rerunning, which a read-write database can't offer; failed tasks retry safely; outputs can be compared with the previous run (pp. 413–414).
- skip when: [inferred] Small datasets processed in one transaction inside the application database.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 10 "Batch Processing", p. 414 (also pp. 389–390, 404–405, 407, 412–413)
- evidence: "rolling back the code will do nothing to fix the data in the database"

### ddia.raw-data-first
- phase: data
- ask: When data from many systems is brought together, will it be carefully modelled before it is collected, or collected raw first and interpreted later by whoever uses it?
- drives: Whether there is a raw data lake, where schema decisions happen, which processing engines are used, and how much data must be moved between systems.
- branches:
  - if modelling everything before import -> data quality is higher, but central collection slows down (p. 415).
  - if dumping data raw and deciding schemas on read -> collection is fast, different consumers can derive different views, and interpretation becomes the consumer's job, which suits producers and consumers on different teams (pp. 415–416).
  - if data is collected raw -> modelling still happens, as a separate clean-up and transform step (ETL) into analysis-ready form (p. 416).
  - if the processing can be written as SQL -> analytic databases are fast and accessible to analysts' tools; machine learning, search ranking and image analysis need code (p. 416).
  - if several processing styles are needed -> running them on one shared cluster over the same files avoids copying data between specialised systems (p. 417).
  - if jobs run for hours across many machines -> retry individual failed tasks; for queries lasting seconds or minutes, rerunning the whole query is acceptable (p. 417).
- skip when: [inferred] One application database that is also the only data source.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 10 "Batch Processing", p. 416 (also pp. 415, 417)
- evidence: "raw data is better"

## Added 2026-11-27 (R-015): ch. 6 "Partitioning" — Summary, pp. 201–202, 206–215 read in full; ch. 7 "Transactions" — Summary (pp. 266–267), pp. 242–245, 252–254 read in full.

### ddia.partition-scheme
- phase: data
- ask: When data no longer fits on one machine, how are records split across partitions (by key range or by hash), and how are secondary indexes split?
- drives: Partition key, key-range vs hash vs compound keys, local vs global secondary indexes, and whether index reads must query every partition.
- branches:
  - if partitions get unequal shares -> skew turns one partition into a hot spot while others idle; assigning records randomly evens the load, but then every read must query all nodes (p. 201).
  - if partitioning by key range -> range scans are easy (all sensor readings for a month), but keys that are accessed close together create hot spots, and boundaries must follow the data (pp. 202, 216).
  - if partitioning by hash -> load spreads evenly but range queries over the key become inefficient; a compound key can hash one part to pick the partition and sort by the other (p. 216).
  - if secondary indexes are local to each partition (MongoDB, Cassandra, Elasticsearch) -> a write touches one partition, but an index read must ask every partition and merge the results, which amplifies tail latency; design the partitioning so common index queries hit one partition where possible (pp. 206–207).
  - if secondary indexes are global, partitioned by the indexed value -> a read hits one partition, but a write may touch several, and updates are usually asynchronous (DynamoDB: a fraction of a second normally, longer during faults) (pp. 208–209).
  - if building your own secondary index in application code on a key-value store -> races and partial write failures easily leave it out of sync with the data (p. 206).
- skip when: The chapter's premise is that partitioning is needed only when one machine can no longer store or process the data (p. 216).
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 6 "Partitioning", p. 206 (also pp. 201–202, 207–209, 216)
- evidence: "The problem with secondary indexes is that they don’t map neatly to partitions."

### ddia.rebalancing
- phase: data
- ask: When nodes are added, removed or fail, how are partitions moved between them, who decides when to move them, and how do requests find the right node?
- drives: Number of partitions, fixed vs dynamic splitting, automatic vs human-approved rebalancing, and request routing with a coordination service.
- branches:
  - if rebalancing -> afterwards load should be fair, reads and writes should continue during the move, and no more data than necessary should move (p. 209).
  - if assigning keys with hash mod N -> changing N moves most keys; don't (p. 210).
  - if using a fixed number of partitions -> create many more than nodes (e.g. 1,000 for 10 nodes) and move whole partitions; the number set at the start caps the cluster size, and is hard to choose when data volume is uncertain (pp. 210–211).
  - if splitting partitions dynamically (HBase splits at 10 GB by default) -> the count adapts to the data, but an empty database starts as one partition on one node unless you pre-split, which needs knowledge of the key distribution (p. 212).
  - if partitions scale with nodes (Cassandra: 256 per node) -> partition size stays fairly stable as the cluster grows (p. 213).
  - if rebalancing is fully automatic and failure detection is too -> a slow, overloaded node can be declared dead, and moving load away overloads it and others further, risking a cascading failure; keep a human in the loop (pp. 213–214).
  - if clients must find the node for a key -> contact any node that forwards, use a partition-aware routing tier, or make clients partition-aware; a coordination service such as ZooKeeper holds the authoritative mapping and notifies routers of changes (pp. 214–215).
- skip when: [inferred] A managed database that handles partitioning and rebalancing for you.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 6 "Partitioning", p. 214 (also pp. 209–213, 215)
- evidence: "Such automation can be dangerous in combination with automatic failure detection."

### ddia.lost-updates
- phase: data
- ask: Where does code read a value, change it and write it back (counters, balances, a list inside a JSON document, a whole wiki page), and what stops two such updates from overwriting each other?
- drives: Use of atomic database operations, explicit row locks, the database's lost-update detection, compare-and-set, and ORM usage patterns.
- branches:
  - if the change can be expressed as an atomic operation (UPDATE ... SET value = value + 1, MongoDB document operators, Redis data structures) -> use it; it is usually the best choice (p. 243).
  - if using an ORM -> it makes it easy to write unsafe read-modify-write code by accident, a bug that tests rarely catch (p. 244).
  - if the logic can't be a single database operation (checking a game move against the rules) -> lock the rows explicitly (SELECT ... FOR UPDATE), and take care, because a forgotten lock is a race condition (p. 244).
  - if relying on the database to notice -> PostgreSQL's repeatable read, Oracle's serializable and SQL Server's snapshot isolation detect lost updates and abort; MySQL/InnoDB's repeatable read does not (p. 245).
  - if the database has no transactions -> use compare-and-set (update only if the value is still what you read), check whether it took effect and retry; it can be unsafe if the condition reads from an old snapshot, so check your database (p. 245).
- skip when: [inferred] Writes that always replace a value outright without reading it first.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 7 "Transactions", p. 244 (also pp. 243, 245)
- evidence: "object-relational mapping frameworks make it easy to accidentally write code that performs unsafe read-modify-write cycles"

### ddia.isolation-level
- phase: data
- ask: When two requests change the same data at once (two bookings for one slot), which isolation level does the database really run at, which races does that leave to the application, and is serializable affordable?
- drives: Database isolation setting, which anomalies application code must guard against, how transactions are scoped, and the choice among serializable implementations.
- branches:
  - if running at read committed -> dirty reads and writes are prevented, but a transaction can see different parts of the database at different times (pp. 266–267).
  - if running at snapshot isolation (MVCC) -> each transaction reads a consistent snapshot, good for long reads, backups and analytics; some implementations prevent lost updates, but write skew needs serializable isolation, and phantoms need index-range locks (pp. 266–267).
  - if reading the level's name -> names mislead: Oracle's "serializable" and PostgreSQL's and MySQL's "repeatable read" are snapshot isolation, while IBM DB2's "repeatable read" is serializable; check what your database actually guarantees (p. 242).
  - if weaker levels are chosen -> it is hard to tell from code whether it is safe, there are no good tools for finding races, and tests rarely catch them; researchers' answer has long been to use serializable isolation (p. 252).
  - if choosing serializable -> run transactions one at a time (fast if data is in memory and transactions are short stored procedures, but limited to one CPU core: VoltDB, Redis, Datomic), use two-phase locking (the long-standing standard, with poor performance), or serializable snapshot isolation (optimistic and newer) (pp. 252–254, 267).
  - if a transaction spans user think-time -> don't; keep each transaction within one request rather than waiting for a user inside it (p. 253).
- skip when: The chapter notes that applications reading and writing only single records can probably manage without transactions (p. 266).
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 7 "Transactions", p. 242 (also pp. 252–254, 266–267)
- evidence: "As a result, nobody really knows what repeatable read means."

## Added 2026-11-27 (R-015): ch. 8 "The Trouble with Distributed Systems" — Summary (pp. 310–311), pp. 281–282, 288–293 read in full; ch. 9 "Consistency and Consensus" — Summary (pp. 373–375), pp. 330–331, 335, 338, 360–363, 370–371 read in full.

### ddia.failure-detection-timeouts
- phase: integrations
- ask: How long will the system wait before declaring a silent node or service dead, and what happens if it was only slow?
- drives: Failure-detection timeouts, what counts as a successful response, takeover logic, and protection against cascading failover.
- branches:
  - if relying on lower layers to report failure -> a TCP acknowledgment doesn't mean the application handled the request; only a positive response from the application confirms success, and often there is no response at all (p. 281).
  - if the timeout is long -> users wait or see errors until the node is declared dead; if short -> slow but healthy nodes are falsely declared dead (p. 281).
  - if a node is declared dead while still working (say, sending an email) -> another node may take over and perform the action twice (p. 281).
  - if the node was only overloaded -> moving its load onto others can cause a cascading failure, in the extreme with every node declaring the others dead (p. 281).
  - if choosing the value -> networks and servers have no upper bound on delay: switch queues, busy CPUs, virtual machines paused for tens of milliseconds and TCP flow control all add variable delay, so a low timeout fails on any transient spike (p. 282).
  - if a node degrades rather than dies (a network card dropping to 1 Kb/s) -> it can be harder to handle than a cleanly failed node (pp. 310–311).
- skip when: [inferred] A single process with no remote dependencies.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 8 "The Trouble with Distributed Systems", p. 282 (also pp. 281, 310–311)
- evidence: "if your timeout is low, it only takes a transient spike in round-trip times to throw the system off-balance"

### ddia.clocks
- phase: data
- ask: Where does the system depend on what time it is (message and event timestamps, durations, ordering, expiry), whose clock is it (the user's browser or device, one server, many servers), and what goes wrong when that clock is wrong or set on purpose?
- drives: Monotonic vs time-of-day clock use, clock-offset monitoring, conflict resolution (last write wins vs logical clocks), and whether client timestamps are trusted.
- branches:
  - if measuring elapsed time (timeouts, response times) -> use a monotonic clock; time-of-day clocks can jump backward when NTP resets them, and ignore leap seconds (pp. 288–289).
  - if trusting synchronised time -> quartz drifts (Google assumes 200 ppm, about 17 seconds a day if synced daily), NTP over the internet manages about 35 ms at best with spikes near a second, a firewalled NTP client can go unnoticed, leap seconds have crashed large systems, and virtual machines see the clock jump forward (pp. 289–290).
  - if using times from devices you don't control -> don't trust them; some users deliberately set wrong dates, for example to get around time limits in games (p. 290).
  - if software depends on synchronised clocks -> a wrong clock causes silent data loss rather than a crash; monitor clock offsets and remove nodes that drift too far (p. 291).
  - if ordering events or resolving conflicts by timestamp (last write wins, as in Cassandra and Riak) -> a node with a slow clock has its writes silently dropped, and causally later writes can lose to earlier ones; use logical clocks or version vectors (pp. 291–293).
  - if reading a clock -> treat it as a range with a confidence interval, not a point (p. 293).
  - if precise time truly matters (MiFID II requires trading clocks within 100 microseconds of UTC) -> it is achievable with GPS and PTP, but costly (p. 290).
- skip when: [inferred] Timestamps used only for display to humans.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 8 "The Trouble with Distributed Systems", p. 291 (also pp. 288–290, 292–293)
- evidence: "the result is more likely to be silent and subtle data loss than a dramatic crash"

### ddia.linearizability-needs
- phase: data
- ask: Which operations need a single up-to-date value that every node agrees on (leader election, locks, unique names, balances or stock that must not go negative), and will you pay for that everywhere or only there?
- drives: Where linearizable storage or a coordination service is used, what may run on weaker consistency, and whether to build consensus yourself (don't).
- branches:
  - if electing a leader or taking a lock -> it must be linearizable, so all nodes agree who holds it; use ZooKeeper or etcd (and fencing tokens), noting their reads may be stale unless you ask for a synchronised or quorum read (p. 330).
  - if enforcing uniqueness or hard limits at write time (usernames, file paths, no negative balance, no overselling, one person per seat) -> it needs linearizability, unless the business can apologise afterwards (moving an overbooked passenger) (pp. 330–331).
  - if a second channel carries a signal (a web server stores a photo, then queues a resize job) -> the resizer may find an old or missing file unless the storage is linearizable (p. 331).
  - if using leaderless, Dynamo-style replication -> assume it is not linearizable; last-write-wins breaks it even with quorums (p. 335).
  - if considering linearizability everywhere -> it is slow all the time, not only during faults, with response times bounded below by network delay variability; use weaker consistency in latency-sensitive paths (p. 338).
  - if reasoning with the CAP theorem -> it has little practical value for designing systems (p. 338).
  - if coordinating nodes (leader election, assigning partitions, membership) -> use ZooKeeper-style leases with expiry, sessions that auto-release locks, and change notifications; it suits small in-memory metadata, not application data, and is far safer than writing your own consensus (pp. 370–371, 374–375).
- skip when: [inferred] A single-node database, which provides these guarantees itself.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 9 "Consistency and Consensus", p. 338 (also pp. 330–331, 335, 370–371, 374–375)
- evidence: "Linearizability is slow—and this is true all the time, not only during a network fault."

### ddia.distributed-transactions
- phase: integrations
- ask: Will a single operation need to commit atomically across different systems (two databases, or a database and a message broker), and are you prepared for what two-phase commit costs when its coordinator fails?
- drives: Whether to use distributed (XA) transactions at all, where the coordinator runs and how it is replicated, and how side effects outside the protocol are handled.
- branches:
  - if considering distributed transactions -> many cloud services don't offer them because of operational problems, and MySQL's are reported more than 10 times slower than single-node ones (p. 360).
  - if all participants run the same database software -> internal distributed transactions often work well; across different vendors or with message brokers (XA) they are much harder (p. 360).
  - if committing a message acknowledgment and database writes together -> processing becomes effectively exactly-once, but only if every side effect takes part; an email server that doesn't may send the email twice (pp. 360–361).
  - if the coordinator is a library inside the application and the application crashes -> participants are stuck "in doubt", holding row locks until it recovers (20 minutes down means 20 minutes of blocked rows; a lost log means forever) (p. 362).
  - if a transaction is orphaned -> an administrator must resolve it by hand under pressure; "heuristic decisions" are a euphemism for probably breaking atomicity (p. 363).
  - if adopting it anyway -> treat the coordinator as a database: replicate it, since a single coordinator is a single point of failure, and it makes otherwise stateless application servers stateful (p. 363).
- skip when: [inferred] All writes for an operation go to one database, where a local transaction suffices.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 9 "Consistency and Consensus", p. 363 (also pp. 360–362)
- evidence: "the transaction coordinator is itself a kind of database"

## Added 2026-11-27 (R-015): ch. 11 "Stream Processing" — pp. 441–446, 449–451, 468–472, Summary pp. 479–480 read in full (pp. 447–448, 452–463, 476–481 were read for earlier cards).

### ddia.queue-or-log
- phase: integrations
- ask: When events or tasks pass between services, do they go through a traditional queue (per-message acknowledgment, deleted after processing) or a partitioned log (ordered, retained, replayable), and what happens when consumers fall behind or crash?
- drives: Broker type, behaviour under overload (drop, buffer or backpressure), message ordering, consumer parallelism, retention, lag monitoring, and reprocessing.
- branches:
  - if producers outpace consumers -> the system must drop messages, buffer them (and then what when the buffer outgrows memory?), or apply backpressure to producers (pp. 441–442).
  - if some loss is tolerable -> periodic metrics can survive dropped readings, though mass loss may go unnoticed; counts cannot, since every lost message makes a counter wrong (p. 442).
  - if messaging directly between services (UDP multicast, brokerless libraries, webhooks) -> both sides are assumed online; an offline consumer misses messages and a crashed producer loses its retry buffer (pp. 442–443).
  - if using a traditional broker (RabbitMQ, ActiveMQ, cloud pub/sub) -> messages are deleted once acknowledged, so it isn't long-term storage, and throughput degrades when backlogs spill to disk (pp. 443–444).
  - if several consumers share a queue and messages are redelivered after crashes -> order is lost; use a queue per consumer when order matters (p. 446).
  - if choosing -> a traditional broker suits expensive per-message work where order doesn't matter and old messages are never reread (task queues); a log suits high throughput, fast processing and strict ordering (pp. 449, 479–480).
  - if using a log -> consumers can't exceed the number of partitions, a slow message blocks the rest of its partition, and a crash after processing but before recording the offset means messages are processed twice (p. 449).
  - if consumers fall behind on a log -> disk retention gives hours to weeks of buffer (a 6 TB disk at 150 MB/s fills in about 11 hours at full speed), lag can be monitored and alerted on, a lagging consumer affects only itself, and old offsets can be replayed to reprocess after a bug (pp. 450–451).
- skip when: [inferred] Synchronous request/response calls where the caller needs the answer immediately.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 11 "Stream Processing", p. 446 (also pp. 441–445, 449–451, 479–480)
- evidence: "the combination of load balancing with redelivery inevitably leads to messages being reordered"

### ddia.event-time
- phase: data
- ask: When counting or aggregating events over time (rates, windows, sessions), which time is used, when the event happened or when it was processed, and how are late events handled?
- drives: Timestamps recorded on events, window types, handling of stragglers, and trust in device clocks.
- branches:
  - if windows use the processing machine's clock -> it's simple but breaks with any lag: after a restart, working through the backlog looks like a sudden spike in traffic that never happened (pp. 469–470).
  - if events pass through queues and several servers -> they arrive out of order, so a user's later action can be processed first (p. 469).
  - if windows use event time -> you can never be sure a window is complete; either drop stragglers while tracking and alerting on how many, or publish corrected results (pp. 470–471).
  - if events come from mobile devices that buffer offline -> they may arrive hours or days late, and device clocks can't be trusted; record when the event happened and when it was sent (both by the device clock) and when it was received (by the server clock), and use the difference to correct the device time (p. 471).
  - if choosing a window -> tumbling (fixed, non-overlapping), hopping (fixed, overlapping), sliding (events within an interval of each other) or session (closed after inactivity, such as 30 minutes) (p. 472).
  - if reprocessing history in batch -> use the timestamps in the events, not the job's clock, so reruns give the same result (pp. 468–469).
- skip when: [inferred] Events used only individually, never aggregated by time.
- source: Martin Kleppmann, Designing Data-Intensive Applications, ch. 11 "Stream Processing", p. 469 (also pp. 468, 470–472)
- evidence: "Confusing event time and processing time leads to bad data."
