# Database depth cards (engine-level books)

Sources, from the user's library, cited by printed page:
- hpm: Baron Schwartz, Peter Zaitsev & Vadim Tkachenko, *High Performance MySQL*, 3rd ed. (2012). Written for MySQL 5.5 and InnoDB; later versions changed some details (noted where it matters, marked [inferred]).
- sqlc: Anthony Molinaro & Robert de Graaf, *SQL Cookbook*, 2nd ed. (2020).
- fds: Ramez Elmasri & Shamkant B. Navathe, *Fundamentals of Database Systems*, 7th ed. (2016), chapter 14 (added R-092).

Web sources, fetched 2026-12-04, cited as whole documents (added R-072):
- doc migrate-sato: Danilo Sato, "Parallel Change", martinfowler.com bliki (13 May 2014).
- doc migrate-stripe: Jacqueline Xu, "Online migrations at scale", Stripe engineering blog (2 February 2017).
- doc time-w3c: W3C, "Working with Time and Timezones", Group Note Draft (20 November 2026); doc time-skeet: Jon Skeet, "Storing UTC is not a silver bullet" (27 March 2019) (added R-075).
- doc search-pg-textsearch-intro, search-pg-textsearch-controls, search-pg-textsearch-indexes, search-pg-textsearch-tables, search-pg-pgtrgm: PostgreSQL documentation (current version), chapter 12 "Full Text Search" and appendix F "pg_trgm" (added R-082).

Web sources, fetched 2026-12-05, cited as whole documents (added R-167): doc orm-django-fetch-modes: Django documentation (6.1), "Fetch modes" (new in Django 6.1); doc orm-django-optimization: Django documentation (6.1), "Database access optimization"; doc orm-rails-querying: Rails Guides, "Active Record Query Interface"; doc orm-sqlalchemy-loading: SQLAlchemy 2.0 documentation, "Relationship Loading Techniques".

Index design in general is in ddia.index-design; restoring after data loss in bsrs.restore-from-loss; API pagination tokens in the aip cards.

### hpm.measure-response-time
- phase: operate
- ask: When the database feels slow, will you measure where each query's time goes before changing anything, or start by tuning settings, adding indexes or buying a bigger server?
- drives: A slow query log or query statistics view turned on from day one; response time per query as the measure, not CPU or queries per second; a profile ranked by total time before any change.
- branches:
  - if the plan is to reduce CPU or memory use -> that is resource reduction, not performance; resources are there to be used, and faster can mean busier (hpm p. 69).
  - if a change is judged by queries per second -> that is throughput, a side effect; judge it by response time per query (hpm p. 70).
  - if you do not yet know where the time goes -> measure first; the first job is finding where time is spent (hpm p. 70).
  - if an upgrade raised CPU use -> not necessarily bad; check query response time, which also catches a regression such as a lost index (hpm p. 69).
- skip when: [inferred] The dataset fits comfortably in memory and no query is slow enough for a user to notice.
- story: The authors watched upgrades of InnoDB raise CPU use sharply while the server did more useful work, and other upgrades hide a bug such as an unused index that also showed up as higher CPU; only response time told the two apart (hpm p. 69).
- source: Schwartz et al., High Performance MySQL, ch. 3 "Profiling Server Performance", p. 70
- evidence: "you cannot reliably optimize what you cannot measure"

### hpm.composite-index-order
- phase: data
- ask: For an index on several columns, in what order should the columns go, and is it chosen from the queries' filters, sorts and groupings or from a rule of thumb?
- drives: Column order in each multi-column index; which queries can use the index for WHERE, ORDER BY and GROUP BY; whether the index covers the query.
- branches:
  - if a query filters and also sorts or groups -> order columns so the index can return rows already sorted; avoiding sorts and random I/O usually matters more than selectivity (hpm p. 165).
  - if the index only serves WHERE lookups with no sorting or grouping -> putting the most selective column first can help (hpm p. 165).
  - if you are grading an index for a query -> Lahdenmaki and Leach's three stars: one for keeping the relevant rows together, one for sorting them as the query needs, one for containing every column the query reads (hpm p. 158).
  - if you have no sample queries to check against -> fall back on the old selectivity rule, knowing it is a fallback (hpm p. 166).
- skip when: [inferred] Single-column indexes on small tables.
- story: The authors call column order "one of the most common causes of confusion" they see, and show the selectivity rule pointing one way while the query's sorting needs point another (hpm p. 165).
- source: Schwartz et al., High Performance MySQL, ch. 5 "Indexing for High Performance", p. 165 (also p. 158)
- evidence: "it’s usually much less important than avoiding random I/O and sorting"

### hpm.random-primary-keys
- phase: data
- ask: What will the primary keys of the large tables be: a sequential integer, a random UUID, or a time-ordered identifier; and does the storage engine keep rows in primary-key order?
- drives: Insert speed and index size as tables outgrow memory; page splits and fragmentation; whether IDs can be exposed publicly (see websec.object-ids-not-access); the identifier type the ORM or backend generates by default.
- branches:
  - if the engine clusters rows by primary key (InnoDB) and keys are random -> every insert lands in a random place in the clustered index, the worst case; avoid random clustered keys, especially for I/O-bound workloads (hpm p. 174).
  - if you need IDs that are not guessable or can be made on many machines -> [inferred] keep a sequential internal key and a separate random public ID, or use a time-ordered identifier (such as UUID version 7, which postdates the book) so inserts stay roughly in order.
  - if the engine does not cluster by primary key (PostgreSQL heap tables) -> [inferred] the table is spared, but the primary-key index itself still takes random inserts; the effect is smaller than in InnoDB but not zero.
  - if tables will stay small enough to fit in memory -> the difference is modest; it grows once indexes exceed memory (hpm p. 175).
- skip when: [inferred] Small tables, or engines and workloads where insert order does not matter.
- story: The authors' benchmark on a real InnoDB table: 3 million inserts took 1,233 seconds with an auto-increment integer key and 4,525 seconds with a UUID key, and the indexes grew to 1,036 MB against 1,707 MB, from the larger key and from page splits and fragmentation (hpm p. 175).
- source: Schwartz et al., High Performance MySQL, ch. 5 "Indexing for High Performance", p. 174 (benchmark p. 175)
- evidence: "using UUID values is a poor choice from a performance standpoint"

### hpm.blocking-schema-changes
- phase: operate
- ask: How will columns and indexes be added to large tables once the product has users: will the change lock or rebuild the table while traffic waits?
- drives: Which schema changes run directly and which need an online or shadow-copy method; migration tooling; how migrations are scheduled; testing a migration on a copy of production-sized data.
- branches:
  - if a migration alters a large table directly -> in MySQL most ALTER TABLE operations interrupt service, because the server copies the whole table into a new one (hpm p. 141).
  - if the change must not interrupt traffic -> run it on servers out of service and swap them, or use a shadow copy: build the new table beside the old one and swap by rename, as online schema change tools do (hpm p. 141).
  - if you only change a column's default -> some forms are fast and some rebuild the table; MODIFY COLUMN rebuilds, ALTER COLUMN changes only the stored default (hpm pp. 141–142).
  - if you run a newer MySQL or PostgreSQL -> [inferred] check which changes are now instant or online in your version; the book predates several such improvements, but large rebuilds still exist.
  - in every case -> time the migration on production-sized data before running it on production. [inferred]
- skip when: [inferred] Tables small enough that a full copy takes seconds.
- story: "Many people have experience with ALTER TABLE operations that have taken hours or days to complete" (hpm p. 141).
- source: Schwartz et al., High Performance MySQL, ch. 4 "Optimizing Schema and Data Types", p. 141
- evidence: "In general, most ALTER TABLE operations will cause interruption of service in MySQL."

### hpm.deep-offset-pagination
- phase: data
- ask: How will long lists be paged: LIMIT with a growing OFFSET, or a bookmark that starts each page where the last one ended?
- drives: Page queries; API page tokens (see the aip pagination card); whether deep pages are allowed at all; the index that supports the sort order.
- branches:
  - if pages use LIMIT with a large OFFSET -> the server generates every skipped row and throws it away; with pages visited evenly, such queries scan half the table on average (hpm p. 246).
  - if users rarely go deep -> cap how many pages the interface offers (hpm p. 246).
  - if deep offsets are needed -> do the offset on a covering index and join back to fetch the other columns (a "deferred join") (hpm pp. 246–247).
  - if rows are read in a stable order -> remember the last key seen and fetch the next page from it, with no OFFSET at all (hpm p. 247).
  - in every case -> index the sort order, or each page also pays for a sort (hpm p. 246).
- skip when: [inferred] Lists that never grow beyond a few pages.
- story: The book's example: LIMIT 10000, 20 generates 10,020 rows to return 20 (hpm p. 246).
- source: Schwartz et al., High Performance MySQL, ch. 6 "Query Performance Optimization", p. 246
- evidence: "it is generating 10,020 rows and throwing away the first 10,000 of them"

### hpm.many-queries-or-one
- phase: data
- ask: How many queries does one page or one request make, and is any of them run once per row in a loop (often hidden by an ORM loading related objects one at a time); and where several simple queries would beat one complex join, or a large change should run in batches, has that been chosen on purpose?
- drives: Data-access code and ORM loading settings; which joins stay in the database and which are done in the application; how purge and backfill jobs are batched; caching of per-table objects.
- branches:
  - if a loop issues one query per row or per item -> replace it with one query; using too many queries is "a common mistake", such as ten single-row queries where one ten-row query would do, or fetching each column separately (hpm p. 208).
  - if an ORM produces the queries -> check how many it sends; ORM query interfaces are "often to blame" for too many queries, and the fix is to remove the nested loops in the code and write a join (hpm p. 606).
  - if one complex query is slow -> a few simple queries can be cheaper: MySQL connects and answers small queries quickly, at well over 100,000 simple queries per second on commodity hardware, so weigh the costs and choose whichever causes less work (hpm pp. 207–208).
  - if objects that map to tables are cached, tables live on different servers, or a join reads the same table several times -> join decomposition (one single-table query per table, joined in the application, with an IN() list for the last step) can cache better, lock less, scale across servers and avoid reading rows repeatedly (hpm p. 209).
  - if a job deletes or updates many rows -> run it in chunks, for example 10,000 rows at a time, with a pause between them, so it does not hold locks long, fill the transaction logs, block small queries or delay replicas (hpm p. 208).
  - if the application fetches rows only to count them, or fetches 1,000 to show 10 -> let the database count, and fetch what is shown, unless the rest is cached on purpose (hpm p. 606).
- skip when: [inferred] Pages that show a handful of rows from one table; the count of queries per request still costs one log line to check.
- story: The authors have seen applications that retrieve each column individually, "querying each row many times" (hpm p. 208).
- source: Schwartz et al., High Performance MySQL, ch. 6 "Query Performance Optimization", p. 208 (also pp. 207, 209; ch. 14 "Application-Level Optimization", p. 606)
- evidence: "using too many queries is a common mistake in application design"

### orm.related-loading
- phase: data
- ask: When a page lists rows and shows something from a related table (each book's author, each order's items), does the ORM load the related rows one row at a time (one query for the list plus one per row, the "N+1 queries problem"), in one batch, or with the first query; and is lazy loading made to fail loudly in the code where it should never happen?
- drives: Loading options per query and default loading per model; development and test settings that raise on lazy loads; the number of queries per request.
- branches:
  - if a loop over rows reads a related field -> by default each ORM fetches it for one row at a time: Django's default fetch mode (FETCH_ONE) costs 1+N queries, Rails runs 11 queries for 10 books and their authors, and SQLAlchemy's default for every relationship is lazy loading (orm-django-fetch-modes; orm-rails-querying; orm-sqlalchemy-loading).
  - if the app runs Django 6.1 or later -> the FETCH_PEERS fetch mode fetches the missing field for every instance from the same QuerySet in one query, reducing most N+1 cases to two queries; a custom manager can make it a model's default (orm-django-fetch-modes).
  - if the related data a page needs is known in advance -> load it with the query: Django select_related() or prefetch_related() (orm-django-optimization); Rails includes, which chooses preload or eager_load (orm-rails-querying); SQLAlchemy selectinload() for one-to-many and many-to-many collections, joinedload() for many-to-one (orm-sqlalchemy-loading).
  - if lazy loads should never happen in some code -> make them raise: Django FETCH_RAISE raises FieldFetchBlocked; Rails strict_loading raises ActiveRecord::StrictLoadingViolationError, can be on by default (config.active_record.strict_loading_by_default) or set to log instead; SQLAlchemy raiseload(), or raiseload("*") for every relationship not loaded explicitly (orm-django-fetch-modes; orm-rails-querying; orm-sqlalchemy-loading).
  - if only values, a count or a key are needed -> in Django use values() or values_list(), count() rather than len(), exists(), entry.blog_id rather than entry.blog.id, and update(), delete() or bulk_create() for many rows at once (orm-django-optimization).
  - before and after each change -> find out which queries run and what they cost (QuerySet.explain(), django-debug-toolbar or a database monitor), and keep a change only if the gain is worth the loss of readability (orm-django-optimization; hpm.many-queries-or-one).
- skip when: [inferred] Code that reads one object at a time, or lists that never show related data; counting queries per request is still a cheap check.
- story: The Rails guide's example: code that finds 10 books and prints each author's last name "looks fine at the first sight" but runs 11 queries; with includes(:author) it runs 2 (orm-rails-querying).
- source: Django documentation (6.1), "Fetch modes" [doc orm-django-fetch-modes]
- evidence: "This query pattern is known as the “N+1 queries problem” because it often leads to performance issues when N is large."

### sqlc.not-in-with-nulls
- phase: data
- ask: Where a query asks for rows that do not appear in another table, can the other side contain NULL, and does the query use NOT IN, NOT EXISTS or an outer join?
- drives: How anti-joins are written; NOT NULL constraints on columns used in such subqueries; review of generated SQL.
- branches:
  - if a NOT IN subquery can return a NULL -> the whole query can return no rows: NOT IN expands to a chain of comparisons joined by OR, and a comparison with NULL is unknown, so the negation is never true (sqlc pp. 38–39).
  - if you need "rows with no match" -> use NOT EXISTS with a correlated subquery, or an outer join filtered on NULL; neither is affected by NULL rows (sqlc p. 39).
  - if the column can never be NULL -> declare it NOT NULL, so the risk cannot appear later. [inferred]
- skip when: [inferred] The subquery's column is declared NOT NULL.
- story: The book's demonstration: `where deptno not in (10, 50, null)` returns no rows at all, worked through truth table by truth table (sqlc pp. 38–39).
- source: Molinaro & de Graaf, SQL Cookbook, ch. 3 "Working with Multiple Tables", p. 36 (worked example pp. 38–39)
- evidence: "Be mindful of NULLs when using NOT IN."

### migrate.expand-contract
- phase: operate
- ask: When the shape of stored data has to change (a column renamed, a field moved to its own table, a type changed), in what order will the schema, the code that writes, the code that reads and the old data change, so that every version of the code running during the deploy still works?
- drives: Splitting one change into several deploys; writing to old and new places at once for a period; a backfill job for existing rows; comparing old and new reads before switching; a guard that makes leftover use of the old shape fail loudly; when the old column or table is finally dropped.
- branches:
  - if a change would break the code that uses the data -> split it into three phases: expand (add the new shape beside the old), migrate (move every user of the data to the new shape), contract (remove the old shape once nothing uses it) (migrate-sato).
  - if the migrate phase means moving data -> follow the four steps Stripe used: write to both old and new stores and backfill existing records; switch all reads to the new store; switch all writes to only the new store; then remove the old data (migrate-stripe).
  - if there are many existing rows -> backfill offline or in batches, not in one transaction; at one second per object, 100 million objects would take over three years sequentially (migrate-stripe).
  - before switching reads -> run old and new reads side by side and compare, alerting on differences; Stripe used GitHub's Scientist library for this (migrate-stripe).
  - before removing the old shape -> make any remaining use of it raise an error, so forgotten callers show up before the data is gone (migrate-stripe).
  - if a model writes the migration -> [inferred] reject a single change that renames a column and updates its users together; servers still running the old code will break mid-deploy (see ddia.compatibility-both-ways and hpm.blocking-schema-changes).
- skip when: [inferred] Nothing is in production yet, or a short maintenance window is acceptable to the users.
- story: Stripe moved hundreds of millions of subscription objects out of its customer records into a table of their own while the service stayed online, in four stages, finishing by removing the code that wrote to the old store (migrate-stripe).
- source: Sato, "Parallel Change", martinfowler.com bliki (2014) [doc migrate-sato]
- evidence: "breaking the change into three distinct phases: expand, migrate, and contract"

### time.instants-and-zones
- phase: data
- ask: For each date or time the product stores, is it an instant that happened (a timestamp), a future local time a person chose (a meeting at 9:00 in Amsterdam), or a floating date that must read the same everywhere (a birthday, a holiday); and is each stored in the form that keeps its meaning when time-zone rules change?
- drives: Column types per kind of time; storing the IANA zone ID (Europe/Amsterdam), not only an offset; whether a UTC instant kept for queries is recomputed when the time-zone database is updated; how recurring events are stored; which zone a scheduled notification fires in.
- branches:
  - if it is a machine timestamp (created, paid, logged in) -> store the UTC instant; it records when something happened, and nothing is lost (time-skeet).
  - if it is a future event entered in local time (appointments, bookings, meetings) -> store the local date and time with the time zone, not merely the offset; the event's wall time depends on rules such as summer time that can change before it happens (time-w3c, "Past and Future Events"; time-skeet).
  - if you also keep a UTC instant for sorting or notifications -> recompute it when the time-zone database is updated, or the 9:00 meeting will start at 8:00 or 10:00 (time-w3c).
  - if it must show the same everywhere (a birthday, a national holiday, a date of birth) -> store a floating date with no zone; deserialising it into an instant ties it to UTC and shifts it for some viewers (time-w3c).
  - if it recurs (a weekly meeting) -> store the rule and the zone that express the user's intent, not a list of computed instants (time-w3c, "Recurring Events").
  - if it happened very recently -> even past local times can be converted with out-of-date rules, because governments sometimes change rules with almost no notice and updates take time to reach applications (time-skeet).
- skip when: [inferred] Only machine timestamps are stored; there is nothing a person entered in local time.
- story: Skeet's example: a conference registered in 2019 to start at 9:00 in Amsterdam on 10 July 2022, stored as UTC using the rules then known; if the Netherlands later stops observing summer time, the stored instant points to the wrong local hour, though the organiser still means 9:00 (time-skeet).
- source: Skeet, "Storing UTC is not a silver bullet" (2019), conclusion [doc time-skeet]
- evidence: "Defaulting to “convert to UTC” is a default to discarding information"

### search.keyword-search-in-product
- phase: data
- ask: When users type words into the product's search box, how are matches found and ordered: a pattern match over every row, the database's full-text search with an index, trigram similarity for typos, or a separate search engine; and which of these does the product actually need yet?
- drives: The search query; a precomputed, indexed text-search column; the language configuration (stop words, stemming); ranking and its cost; typo tolerance; when to move to a dedicated search service; how relevance will be judged (see ir.which-metric).
- branches:
  - if search is LIKE or a regular expression -> it misses derived word forms (searching "satisfy" does not find "satisfies"), cannot rank results, and must scan every document because no index helps (search-pg-textsearch-intro).
  - if you move to full-text search -> documents are parsed into tokens and normalised into lexemes (lower case, suffixes removed), with dictionaries for stop words, synonyms and stemming, so variants match without listing them (search-pg-textsearch-intro).
  - if searches must be fast -> store the text-search vector in a generated column and put a GIN index on it, the preferred index type for text search; GiST indexes are smaller but lossy and need row rechecks (search-pg-textsearch-tables; search-pg-textsearch-indexes).
  - if results must be ordered by relevance -> ranking functions read the vector of every matching document, which can be I/O bound and slow when there are many matches; limit or pre-filter before ranking (search-pg-textsearch-controls).
  - if users misspell names or products -> trigram similarity counts shared three-character sequences and matches near-misses above a threshold (0.3 by default); trigram indexes also speed up LIKE and ILIKE queries (search-pg-pgtrgm).
  - if you need faceting, per-field boosting, many languages or search across services -> [inferred] that is the point to consider a dedicated search engine, with the cost of keeping a second copy of the data in sync.
  - if users ask questions rather than type keywords -> see the retrieval and embedding cards (awsai.chunk-and-embed); keyword search often still serves names, codes and exact phrases. [inferred]
- skip when: [inferred] Lists short enough to filter on the client, or lookups by exact identifier.
- story: PostgreSQL's own documentation opens its full-text chapter by listing why the ordinary text operators fail a real search box: no linguistic support "even for English", no ranking, and no index support (search-pg-textsearch-intro).
- source: PostgreSQL documentation, "Full Text Search: Introduction" [doc search-pg-textsearch-intro]
- evidence: "They tend to be slow because there is no index support, so they must process all documents for every search."

### fds.normalise-or-denormalise
- phase: data
- ask: Does each table describe one kind of thing, or does it repeat facts about other things on every row; and where data is copied on purpose to make reads faster, who keeps the copies consistent?
- drives: Table boundaries; which facts are stored once and referenced by key; columns that are mostly empty; join keys; deliberate copies (denormalised tables, cached totals, JSON blobs) and the code that updates them.
- branches:
  - if one table mixes attributes of several things (employees and their department, orders and the customer's address) -> split it: Guideline 1 says a relation should describe one entity or relationship type; mixed tables may serve as views but cause problems as base tables (fds pp. 464–465).
  - if a fact is repeated on many rows -> expect update anomalies: you cannot record a department with no employees yet, deleting the last employee loses the department, and changing its manager means updating every employee row, or the database becomes inconsistent (fds pp. 466–467).
  - if a column is NULL for most rows -> move it to a separate table; Guideline 3 says NULLs should apply only in exceptional cases (fds p. 468).
  - if tables are joined on columns that are not a primary key and foreign key pair -> the join can produce spurious rows; Guideline 4 (fds p. 470).
  - if you split tables -> the split must keep the lossless (nonadditive) join property "at any cost"; dependency preservation is desirable but sometimes sacrificed (fds p. 476).
  - if reads need the joined shape for speed -> denormalising, storing the join of normalised tables as a base table, is a legitimate choice, but you take on the anomalies; note them clearly and make sure the programs that update the data handle them (fds pp. 467, 476).
  - in practice -> industry normalises "only up to 3NF, BCNF, or at most 4NF"; higher forms rest on rare constraints that are hard to detect (fds p. 476).
- skip when: [inferred] Append-only logs and analytics copies that are rebuilt from the source of truth rather than updated in place.
- story: The book's EMP_DEPT table, which repeats each department's name and manager on every employee's row: change department 5's manager in some rows but not others and the database shows the same department with two managers (fds p. 467).
- source: Elmasri & Navathe, "Fundamentals of Database Systems", p. 467 (7th ed., ch. 14; also pp. 464–470, 476)
- evidence: "note them clearly and make sure that the programs that update the database will operate correctly"
