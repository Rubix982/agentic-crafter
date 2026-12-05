# E-052 · How much of a funded company's architecture can be inferred from its public pages? (T-031)

**Why.** The user asked for diagrams of what VC-funded companies are probably running, worked backwards from what they show in public. An inferred diagram cannot be checked unless the company has also said how it is built, so this test uses companies that have published their architecture. The write-up is hidden, the architecture is inferred from their other public pages, and the inference is scored against the write-up. It also gives the first test of the system-design brain against what a company actually built, not a judge's taste. Until now the only evidence on that is the user's impression of one sketch (a BuildOps-style architecture, 2026-11-28).

**Companies** (the rule is fixed here before any search). Found with the web-search tool by the queries below, in this order, every candidate logged in `selection.json` with the reason it was taken or skipped. The first six that meet all of these are taken:
1. The company raised a venture round (pre-seed to Series E), announced on or after 2025-01-01 in a press release or news report.
2. Its own engineers published a post or talk dated 2026-07-01 or later (after the answering model's training cutoff) that describes the system as a whole, not one component, naming at least 8 components or design decisions.
3. Its product is an application or platform for customers. It is not a database, cloud or infrastructure vendor whose documentation describes its own internals.
4. At least two of these are fetchable with plain `curl`: API or developer docs, a status page, job postings with a technical stack, a subprocessor list.
5. Not Character.AI.

Queries: `"how we built" architecture engineering blog startup 2026`; `"our architecture" engineering blog Series A 2026`; `"architecture" engineering blog "Series B" startup 2026`; `"how we scaled" engineering blog startup 2026`; `"under the hood" engineering blog AI startup 2026`; `"system design" "engineering blog" startup raised 2026`. Up to ten more queries may be added if fewer than six qualify; each is logged. If fewer than five qualify after that, the experiment stops and is reported, without any billed call.

**Signal pack** (`build_pack.py`). For each company, from its public pages only, fetched with plain `curl` (no scanning, no DNS enumeration, no logged-in pages, no requests beyond the pages named): the home page and up to three product pages, API or developer docs (index and up to three pages), the status page's component list, the subprocessor list, and up to five engineering job postings. Excluded: the engineering blog, conference talks, any page that links to or quotes the write-up, and third-party articles. HTML is stripped to text; the pack is capped at 12,000 words, cut evenly across the sources. Packs, write-ups and everything company-specific stay in `sources/` and `runs/`, both gitignored (the user's choice: these are guesses about named companies' internals). The repo keeps the method, the companies as labels co1 to co6, hashes and scores.

**Checklist**, written from the write-up before any answer exists, then hashed and pushed. Every distinct named technology, service, data store, queue, external provider and stated design decision in the write-up's description of the system, in order of appearance, up to 25. Nothing is added or removed for being generic or obscure.

**Template baseline (T)**, fixed here before any write-up is read. The same answer for every company:
> Web and mobile clients reach a CDN, then a load balancer or API gateway, then a monolith or a few services (REST or GraphQL) running in containers on Kubernetes or ECS in AWS. PostgreSQL is the main database, Redis the cache, S3 the object store. A job queue (SQS, Sidekiq or Celery) feeds background workers. Authentication through Auth0, Cognito or an in-house OAuth service. Billing through Stripe. Email through SendGrid. Search on Elasticsearch or OpenSearch. Product analytics into a warehouse (Snowflake or BigQuery) through an ETL tool. AI features call OpenAI or Anthropic APIs. Monitoring in Datadog. CI/CD on GitHub Actions; infrastructure in Terraform.

**Conditions** (`run.py`), Opus 5.5, `claude -p --bare` in an empty temporary folder, one answer per company:
- **N, name only:** the company's name and the one-line description from its home page, no pack. Measures what the model already knows.
- **A, pack:** the same plus the signal pack, no tools.
- **C, pack and brain:** as A, with the system-design brain's live SKILL.md appended and its tools allowed, as in E-051 (`Bash(python3:*)`, `Bash(cd:*)`, `Read`, `--add-dir` the brain).

The same request in every condition: infer how the company's software system is probably built (main services, data stores, queues, outside providers, how data flows), as (1) a Mermaid flowchart and (2) a list of components, each with its evidence and a confidence (high, medium, low); at most 700 words plus the diagram. Caps per call: N and A $0.60, C $1.50.

**Scoring** (`score.py`). A fresh Opus 5.5 session per answer, blind to the condition, gets the checklist, the answer and the write-up. It marks each checklist item 1 (named, or the same thing clearly described), 0.5 (right kind of thing, wrong or unnamed technology: "a relational database" for PostgreSQL) or 0, quoting the answer, and lists claims in the answer that the write-up contradicts in so many words. Recall is the mean mark. The template is scored the same way. Cap $0.40 per call. One spot check by the card author: two scored answers re-marked by hand, disagreements reported.

**Predictions** (frozen with this file):
1. **Working backwards recovers more than a template.** Mean recall of A minus mean recall of T, over the companies, is at least 0.10. If so, diagrams inferred from public pages carry real information and are worth drawing, with their confidence. If not, inferred diagrams are mostly a template, and we say so.
2. **The model does not already know these systems.** Mean recall of N is below 0.20 and at least 0.10 below A. If N is within 0.10 of A, the result says what the model remembers, not what it can infer.
3. **The brain, against ground truth.** C minus A in mean recall: +0.05 or more with no more contradictions than A means the brain helped; within ±0.05 means no measurable difference, and the BuildOps impression stays an impression; −0.05 or less means it hurt.

**Cost.** About $7 (18 answers, 24 scorings). The run stops if the total passes $15 (the user's cap).

**Limits.**
- Six companies; one answer per condition.
- Companies that publish their architecture are not typical: they tend to be engineering-led and to describe systems they are proud of. A write-up is also not the whole system, so an answer can be right about something the write-up leaves out; that counts as neither recall nor contradiction.
- The checklist and the spot check are by the card author; the scorer is a Claude model, as is the answering model.
- A post dated after the training cutoff can still repeat things the company said publicly before it; condition N is there to catch that.

**Deviation (2026-12-05, before any candidate past the search results was read).** The six fixed queries and three of the ten extra queries (logged locally) found one post dated after 2026-07-01 that names a system's components, from ClickHouse, an infrastructure vendor excluded by criterion 3. The web-search tool covers recent company engineering posts thinly, so candidates are now taken from engineeringblogs.xyz (an aggregator of 406 company engineering-blog feeds), fetched with plain `curl`, newest first, under the same five criteria, the first six that qualify. If the aggregator's page does not reach back far enough to yield five, the remaining seven extra queries are used before stopping. Criteria, conditions, scoring and predictions are unchanged.

**Second deviation (2026-12-05, before the HN list was fetched).** engineeringblogs.xyz's front page holds its 300 newest posts, mostly from large or infrastructure companies; none qualified (log kept locally). Candidates now come from the Hacker News search API (hn.algolia.com, `tags=story`, created on or after 2026-07-01, at least 20 points), for titles matching any of "how we built", "architecture", "how we scaled", "under the hood", "our stack", "tech stack", "how we run", "inside"; screened newest first under the same five criteria, the first six taken. Stop rule unchanged: fewer than five, and the experiment stops without billed calls.
