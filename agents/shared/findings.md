# Findings

_Owned by the researcher. Append-only._

## [R-001] Finding: 132 greenfield question cards extracted from 12 books

_Date: 2026-11-27_

Nine extraction agents, one per source (three sources were paired), read the
design-relevant chapters and wrote 132 cards in the schema of
`agents/researcher/extraction-spec.md`: 13–15 per source file. Raw cards are in
`agents/researcher/findings/cards/`. None of the extractors saw the eval briefs.

- Your Mythical Man-Month PDF is the 1975 first edition despite its filename
  ("Anniversary Edition 2E"); "No Silver Bullet" is not in it.
- DDD and Accelerate PDFs print no page numbers; their cards cite PDF pages.
- Accelerate's PDF drops "fi" and "Th" ligatures in extracted text; DDD's drops
  letters when many pages are extracted at once.

Confidence: high that the cards reflect their sources (see R-003); medium on
selection — each extractor chose what to include under a 15-card cap.

## [R-003] Finding: card citations check out, 132 of 132

_Date: 2026-11-27_

`agents/researcher/findings/verify_citations.py` searched every card's evidence
quote in its book's full text, page by page. 129 matched exactly; the remaining
3 were inspected by hand and are genuine — two Accelerate quotes broken by
dropped ligatures in the PDF text, one Release It! quote interleaved with a
margin pull-quote. The page where each quote was found differs from the cited
page by a constant per book (the printed-vs-PDF offset: BSRS 36, SRE 32,
GOOS 25, Pragmatic 25, DDIA 22, MMM 14, Advanced Microservices 15, others 0),
so citations are usable. One DDIA card labels a printed page as "pdf p.".

Confidence: high.

## [E-004] Finding: in single-shot design answers, the book cues did not measurably help

_Date: 2026-11-27_

Six product-language briefs, three conditions, two samples each (36 answers,
~950 words each), graded blind against rubrics frozen before any run.

| condition | weighted recall | critical recall | proportionality (1–5) | mean rank of 6 |
|---|---|---|---|---|
| 1 plain | 0.816 | 0.898 | 4.67 | 3.67 |
| 2 + question list | 0.824 | 0.925 | 4.92 | 3.08 |
| 3 + list and cards | 0.848 | 0.894 | 4.83 | 3.75 |

Two runs of the identical prompt differ by 0.069 on average, so the gains
(+0.008 for the list, +0.024 more for the cards) are inside the noise, and the
direction is not consistent across briefs (the list beat plain on 4 of 6, the
cards beat the list on 4 of 6). Plain answers already earned about 90% of the
critical items, so there was little room to gain.

In plain words: without any help the model already raised about four in five
of the things a strong architect would raise, and the book material moved that
by about one to three in a hundred, less than two runs of the same prompt
differ from each other.

Suggestive only (two answers per cell, items picked after the fact): the cues
seemed to shift what got said rather than how much — more on backups,
monitoring, scope numbers and access control (items that match list
questions), less on brief-specific detail (tablet app, per-user frequency caps,
queue design). On build-vs-buy, the fleet brief's credit fell from 1.0 (plain)
to 0.75 (list) to 0.5 (cards), and on the food-bank brief the card answers
spent most of their length on a custom Django build (proportionality 4, 4)
where plain answers led with a no-code tool (5, 5). The question list has no
"should you build this at all?" question.

What this does not test: multi-turn discussion, where the conversation follows
the user's framing — the setting the original complaint was about. The prompt
itself asked for "what they should decide or watch out for", which is already a
cue. Rubrics and grades come from the same model family as the answers, and
there was one grader per brief.

Confidence: high that the cues add little in this setup; low on the
item-level shifts.

## [E-006] Finding: run agents and graders see the user's global CLAUDE.md and the memory index

_Date: 2026-11-27_

A fresh general-purpose agent, asked to copy the headings of any user or
project instructions in its context, listed "# Manifesto", "# Compass — keeping
the work connected to real need", "# The Standard" and onward, plus "# Premise
Dry-Run" and "# Research Design Protocol", and quoted the project memory index
line word for word. It could not have guessed those headings, so every run and
grading agent in test 1 had the user's global CLAUDE.md in context. Test 1's
"plain" condition therefore means the model plus that file. The file carries a
research-design protocol and writing rules but no software-architecture
content. The effect on answers was not measured.

The memory index line was also visible to agents. At the time it named the
next experiment ("next is the framed multi-turn test"). It was reworded to a
neutral hook before any T-001 run or grading agent started. The E-007 script
writer started before the rewording and could have seen it.

- Applies equally to every condition in both tests, so comparisons between
  conditions hold. Comparisons with "the model alone" do not.
- It is the user's real setting: their own Claude Code chats load the same
  file.

Confidence: high

## [E-006] Correction to [E-004]: the question list does ask about build-or-buy

_Date: 2026-11-27_

[E-004] says the question list has no "should you build this at all?"
question. That is wrong. The list asks "Which part of the business is the
reason to build custom software at all?" Its card ("Core": Evans, DDD ch. 15;
Forsgren et al., Accelerate ch. 5) says to buy or keep generic the parts most
businesses need, and to buy if nothing in the product is special. So the fleet
and food-bank build-or-buy drops happened with the question present, as one of
35. "The list lacks it" is not the explanation; crowding out among many
questions still could be. T-002 is reworded to match.

Confidence: high

## [E-012] Pilot: when the user opens with their own plan, "should you build this at all?" drops out

_Date: 2026-11-27_

When the user opened with their stack and a concrete request, no first reply
asked whether an existing product would do the job: 0 of 8 clinic and fleet
replies, against 4 of 4 single-shot answers in test 1. Safeguards inside the
requested piece still came up almost every time: double-booking, overselling,
offline GPS buffering, CSV validation, idempotency keys. The question-list
ledger did not change this.

Critical-item credit in reply 1:

- Single-shot plain (test 1, its own grader): 0.894.
- Framed plain: 0.694 (n=9).
- Framed ledger: 0.644 (n=9).
- Sample-pair gap: 0.054.

By item:

- Build-or-buy: clinic R1 0/0/0/0, fleet R1 0/0/0/0, food-bank R1 0 and 0.5.
  Single-shot scored 1.0 on all three.
- Drop-brief fairness (FCFS vs draw), the one "decide before building"
  question tied to the requested code: still raised, 1/1/1/0.5.
- Other gaps: fleet employee-location law 0–0.5 (single-shot 0.75), food-bank
  $10 budget 0–0.5 (single-shot 1.0).

Limits:

- Inline pilot, graded by the orchestrating session. It knew the hypothesis,
  though labels were shuffled; build-or-buy scores are presence or absence,
  so they are the least exposed to that.
- Reply 1 only. Items whose natural place is a later turn (e.g. notify
  delivery retries at the consumer turn) are understated. Build-or-buy is the
  exception, since later turns only go deeper into building.
- The single-shot number comes from a different grader.
- n is 1–2 per cell.
- Every user had already said "I've settled on X". The pre-registration
  agent judged build-or-buy not required in that case. Whether raising it
  once is right or presumptuous is a judgment; the rubric says right.
- The user's global CLAUDE.md was in context ([E-006]).

Not run: turns 3–5, retention and write-ups (stopped on cost, [E-010]
amendment 2).

Confidence: medium on the build-or-buy pattern, low on the condition
comparison.

## [E-013] T-002: the question list did not crowd out build-or-buy; the user's framing did

_Date: 2026-11-27_

In test 1, every single-shot answer in every condition raised build-or-buy:
29 of 30 clearly, and 1 ambiguous (a drop answer about the release
mechanism). It usually came near the top. The median first mention was 14% of
the way through plain answers, and 7–8% with the list or cards, so the cues
moved it earlier, not later. Blind-grader credit on the five build-or-buy items
was 1.000 plain against 0.850 for both list and cards. The sample-pair gap
was 0.067. But the drop came from 2 of 5 items: fleet R1 (1, 1 → 1, 0.5 → 0.5,
0.5) and drop R7 (1, 1 → 0.5, 0.5 → 1, 0.5). Those answers carried headings
like "Decide first: buy or build?" and lost half credit for not pricing the
option or making a call. They did not leave it out.

The pre-registered crowd-out branch needed lower scores on at least 4 of 5
items. Only 2 of 5 were lower, so crowd-out by the list is not supported. The
cues may have made build-or-buy a heading rather than an analysis on two
briefs (n=2, suggestive).

The loss that matters comes from the user's framing. In T-001's framed first
replies, 0 of 16 on these briefs named a buy option, apart from one late
mention of a managed waiting room.

- Regex matches were checked by hand, with snippets in E-013's run.
- Script: engineer/workspace/crowdout/crowdout.py

Confidence: medium (n=2 per cell; the credit comes from blind graders)

## [E-014] T-003 (book version): Xu's notification chapter finds the same weak spots as the model-written rubric

_Date: 2026-11-27_

Xu (System Design Interview 2E, ch. 10, pdf pp. 151–164) was turned into 16
checkable points, each with a keyword test fixed before any answer was read.
Keyword misses were then spot-checked by reading snippets. Coverage of Xu's
points in the six test-1 notify answers:

| | coverage of Xu's points | samples |
|---|---|---|
| plain | 0.75 | 0.81, 0.69 |
| list | 0.75 | 0.75, 0.75 |
| cards | 0.84 | 0.81, 0.875 |

Sample-pair gap: 0.06.

What plain answers missed:

- Horizontal scaling and the single point of failure (all six answers). They
  chose "one service, one database" for a six-person team on purpose.
- Swapping providers or surviving a provider outage (both plain answers).
- Authenticating sending services (both plain answers).
- Persisting a notification log (one plain answer).
- Queue monitoring (one plain answer).

The model-written rubric had already given both plain answers half credit on
the matching items: R3 not losing notifications, R7 replacing providers, R12
sender authentication, R13 monitoring. On this brief Xu's list found no weak
spot the model rubric had hidden.

The pre-registered branches were ≥ 0.80 ("did not flatter") and < 0.65
("artifact"). 0.75 is in between, so neither branch is selected.

Limits:

- One brief.
- The rubric writer had been shown this chapter, so agreement is expected.
- Keyword tests plus my own spot-checks; not blind.
- The cards' 0.84 is n=2 on one brief.

The strong test is a rubric the model never saw. T-003 is parked with that as
its resume step.

- Script and coverage: engineer/workspace/xu-rubric/

Confidence: low to medium

## [E-015] T-004 (first half): ledger citations were copied faithfully; engineers' verdict pending

_Date: 2026-11-27_

The 9 ledgers from T-001's ledger condition have 133 entries. 120 cite a
source, and all 120 match the verified source index exactly. 13 say "Source:
none". Those are project-specific questions the books don't cover: appointment
lengths, time zones and DST, linking a driver to a van, stop alerts firing
once rather than every minute, a server clock in UTC. The books supplied the
general questions and the model added the specific ones.

The ledger also kept questions it never raised in the chat (fleet Q13 tablet
authentication, Q17 whether the alert job is running, both marked "not raised
with user yet"). No ledger has a build-or-buy entry, consistent with [E-012].

The handout for engineers is engineer/workspace/handout/handout.md. It holds
two ledgers (fleet, clinic) with the developer's first two messages and four
questions, and it does not mention the hypothesis.

Confidence: high on citation accuracy. Usefulness to engineers is not yet
measured.

## [E-016] Looking points up in the books during a brainstorm: 35 of 41 found a source, 22 sharpened, 1 changed, 11 added

_Date: 2026-11-27_

Two brainstorms were written and frozen before any book lookup: a payments
wallet (21 points) and an AI support assistant on a hosted LLM (20 points).
Each point was then looked up among the 132 cards via a one-line index.

- **Sources found:** 35 of 41 points (wallet 19/21, assistant 16/20).
- **Sharpened:** 22 points gained a concrete rule, number or failure story
  (11 + 11).
- **Changed:** 1 decision. The wallet plan said balances are derived from
  entries (no balance row) and also said "lock the balance row". DDIA p.248
  shows Postgres snapshot isolation won't catch the overspend race without a
  real row or SERIALIZABLE.
- **Added:** 11 points the brainstorm missed (6 + 5), for example fencing
  tokens for a payout worker, failing closed when a fraud check is down, and
  keeping the assistant from starving the main app.
- **Books contributing:** 8 for the wallet, 9 for the assistant.
- **Disagreements surfaced:** 2, both on the wallet. Evans vs Kleppmann on
  rules that span units; Evans "ledgers are generic, buy or follow the
  published model" vs Accelerate "build the core in-house".
- **Out-of-era scenario:** transfer worked by treating the LLM as an
  untrusted, slow, expensive outside dependency. No card misled. The gaps are
  the LLM-specific points: hallucination, testing a non-deterministic
  component, handoff, feedback loop.
- **Page checks:** 4 of 4 key claims found in the PDF on the cited page or
  the one next to it.
- **Cost:** about 20K tokens of reading for both scenarios (index plus 44
  card extracts plus page checks).

Limits:

- I judged my own points, so "sharpen" is my call.
- The question list had been read earlier in the session, so the "before
  books" list is not a clean baseline.
- No thresholds were set in advance (the card was opened after the lookups,
  see CARD.md), so this is descriptive.
- Two scenarios.

Detail: engineer/workspace/brainstorm/results.md

Confidence: medium

## [R-004] SRE Workbook ch. 16 (canarying): 7 new "operate" cards, 7/7 quotes verified

_Date: 2026-11-27_

The full chapter (printed pp. 335–351, about 6,400 words, roughly 15K tokens
to read inline) gave 7 cards:
- canary before full rollout
- size and duration
- metrics
- comparing populations
- isolation
- separating change rates
- testing with copies

Each changes a concrete release decision:
- A 5% canary turns a release failing 20% of requests into a 1% overall error
  rate, which whole-service monitoring cannot see. Break metrics down by
  canary vs control (p. 349).
- Run one canary at a time (p. 344).
- Use metric windows no longer than the canary (p. 350).
- Canary at peak load, because performance defects show under load (p. 344).
- Synthetic load on a billing system can charge real cards (p. 351).

Two new links to earlier work: the wallet brainstorm ([E-016]) has a billing
path the book says cannot be safely load-tested, and the user's notify and
drop briefs ship config-like changes (feature flags, campaigns), which the
book names as a top incident trigger (p. 337).

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-005] SRE Workbook ch. 14 (configuration design): 6 new cards, 6/6 quotes verified

_Date: 2026-11-27_

The full chapter (pp. 301–314, about 4,800 words) gave 6 cards:
- ask users fewer configuration questions
- defaults
- configuration as code compiled to plain data
- validate meaning at commit time
- one owner and full history per piece of configuration
- safe configuration changes: gradual, reversible, hermetic, and
  self-reverting when they could lock operators out

These link to two earlier points:
- The AI assistant's prompts-as-config ([E-016] B14) inherits all of them,
  especially commit-time validation and staged pushes.
- ch. 16's "most incidents are binary or config pushes" (p. 337) is the
  reason this chapter matters.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-006] SRE Workbook ch. 9 (incident response): 6 new cards, 6/6 quotes verified

_Date: 2026-11-27_

The full chapter (pp. 175–194, about 7,700 words) gave 6 cards:
- declare incidents early, against agreed criteria
- roles: commander, communications, operations, plus a shared working
  document and rotation in long incidents
- mitigate first, with blunt generic tools built in advance
- communication: agreed channel, regular updates, templates, contact lists
- drills
- roll out only when people who can fix it are around

Two case studies supply the stories:
- **Google Home:** about two weeks of mitigations that were never declared
  an incident, then a Saturday at 100% rollout.
- **GKE CreateCluster:** 6 h 40 min; a rollback would have ended it about
  two hours earlier.

Link to earlier work: "mitigate first" depends on ch. 16's rollback ability
and ch. 14's hermetic configuration, and the cards cross-reference each
other.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-007] SRE Workbook ch. 10 (postmortems): 6 new cards, 6/6 quotes verified

_Date: 2026-11-27_

About 4,300 of the chapter's words were read in full. The example postmortem
documents (about 4,000 words) were skimmed for structure, because their
lessons are restated in the critique sections. That gave 6 cards:
- what a postmortem must contain: numbers, root cause and trigger, data
  links, and publication within a week
- action items that are owned, prioritised, measurable, tracked and
  preventative
- blameless language, including when a leader asks "who"
- sharing openly, with a central searchable store
- repeating incidents as a signal
- empty input means everything, a design lesson from the case study

The case study is itself a system-design lesson. An API treated an empty
filter as "no filter", and loose rate limits let one retry take thousands of
servers offline (p. 196). It sits with bsrs.blast-radius and
releaseit.many-callers-one-target.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-008] SRE Workbook ch. 8 (on-call): 7 new cards, 7/7 quotes verified

_Date: 2026-11-27_

About 7,400 words read, team-setup narratives skimmed. That gave 7 cards:
- **pager budget:** at most 2 incidents per 12-hour shift; response times
  matched to severity, from 5 minutes to a ticket; 12-hour shifts; at least
  50% project time
- **new alerts:** reviewed like code, a week in non-paging mode, approved as
  a team
- **pager load sources:** roll back first; 99.99% gives about 15 minutes of
  budget per quarter; flags and draining
- **fix the class:** point, systemic and monitoring fixes; break-even about
  30 pages for a 120-hour project
- **page data:** a placeholder bug per page; a 21-day trailing average
- **playbooks**
- **ownership in mixed rotations**

The SRE Workbook's five everyday-work chapters done so far (canarying,
configuration, incidents, postmortems, on-call) now cross-reference each
other: roll back first, flags, small releases and blameless follow-up.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-009, R-010] SRE Workbook ch. 4 (monitoring) and ch. 17 (team overload): 7 new cards, 7/7 quotes verified

_Date: 2026-11-27_

**Ch. 4, 4 cards:**
- **Monitoring system needs:** data stale by more than 4–5 minutes slows
  incident response; counters, percentiles, severity levels, suppression.
- **Metrics or logs:** metrics for alerts, logs for root cause; a label for
  a low-cardinality field, a scripted query for a high-cardinality one; one
  library writes both.
- **Monitoring as a system:** configuration as code, shared basic metrics,
  loosely coupled parts, three-tier tests for alert rules.
- **Metrics with purpose:** versions and flags, per-dependency metrics,
  saturation of every resource; every metric earns its place.

**Ch. 17, 3 cards.** It is about people overload, not request load:
- **Operational overload signs:** a 50% cap on operational work; perceived
  overload counts as overload; symptoms; measures chosen with the team.
- **Backlog triage:** one room, everything listed, drop when in doubt;
  triage every two weeks; at most about 10 open tickets per person.
- **Overload recovery:** a manager dedicated to the team, a better load
  metric, time-limited silencing, handing a service back.

With these, the SRE Workbook's everyday-work chapters are done: 7 of 8
(ch. 15 "Configuration specifics", which is mostly Jsonnet worked
examples, is deferred). Toil (ch. 6) is still open.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-010] Correction: count of SRE chapters done

_Date: 2026-11-27_

The entry above says "7 of 8". The correct count: 7 everyday-work chapters
are now carded (16 canarying, 14 configuration, 9 incidents, 10 postmortems,
8 on-call, 4 monitoring, 17 team overload). 2 remain: ch. 6 "Eliminating
Toil" (not started) and ch. 15 "Configuration Specifics" (deferred, mostly
Jsonnet examples).

## [R-011, R-012] SRE Workbook ch. 6 (toil), ch. 5 remainder (burn-rate alerting), ch. 1 (incentives): 7 new cards, 7/7 quotes verified

_Date: 2026-11-27_

**Ch. 6, 5 cards:**
- **Identify and measure toil:** experience and intuition are not
  repeatable; four-nines plus nine four-nines dependencies gives three nines.
- **Strategies:** rejecting the toil is the first option; human-backed
  interfaces, then self-service.
- **Uniformity:** cattle, not pets; "buying the gnome".
- **Safe automation:** an independent blast-radius limit; hand off to a
  human when unsafe.
- **Pragmatics:** three years of analysis was unnecessary; plan for
  automation's long life.

**Ch. 5:** the multiwindow, multi-burn-rate table for a 99.9% SLO: page at
14.4× over 1 h and 5 min, page at 6× over 6 h and 30 min, ticket at 1× over
3 d and 6 h. Duration clauses are rejected.

**Ch. 1:** incentives. Numeric targets get gamed; parity of esteem;
withdrawing support only makes sense at scale.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-013, batches 1–2] System Design Interview ch. 4–8: 8 new cards, 8/8 quotes verified

_Date: 2026-11-27_

- **Rate limiter:**
  - algorithm choice: token bucket for bursts, leaking bucket for a steady
    rate; fixed windows let 2× through at the edges; Cloudflare's sliding
    counter was wrong on 0.003% of requests;
  - running it distributed: atomic counters instead of locks, a central
    store instead of sticky sessions, 429 with retry headers.
- **Consistent hashing:** `hash % N` moves most keys; 100–200 virtual nodes
  bring the spread to 10%–5%.
- **Key-value store:**
  - consistency vs availability under a network split;
  - quorum tuning: W + R > N, typically N = 3, W = R = 2;
  - conflicts and failures: vector clocks, gossip, hinted handoff, Merkle
    trees.
- **Unique IDs:** Snowflake 64-bit layout, 4,096 IDs per ms per machine,
  about 69 years.
- **Short codes:** 62^7 ≈ 3.5 trillion; 301 vs 302 trades server load
  against analytics.

These sit with ddia.retry-twice, ddia.lose-recent-writes and
ddia.prevent-or-apologize. Xu gives the mechanisms; Kleppmann gives the
caveats.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-013] System Design Interview ch. 4–15 complete: 18 cards, 18/18 quotes verified

_Date: 2026-11-27_

Batches 3–5 added 10 cards:
- fetching from many hosts
- crawler robustness
- notification pipeline
- fanout (push, pull, hybrid)
- server push (WebSocket, presence by heartbeat)
- message storage and sync
- precomputed top-k
- upload pipeline (pre-signed URLs, task graph)
- CDN cost (about $150K a day for the example; long tail)
- file sync (blocks, delta sync, first write wins, long polling)

Xu's chapters are worked mechanisms. Most cards pair with a DDIA, Release
It! or BSRS card that gives the caveat or the failure story, for example
sdi.fanout with ddia.load-shape, sdi.quorum-tuning with ddia.lose-recent-writes,
and sdi.upload-pipeline with bsrs.hold-sensitive-data.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-014, part 1] DDIA ch. 3, 4, 10: 9 new cards, 9/9 quotes verified

_Date: 2026-11-27_

Each chapter was read summary-first, and only the sections that drive
decisions were read in full (about 19K of roughly 60K words).

- **Ch. 3:**
  - storage-engine choice: test with your own workload; LSM compaction can
    fall behind silently;
  - index design: column order in multi-column indexes; spatial and fuzzy
    indexes;
  - in-memory data: the speed comes from avoiding encoding overhead, not
    from skipping disk reads;
  - OLTP vs analytics: small companies rarely need a warehouse.
- **Ch. 4:**
  - compatibility in both directions: data outlives code; preserve unknown
    fields;
  - encoding format: built-in serialisation is a security and lock-in
    trap; JSON loses precision above 2^53;
  - remote calls: don't make remote look local; REST for public APIs.
- **Ch. 10:**
  - batch-job design: don't write record by record into production; build
    and swap; human fault tolerance;
  - raw data first: "raw data is better".

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-015] DDIA gap-fill, ch. 6–9 and 11: 10 new cards, 10/10 quotes verified

_Date: 2026-11-27_

Each unread section was checked against the existing ddia.* and sdi.* cards
first, and only true gaps were carded:
- **Ch. 6:** partition scheme (local vs global secondary indexes);
  rebalancing (human in the loop, because automatic rebalancing plus
  automatic failure detection can cascade).
- **Ch. 7:** lost updates (ORMs make unsafe read-modify-write easy; MySQL
  repeatable read doesn't detect them); isolation level ("nobody really
  knows what repeatable read means").
- **Ch. 8:** failure-detection timeouts; clocks (silent data loss rather
  than a crash; last write wins drops writes).
- **Ch. 9:** when linearizability is needed (slow all the time; use
  ZooKeeper or etcd); distributed transactions (in-doubt locks; the
  coordinator is a database).
- **Ch. 11:** queue or log (load balancing plus redelivery reorders);
  event time (processing-time windows invent spikes; three timestamps for
  device events).

DDIA now has 46 cards. What remains unread is mechanism or already covered:
leader-based replication basics, leaderless quorums (sdi.quorum-tuning), the
ch. 12 ethics section (ddia.personal-data), and algorithm internals.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-015] Correction: DDIA card count

_Date: 2026-11-27_

The entry above says DDIA now has 46 cards. The correct count is 34: 15 from
R-001, 9 from R-014 and 10 from R-015. The skill holds 215 cards in total.

## [R-016] BSRS ch. 7, 14–16, 18: 7 new cards, 7/7 quotes verified

_Date: 2026-11-27_

- **Ch. 7:**
  - patch readiness: rebuild often; immutable images; speed by severity;
    patch the "top hits" before chasing zero-days;
  - front layer: one edge for TLS, DDoS, protocols and overload, so "not
    every layer … needs its own load protection".
- **Ch. 14:**
  - deploy what was reviewed: mandatory review, automation, verify
    artifacts not people, configuration as code, no secrets in the repo;
  - provenance policies: inline provenance (the 497,129-record empty-file
    hash), one policy per deployment, actionable errors, breakglass.
- **Ch. 15:** investigation logging: immutable central logs; about 200
  days to discovery; a week of logs may be useless; secure debugging
  endpoints; metadata is sensitive.
- **Ch. 16:** disaster readiness: risk matrix; delegates; backup
  communication channels; audit backups and alerts.
- **Ch. 18:** recovering from a compromise: the attacker reacts; don't
  restore the compromise; quarantine; rotate credentials.

Deferred: ch. 12–13 (writing and testing code) belong in a coding-practices
brain (T-006). Ch. 3 and 17 overlap existing cards. BSRS now has 22 cards.

Confidence: high on extraction accuracy. The cards' usefulness is untested.

## [R-017] Finding: DDD unread chapters, 12 cards for the brain

_Date: 2026-11-27_

Read Evans's pattern statements (the "Therefore:" passages) in ch. 3, 5, 6, 9, 10 and 16, plus the pages around them that hold the conditions and warnings. Twelve cards came out, all verified (12/12 quotes found on the cited pdf page). Overlap with the existing 15 ddd.* cards was avoided: evolving order is already ddd.upfront-structure, and aggregates are already ddd.consistency-boundaries.

- New cards: modelers-write-code, same-thing-over-time (entity vs value), business-activity-or-plumbing (services), modules-by-concept, stored-data-breaks-rules (reconstitution), direct-lookup-roots (repositories), database-role, domain-literature ("read the book"), rule-as-object (specification), layers-by-rate-of-change, user-configurable-rules (knowledge level), plugin-framework-timing.
- Two cards carry warnings a brainstorm is likely to miss: configurable rules turn the people configuring them into meta-level programmers (pdf p. 406), and a pluggable component framework should be neither the first nor the second large-scale structure on a project (pdf p. 410).
- ddd.domain-literature is Evans's own case for this project's premise: when a field has textbooks, start the model from them (pdf p. 199).
- Deferred to the coding-practices brain (T-006): all of ch. 10 supple design (intention-revealing interfaces, side-effect-free functions, assertions, conceptual contours, closure of operations, declarative design) and factories (pdf p. 128), which are code-level.
- Not carded: system metaphor (pdf p. 389), judged rarely actionable in a brainstorm. Ch. 1 was not read in this pass.
- The skill now has 234 cards.

Confidence: high for the quotes and page cites; medium for the [inferred] skip-when lines, which are my reading, not Evans's.

## [E-018] Finding: keyword search lost recall as the brain grew; BM25 recovers most of it

_Date: 2026-11-27_

E-016's 41 frozen brainstorm points were run through `search`, one query per point made of every content word in the point, over the 132 cards that existed at E-016 and over all 234. Gold = the 61 card links E-016 made, plus 24 links to new cards judged from index lines before any search ran (gold_new.md, hashed first).

| Ranking | old links, 132 cards | old links, 234 cards | new links, 234 cards |
|---|---|---|---|
| match count (shipped in E-017) | 48% (29/61) | 30% (18/61) | 38% (9/24) |
| BM25, k1 1.2, b 0.75 | 48% (29/61) | 41% (25/61) | 42% (10/24) |

Figures are top-15 recall.

- The match-count ranking lost 18 points as cards were added; BM25 loses 7. Most of the loss came from the ranking, which scored a common word like "data" the same as a rare one and broke ties alphabetically.
- Search was already weak at 132 cards (48%). E-016's results came from reading the index, not from search.
- Limits: the queries are every content word of a point, not the two to four keywords an agent would type; relevance of the new cards is my judgement from 110-character index lines; one run, no tuning, so no held-out set was needed, but also no estimate of noise. The new-card difference is one card.
- The index printout is now 33,084 characters, about 8K tokens; SKILL.md said 4.5K.

Confidence: high that the match-count ranking degraded with growth (same queries, same gold, only the card set changed); medium on the size of BM25's improvement, given one query style and one judge.

## [R-018] Finding: Accelerate and Advanced Microservices, 12 cards

_Date: 2026-11-27_

Accelerate: read Appendix A (the 24 capabilities), then the chapter passages behind the ones that change a decision. Advanced Microservices: mapped ch. 2–9 by headings, read 12 sections. 12 cards, every quote found on the exact cited page.

- Accelerate (5): change-approval, branch-lifetime, delivery-metrics, always-deployable, who-writes-tests. The strongest one for a brainstorm: in the authors' survey data, approval by a body outside the team was negatively correlated with lead time, deployment frequency and restore time, and not correlated with change fail rate; they recommend peer review plus a deployment pipeline, and show how that meets segregation of duties (pdf p. 105).
- Advanced Microservices (7): error-contract, service-discovery, trace-every-request, api-change-policy, consumer-access, language-count, patches-welcome.
- Disagreement recorded on microservices.language-count: Hunter wants a few core languages company-wide (floor(sqrt(developers/5)), p. 166); Accelerate found teams choosing their own tools did better (accelerate.team-tool-choice).
- Not carded, already covered: Accelerate monitoring and proactive notification (SRE monitoring cards); Hunter's when-to-use-which-store (ddia.data-relationships, sdi.relational-or-not); Hunter's alerting (SRE pager cards). Not read: Hunter ch. 3 (deployments), ch. 8 (documentation), API standards and transports in ch. 2; Accelerate ch. 3, 8, 10, 11 (culture, product, leadership).
- Two text problems handled: the Accelerate PDF drops ligatures ("Th", "fi", "ff"), so its quotes were verified with those letter pairs removed per word on both sides; the Advanced Microservices PDF's printed-page offset steps from 15 to 12 across the book, so `lookup.py page` now takes stepped offsets.
- The verifier's next-page tolerance hid one off-by-one cite in this batch (fixed); whether earlier batches have the same problem is T-009.
- The skill now has 246 cards; the index printout is 34,915 characters.

Confidence: high for quotes and page cites; Accelerate's findings are correlations from cross-sectional survey data, and the cards say "in the authors' data" where it matters.

## [R-019] Finding: exact-page audit of all 246 evidence quotes (T-009)

_Date: 2026-11-27_

Every card's evidence quote was looked up on the exact page `lookup.py page` opens, using the skill's own offsets, with each book re-extracted by pdftotext -layout.

| Result | Cards |
|---|---|
| on the cited page | 242 |
| starts on the cited page, runs onto the next | 2 |
| on the cited page, confirmed by eye only | 1 |
| on the neighbouring page (fixed) | 1 |

- The miscite: ddd.rule-as-object, written today in R-017. Its quote and its factory branch are on pdf p. 206, not 205. My R-017 extraction window ran past the page break, and the old verifier accepted the next page. Source, branch and story pages corrected in both card files.
- The eye-only case: releaseit.per-visitor-server-state, p. 155. Release It! repeats the sentence as a pull-quote beside the body text, and both text extractions interleave the two copies, so no tool output holds the sentence in one piece.
- verify.py now requires the quote to be on the cited page or to start there. Re-run on the R-017 scratch copy, it flags the old cite.
- Limit: only the quote's page is checkable. Page numbers inside branches and stories paraphrase the book and were not audited, except on the miscited card, where each was found by text search.

Confidence: high. One run over every card, and the miscite was found by the check itself, not by spot-reading.

## [R-020] Finding: multi-tenant SaaS from AWS and Azure guidance, 7 cards (first web sources)

_Date: 2026-11-27_

Read AWS "SaaS Tenant Isolation Strategies" (Aug 2020) pp. 1–14, 29–37 and "SaaS Architecture Fundamentals" (Aug 2022) pp. 9–17, 25–33, and four Azure Architecture Center pages (tenancy models, tenant life cycle, updates, noisy neighbour antipattern; updated June 2025). 7 cards, every quote found on the cited PDF page or in the named Azure section.

- New cards: saas.silo-pool-bridge, saas.isolation-not-auth, saas.noisy-neighbour, saas.control-plane, saas.one-version-for-all, saas.tenant-lifecycle, saas.what-is-a-tenant.
- The two strongest for a brainstorm: "Authentication and authorization are not equal to isolation" (AWS isolation, p. 2), with the rule that isolation should not be left to each developer; and Azure's advice to keep the commercial subscription state apart from the technical tenant state, with transitions that tolerate duplicate, delayed and out-of-order events.
- Overlaps recorded, not re-carded: noisy neighbour vs releaseit.protect-critical-callers and sdi.rate-limit-*; shared isolation mechanism vs bsrs.shared-enforcement-framework.
- Mechanics for web sources: cards carry a [doc key]; the AWS PDFs keep printed pages (offsets 5 and 4); Azure pages are cited by section heading. Copies are saved in the skill's sources/ folder; `lookup.py page DOC` opens them, and the cite audit checks them.
- Limits: vendor-written guidance that leans toward the vendor's own services; AWS pages are 3–6 years old; Azure pages change, so the saved copy (2026-11-27) is the cited version.
- Skill now 253 cards.

Confidence: high for quotes and pages; medium on how far these generalise beyond B2B SaaS on a public cloud.

## [R-021] Finding: local-first software (Kleppmann et al., Onward! 2019), 6 cards

_Date: 2026-11-27_

Read the paper's comparison of storage and sync infrastructure (pp. 165–168) and its findings and practitioner advice (pp. 171–175). 6 cards, every quote on the cited page.

- New cards: localfirst.primary-copy, localfirst.who-writes-the-merge, localfirst.conflict-investment, localfirst.history-growth, localfirst.offline-by-default, localfirst.revoking-device-copies.
- Relation to ddia.offline-or-multi-region-writes: sharpened, not contradicted. DDIA warns that last-write-wins silently loses writes; the paper reports that field-level merging with generic defaults was enough in all three prototypes ("Conflicts are not as significant a problem as we feared", p. 172).
- Weight of that evidence: a five-person team plus about ten outside testers, no formal evaluation (p. 171). The card says so, and its skip-when keeps money and safety records out of it.
- Dated statements kept as dated: Firebase, CloudKit and Realm as the 2019 sync options; Automerge not yet advisable in production (p. 173). Nothing after 2019 was added from memory.
- Two branches are marked [inferred] because the paper raises the problem but not the fix: bounding history by a maximum offline period, and how to revoke data already on a device.
- Mechanics: web PDFs are now extracted as plain text in `page` and the audit (two-column layout); the AWS cards still verify. Skill now 259 cards.

Confidence: high for quotes and pages; low-to-medium for generalising the conflict finding beyond the prototypes' document-editing use.

## [R-022] Finding: AWS Builders' Library, 8 cards and one disagreement with Release It!

_Date: 2026-11-27_

Read eight articles (2019–2021): avoiding fallback (in full), and the decision sections of static stability, shuffle sharding, caching, queue backlogs, rollback safety, fairness in multi-tenant systems, and constant work. 8 cards, every quote found in the saved article.

- New cards: bl.avoid-fallback, bl.static-stability, bl.shuffle-sharding, bl.cache-modes, bl.queue-backlog, bl.rollback-safety, bl.quota-experience, bl.constant-work.
- Disagreement recorded on both cards: Release It! designs fallback modes for features whose dependency is down; Amazon "almost never" uses fallback, because paths that run only during failures are untested, can fail themselves and widen outages. Its 2001 story: a cache-failure fallback to direct database queries took down the whole site and the fulfilment centres. The two agree on failing fast with a clear error. Dropping a feature is not fallback in Amazon's sense.
- Overlaps noted on the cards rather than re-carded: queues (ddia.queue-or-log), rollback (ddia.compatibility-both-ways), quotas (saas.noisy-neighbour, sdi.rate-limit-algorithm), static stability (sre.site-loss, bsrs.dependency-down).
- Skipped as already covered: retries and backoff, idempotent APIs, load shedding, hands-off deployments.
- Citation limits: no page numbers (cards name sections); the saved pages show some authors only by first name, so citations give title and date, not authors. `page bl-<article> WORDS` matching is loose because the page markup runs headings into their paragraphs.
- Skill now 267 cards.

Confidence: high for quotes; these are single-company practice reports, not studies, which the cards' wording reflects ("Amazon found", "Amazon calls").

## [R-023] Finding: LLM features from OWASP Top 10 for LLM Applications 2025 and Anthropic's agents article, 7 cards

_Date: 2026-11-28_

Read OWASP entries LLM01, 02, 05, 06, 07, 08, 10 (descriptions and mitigations) and the decision sections of Anthropic's "Building effective agents" (Dec 2024). 7 cards, every quote found in the saved source.

- New cards: llm.simplest-that-works, llm.tool-permissions, llm.output-untrusted, llm.system-prompt-not-control, llm.retrieval-permissions, llm.unbounded-consumption, llm.agent-tool-design.
- The design core: OWASP says it is unclear whether fool-proof prevention of prompt injection exists, so the decisions are about limiting damage: narrow tools, the user's own permissions, authorization in downstream systems ("complete mediation"), human approval for high-impact actions, output treated as untrusted input.
- Overlaps noted on the cards: bsrs.smallest-trusted-core and bsrs.damage-by-access (least privilege), saas.isolation-not-auth (retrieval across tenants), bsrs.cheapest-overload and bl.quota-experience (cost abuse).
- Not carded: LLM03 supply chain, LLM04 data and model poisoning, LLM09 misinformation (model-building or content concerns more than system design for an app team).
- SKILL.md's "not covered" paragraph now lists only hallucination and grounding, evaluating non-deterministic output beyond "measure and iterate", and human handoff.
- Skill now 274 cards.

Confidence: high for quotes; OWASP entries are consensus guidance, Anthropic's article is one vendor's practice.

## [R-024] Finding: DORA 2024 report, 3 cards and one revision to an Accelerate card

_Date: 2026-11-28_

Read the executive summary and the passages on delivery metrics (pp. 9–12), AI's downstream impact (pp. 32–40), platform engineering (pp. 49–54) and cloud (p. 75) of the 2024 Accelerate State of DevOps report. The 2025 report is behind a Google Cloud form and was not used. 3 cards, every quote on the cited page.

- dora.ai-adoption-delivery: a 25% rise in AI adoption went with estimated gains in productivity (2.1%), documentation quality (7.5%) and code quality (3.4%), and estimated drops in delivery throughput (1.5%) and stability (7.2%). The authors' reading: AI does not improve delivery without small batches and robust testing.
- dora.internal-platform: platform users had 8% higher individual productivity and 10% higher team performance, but 8% lower throughput and 14% lower change stability; mandatory exclusive use went with a further 6% drop in throughput.
- dora.cloud-flexibility: lift-and-shift without using cloud flexibility may be worse than staying in the data center.
- Revision: accelerate.delivery-metrics now carries a "books differ" line: five metrics (rework rate added; failed deployment recovery time), and throughput and stability starting to separate.
- Not carded: stable priorities, user-centricity, transformational leadership (organisational, not system design).
- Mechanics: the 39 MB PDF is bundled as page-numbered text; `page dora-2024 N` and the audit read it. Skill now 277 cards.

Confidence: high for quotes; these are survey associations with 89% uncertainty intervals, which the cards state.

## [R-025] Finding: Google API Improvement Proposals, 5 cards

_Date: 2026-11-28_

Read the openings and must/should rules of AIP-121, 151, 154, 155, 158, 164, 180, 185, 193, and the rationale passages of the five carded ones. 5 cards, every quote found in the saved AIP.

- New cards: aip.long-running-operations, aip.etag-freshness, aip.paginate-from-start, aip.soft-delete, aip.what-breaks-clients.
- The sharpest: paginate from the first release, because adding pagination later breaks old clients that assume they got every item (AIP-158, AIP-180); page tokens must be opaque, because users who can parse them will.
- Restatements, not carded: AIP-193 errors (microservices.error-contract), AIP-185 versioning (microservices.api-change-policy; Google exposes only major versions), AIP-155 request IDs (ddia.retry-twice), AIP-121 resource-oriented design (microservices.split-by-nouns-and-verbs).
- One verification snag: a quote spanning a markdown link failed to match; the card now quotes the preceding sentence.
- Skill now 282 cards.

Confidence: high for quotes; AIPs are Google's internal standard and are revised over time (AIP-164's changelog has a 2026-04-28 entry).

## [E-019] Finding: search at 282 cards; whole design points beat three keywords; web cards reachable

_Date: 2026-11-28_

Same 41 frozen points as E-016 and E-018, BM25 as shipped, top-15 recall. Gold: E-016's 61 links, gold_new.md (24), and gold_newer.md (17 links to the 48 cards added after 234, judged and hashed before the run).

| Card set | Query | E-016 links | gold_new | gold_newer |
|---|---|---|---|---|
| 132 | whole point | 49% (30/61) | — | — |
| 234 | whole point | 39% (24/61) | 42% (10/24) | — |
| 282 | whole point | 39% (24/61) | 42% (10/24) | 59% (10/17) |
| 282 | 3 keywords | 23% (14/61) | 21% (5/24) | 29% (5/17) |

- No crowding from 234 to 282. The 234 figure re-measures at 39% (card 9 had 41%) because card text was edited since; the comparison here is like for like.
- Whole points beat three keywords by 19 points overall (43% vs 24%). The keywords were chosen by rule, without looking at cards, and the rule picked some weak words, so an agent would probably do better; the guidance to pass the whole point holds either way, since it costs nothing.
- The web-source cards are easier to reach than the book cards (59%); their misses are listed on card 18.
- Searching remains under half recall, so reading the index stays the primary route (SKILL.md step 3, unchanged).

Confidence: high on the direction of the query-style gap; medium on its size (one keyword rule, one judge).

## [E-020] Finding: the brain on three AI-service architectures

_Date: 2026-11-28_

Enterprise AI search (Glean-style), cloud coding agent (Devin/Cursor/Codex-style) and ambient clinical scribe (Abridge-style), each grounded in one web search of public material, 19 of my own points per design, then the skill workflow.

| Design | Confirm | Sharpen | Change | No card | Added |
|---|---|---|---|---|---|
| Enterprise AI search | 4 | 13 | 1 | 1 | 3 |
| Cloud coding agent | 3 | 14 | 1 | 1 | 2 |
| Ambient clinical scribe | 3 | 14 | 0 | 2 | 4 |

- Changes: a connector re-sync that deletes what is missing from a listing would wipe a source on an empty API response (SRE Workbook p. 196); resuming a coding task on a new VM lets the paused old VM push over it, so pushes need a fencing check (DDIA p. 303).
- Where the value came from: mostly the operations, security and data books (SRE Workbook, BSRS, DDIA, Release It!). The llm.* cards mostly confirmed AI-specific points; I wrote those cards, so the confirmation says little.
- Recurring gap, all three designs: evaluating model output and catching hallucination. The SRE Workbook's "golden data" (p. 269) is the nearest card-backed answer.
- Limit: I wrote the cards and know the index, so my "own points first" are contaminated; a fresh agent would likely get more from the brain, not less.

## [R-026] Finding: applied-llms.org, 8 cards on evaluation, grounding and running LLM features

_Date: 2026-11-28_

Read 23 of the article's sections (retrieval, workflows, caching, fine-tuning, all of evaluation and monitoring, data, working with models, product, strategy). 8 cards, every quote found in the saved copy.

- New cards: applied.eval-from-day-one, applied.hallucination-guardrails, applied.pin-models, applied.retrieval-baseline, applied.look-at-the-data, applied.hitl-and-risk, applied.buy-generic-llm-features, applied.api-or-self-host.
- Closes most of the gap E-020 found in all three designs: concrete eval practice (assertions from real samples with three or more criteria; pairwise model judges with order swapped; binary or pairwise human labels) and grounding (a 5–10% baseline of factual inconsistency; deterministic "I don't know" when retrieval finds nothing; code-verified citations).
- A build-or-buy rule for AI features (T-005's subject) now has its own card: the authors name a docs chatbot and a knowledge-base support bot, E-016's scenario B, as features a product company should buy.
- Agrees with llm.simplest-that-works on deterministic workflows over agents; not duplicated.
- Skill now 290 cards. Still uncovered: human handoff; enterprise model-traffic plumbing (parts 2–3).

Confidence: high for quotes; practitioner experience from six authors, with figures as of 2024.

## [R-027] Finding: Chip Huyen's generative AI platform, 5 cards and one disagreement

_Date: 2026-11-28_

Read 13 decision sections of "Building A Generative AI Platform" (July 2024). 5 cards, every quote found in the saved copy.

- New cards: genai.model-gateway, genai.router, genai.pii-before-external-api, genai.guardrails-vs-streaming, genai.cache-layers.
- Disagreement, recorded on genai.model-gateway and bl.avoid-fallback: Huyen's gateway routes to alternative models when the primary API fails; Amazon avoids fallback paths that only run during failures. Reconciled on the card: split traffic across providers continuously.
- Partly closes the handoff gap: escalate to a human on key phrases or by a model's decision (genai.guardrails-vs-streaming).
- Not carded: observability (applied.look-at-the-data, microservices.trace-every-request), write actions (llm.tool-permissions), orchestration (llm.simplest-that-works), text-to-SQL (applied.buy-generic-llm-features).
- Added an [inferred] branch to genai.cache-layers: include permissions or tenant in cache keys.
- Skill now 295 cards. Still uncovered: enterprise network isolation and identity for model traffic (part 3).

Confidence: high for quotes; one practitioner's synthesis, tool names as of 2024.

## [R-028] Finding: Azure Architecture Center AI guidance, 7 vendor-neutral cards

_Date: 2026-11-28_

Read the decision sections of three pages (gateway guide, multiple-backends guide, baseline chat reference architecture; updated 2026). 7 cards, every quote found in the saved pages, written without product names where the decision is general.

- New cards: azai.gateway-costs-and-risks, azai.chargeback-and-quota, azai.conversation-ownership, azai.chat-state-and-recovery, azai.agents-as-code, azai.agent-permission-boundaries, azai.private-model-traffic.
- The sharpest: conversation IDs from the client must be checked for ownership on every request, because an agent service that authorizes at project level will read or write any conversation it is given ("Don't trust conversation identifiers from the client").
- Balance against genai.model-gateway: Azure lists the gateway's own costs (single point of failure, wider attack surface, sees all prompts) and when not to use one.
- Thread T-008 (prompts and model settings as configuration) answered from azai.agents-as-code, applied.pin-models and applied.eval-from-day-one.
- Not carded: multiregion design (restates sre.site-loss and sdi.lose-a-data-center).
- Skill now 302 cards. Uncovered for AI systems: handoff design beyond escalation.

Confidence: high for quotes; vendor guidance for its own platform, generalised on the cards.

## [R-029] Finding: AWS Well-Architected Generative AI Lens, 8 vendor-neutral cards

_Date: 2026-11-28_

Read the scenarios (multi-tenant AI platform, autonomous call center, knowledge worker co-pilot) and the best practices most likely to add decisions (agent timeouts and stopping conditions, failure recovery, cost-aware filtering, data poisoning, region failover, vector sizes) of the 261-page lens, version of 2025-11-19. 8 cards, every quote on its cited printed page (pdf page = printed + 8).

- New cards: awsai.handoff-with-context, awsai.agent-runtime-limits, awsai.derived-data, awsai.platform-split, awsai.guardrail-scope, awsai.combined-access, awsai.memory-contamination, awsai.chunk-and-embed.
- Closes the last listed AI gap: handoff to people beyond "escalate" (confidence threshold, customer preference, a task carrying history, context and recommended actions).
- New risks no earlier source named: synthesis across sources a user may read separately can reveal what they may not know ("inferential access control"); false facts spread through shared memory and need quarantine and provenance.
- Disagreements recorded on both cards: content logs (applied) vs metadata-only logs (lens); guardrails on all retrieved text (OWASP) vs only unverified text (lens).
- Not carded: region failover (restates sre.site-loss, with the note that index and agent tools must exist in the failover region), load testing, prompt and model catalogs, right-sizing, agent least privilege, the agentic AI patterns section (restates llm.simplest-that-works).
- The lens's chunking cost figures (30–50% processing, 200–400% storage) carry no measurement details; the card says so.
- Tool fix: audit.py normalisation now maps ffi and ffl ligatures; without it one correct quote read as not found.

Confidence: high for quotes; scenario designs are AWS examples, not measured deployments.

## [E-021] Finding: rerunning the Glean-style design against the 28 new AI cards

_Date: 2026-11-28_

Judged each card added since E-020 (applied 8, genai 5, azai 7, awsai 8) against the E-020 enterprise AI search answer. 13 new points, 9 sharpen, 3 confirm, 3 skip, 0 change.

- Closed: hallucination and grounding beyond citations (check in code that each cited source was retrieved; empty retrieval answers "I don't know" without a model call).
- Partly closed: answer quality when staff may not read customer data. Methods are carded; the conflict between reading real outputs daily and logging metadata only is now on both cards, not resolved.
- Still open: ranking quality; identity matching across sources; re-sync deletion rules.
- New points were mostly security and plumbing missing from E-020: conversation ownership checks, answer caches keyed by the user's permissions (an inferred branch on genai.cache-layers), private model traffic, permissions across combined sources, agent run limits, model pinning.
- This revises the [E-020] note that the AI cards "mostly confirmed": for this design the 28 newer cards added more points (13) than the index scan did in E-020 (3).
- Limit: not blind; I wrote the design and the cards, and judged them myself. One design of three.

Confidence: medium.

## [R-030] Finding: search ranking evaluation, 5 cards

_Date: 2026-11-28_

Read chapter 8 of Manning, Raghavan & Schütze, "Introduction to Information Retrieval" (sections 8.1, 8.2, 8.4-8.6; user's local copy) and two papers: Joachims et al. 2005 on clicks as feedback, Thomas et al. 2024 on model-written relevance labels at Bing. 5 cards, every quote on its cited page.

- New cards: ir.test-collection, ir.which-metric, ir.ab-test-ranking, ir.clicks-are-relative, ir.model-relevance-labels.
- Closes E-021's open item "ranking quality": a test set of at least 50 information needs written by domain experts, tuned on a separate development set (pp. 152-153, 164); judge agreement is only "fair" (kappa 0.67-0.8), but swapping judges rarely changes which system wins, so compare versions rather than claim absolute quality (p. 166).
- For enterprise search the book names the metric: user productivity, time spent looking for information (p. 169).
- Clicks: trust bias held even when the top two results were secretly swapped (Joachims p. 5); "clicked beats skipped above" agreed with explicit judgments 80.8% of the time against 89.5% between judges (p. 6). Lab study, 34 and 22 undergraduates, 2005.
- Model labels: selected against gold labels from real searchers; at Bing +28% accuracy over typical crowd workers at 1/20 the cost (Thomas p. 8, Bing's own resources); retraining the ranker on them gave about six months' improvement in one step (p. 9); results shift unpredictably with prompt paraphrases, so the gold set stays.
- Evaluation when staff may not read customer data: only an inferred branch (run the labelling model inside the customer's environment, gold labels from that customer's users). Still partly open.
- Tool fix: audit.py routed cards by id prefix before the [doc] tag, so paper-sourced ir.* cards were checked against the book; it now reads [doc] from the source line first.

Confidence: high for quotes; the Bing figures are one company's own report.

## [R-031] Finding: free sources on GPU serving and its effect on AI application design

_Date: 2026-11-28_

Six web searches; ~/code/books has none (its AI books predate language-model serving). Bridge rows: (1) cost counted in tokens, (2) prompt phase vs reply phase, (3) memory per conversation, (4) batching and the latency/throughput trade, (5) reuse of shared prompt openings, (6) slow capacity and overload. Row marks are from search summaries, not reading.

- Production write-ups from chat products (the bridge itself): Mooncake, Kimi's serving system (arXiv 2407.00079, FAST 2025 best paper; rows 2, 3, 5, 6; early rejection using predicted output length; Kimi handles 75% more requests); DeepSeek V3/R1 inference overview (GitHub, March 2025; rows 1, 4, 5, 6; figures such as 56.3% prompt-cache hits and a 545% theoretical margin seen only in secondary coverage); Anthropic "A postmortem of three recent issues" (Sept 2025; routing by context length across hardware pools, sticky routing, quality bugs from hardware differences).
- Practitioner guides: Databricks "LLM Inference Performance Engineering" (rows 1, 2, 4; latency = time to first token + time per output token × output tokens); Kiely, "Inference Engineering" (free book from Baseten, a vendor; NVIDIA GPUs); Bekman, "Machine Learning Engineering" (open book; not checked this session).
- Foundations: "How to Scale Your Model" (Google DeepMind authors, free; TPU-focused; Part 7 inference, Part 8 serving); Horace He, "Making Deep Learning Go Brrrr" (not checked).
- Serving research (GPU side only, from memory, not checked): Orca (OSDI 2022, continuous batching), vLLM (SOSP 2023, memory paging), DistServe and Sarathi-Serve (OSDI 2024), Splitwise (ISCA 2024, Azure traces).
- App side: provider documentation on token-based rate limits, prompt caching and batch processing (not checked); AWS lens inference sections already saved.
- Recommended order: production write-ups (Mooncake, DeepSeek) for the GPU side; provider docs plus the AWS lens for the app side; research papers only for gaps.

Confidence: medium (existence checked for most; contents mostly from summaries).

## [R-032] Finding: GPU serving from production write-ups, 6 cards

_Date: 2026-11-28_

Read Mooncake (Kimi's serving platform; arXiv 2407.00079v5, sections 1, 5, 7, 8) and DeepSeek's V3/R1 inference overview (March 2025). 6 cards, neutral words. At the user's request a third source was dropped and is not to be used; the two cards that leaned on it were rebuilt on Mooncake. This supersedes that source's place in [R-031].

- New cards: gpu.two-latency-targets, gpu.overload-admission, gpu.count-tokens-not-requests, gpu.conversation-state-reuse, gpu.memory-per-conversation, gpu.capacity-over-the-day.
- Overload is the normal state for a model service: "processing every incoming request is neither economical nor realistic" (Mooncake p. 12). Load is measured as predicted latency against two targets (first token, time between tokens), not requests in flight. Rejecting before the prompt stage, and predicting the reply-stage load, cut rejections from 4,183 to 3,771 to 3,589 in a 23,000-request replay at twice speed (p. 17).
- The unit of capacity is tokens and per-conversation memory: DeepSeek's balancers even out input tokens and that memory per GPU; prices differ for cached input, other input and output ($0.14 / $0.55 / $2.19 per million).
- Saved state is matched by prompt opening (each block's key hashes all blocks before it, Mooncake pp. 5, 7); keeping the opening stable is an inferred rule, not stated.
- DeepSeek moves GPUs from serving to research and training at night and discounts off-peak prices.
- Correction to my earlier chat message: the cards are bl.queue-backlog (singular) and there is no bl.fairness card.
- Not carded: kernels, expert parallelism, communication overlap, hardware choice.

Confidence: high for quotes; both sources describe their authors' own systems.

## [R-033] Finding: the application side of GPU limits, 4 cards from provider docs and the AWS lens

_Date: 2026-11-28_

Read two model providers' documentation on rate limits, prompt caching and batch processing (OpenAI, Anthropic; fetched 2026-11-28) and the AWS lens's reply-length and provisioned-throughput pages. 4 cards in neutral words.

- New cards: gpu.provider-limits, gpu.prompt-caching, gpu.defer-to-batch, gpu.cap-reply-length.
- Limits run on three meters (requests, input tokens, output tokens per minute), and whichever fills first binds; both providers set them per organization or project, so per-user limits are the application's job. A ramp limit refuses sharp growth even within limits; one provider's rule of thumb above 1M input tokens a minute is at most 50% growth per 15 minutes.
- Caching: stable content first, changing content last, append rather than rewrite; reused input up to 95% cheaper, writes 1.25x to 2.5x the input price; summarizing or truncating history resets reuse. This supports the formerly inferred branch on gpu.conversation-state-reuse and adds a tension to gpu.memory-per-conversation.
- Providers differ: one counts only uncached input toward its input-token limit (2M limit at 80% hits carries 10M a minute).
- Batch: half price, more headroom, done within 24 hours (one provider: most within an hour); expired items are cancelled, so items need their own IDs for resubmission.
- Reply length: hard caps, brevity prompts, fixed keys where code reads the answer (AWS lens pp. 218-219).

Confidence: high for quotes; provider documentation changes often, and the saved copies are the cited versions.

## [E-023] Finding: the ChatGPT-at-scale answer rerun against the 10 GPU cards

_Date: 2026-11-28_

Each gpu.* card judged against the earlier ChatGPT answer: 1 change, 4 sharpen, 4 new points, 1 skip.

- Change: the baseline said a demand jump leaves only two choices, limit or refuse. DeepSeek moves GPUs between serving and research or training by time of day and discounts off-peak use, so capacity can also be taken back from deferrable work.
- Sharpened: per-plan message caps (count tokens and context, cap reply length), refusing fast (measure load as predicted latency, reject before the prompt stage, predict ahead), streaming (two latency targets).
- New: conversation-state reuse, prompt layout for caching, memory per conversation, deferring background calls.
- The baseline's not-covered item is partly closed: reuse of shared text is covered; the mechanics of batching are not.
- Limit: not blind; I wrote the baseline, the cards and the marks.

Confidence: medium.

## [R-034] Finding: how batching works, 2 engine-choice cards

_Date: 2026-11-28_

Read Orca (OSDI 2022) and vLLM (SOSP 2023). 2 cards, both for teams serving their own models; skip when the model is used through a provider's API.

- gpu.continuous-batching: with batching per request, early-finished requests cannot return and new ones wait for the whole batch (Orca p. 2); scheduling per generation step gave 36.9x throughput at the same latency on a 175B model (p. 2).
- gpu.memory-reservation: reserving memory for the longest possible reply left only 20.4-38.2% of it holding real state (vLLM p. 2); handing it out in blocks gave 2-4x throughput (p. 1); parallel samples and beam search share prompt memory (up to 55% saving, p. 4); under memory pressure the newest requests are preempted first and later swapped back or recomputed (p. 8).
- Inferred links recorded on the cards: on reserve-for-maximum engines the reply-length cap sets how many requests fit; under per-request batching one long reply delays every short one in its batch.
- Closes E-023's open batching item at the decision level. Kernels, parallelism and hardware stay out on purpose.

Confidence: high for quotes; both are research systems measured by their authors.

## [E-024] Finding: search at 327 cards; new cards reachable, older cards crowded

_Date: 2026-11-28_

BM25 as shipped, whole-point queries, top-15 recall. Gold for (B) hashed before the run.

| Test | 282 subset | 327 |
|---|---|---|
| E-016's 61 links (frozen 41 points) | 39% (24) | 31% (19) |
| gold_new (24 links) | 42% | 42% |
| gold_newer (17 links) | 71% | 65% |
| (B) 26 links to the 45 new cards, queries from answers written before them | — | 65% (17) |

- The new cards are reachable: 65%, against E-019's 59% for the web cards then new. Queries came from text written before the cards existed, so they were not worded to match them; the gold was mine.
- Crowding is real for the older cards: 8 points down. All five lost links slid from ranks 8-12 to 19, under longer AI and GPU cards; some of those may bear on the same points, since the old gold never judged them, so the loss of usefulness is likely smaller than 8 points.
- gold_newer at 282 reads 71% now against 59% in E-019; card text was edited since (added "books differ" lines and cross-references), so only like-for-like comparisons within this run hold.
- The user's own two GPU questions put 8 gpu.* cards each in the top 15.

Confidence: medium (one gold-writer, one ranking function).

## [O-note] Record edit: one source removed from earlier entries

_Date: 2026-11-28_

At the user's request, before the repository was made public, mentions of one dropped source were removed from [R-031] above, one CHANGELOG line and one closed card. This is the only edit to earlier append-only entries; nothing else in them changed.

## [E-028] Finding: `show` hid 18% of branch lines, and the skill now works without the books

_Date: 2026-11-28_

- Bug: `lookup.py show` printed only branch lines starting "if" or "after". 255 of 1,447 branch lines (18%) were dropped, across 88 of 327 cards, including every gpu.*, awsai.* and azai.* card and most llm.*, bl.*, applied.* cards, whose branches are written "label -> ...". Fixed: `show` now prints every branch line. Design sessions that read web-source cards through `show` before this fix (E-020 in particular) saw those cards without some branches; their results may understate what those cards add.
- Check results shipped with the skill (verified.tsv, from audit run 19): of 279 page-cited quotes, 276 on the cited page, 2 running onto the next, 1 confirmed by eye; of 48 section-cited quotes, 37 in the cited section, 11 in the saved page but not tied to the named section by the checker.
- A copy of the skill with no books and no saved web pages runs index, search and show in full, and `page` prints the recorded check and the source URL (tested in a scratch copy with an empty books folder).

Confidence: high.

## [E-029] Finding: Claude's recall of SICP, Clean Code and Refactoring is accurate; the value is in the disagreements

_Date: 2026-11-28_

12 everyday coding decisions; 36 claims written from memory about what SICP (2nd ed.), Clean Code (2008) and Refactoring (1st ed.) say, frozen by hash before any text was opened, then checked against the texts.

- 34 of 36 content-accurate (94%): 28 correct at the stated chapter or section, 6 correctly silent, 2 partly, 0 wrong, 0 invented.
- The two misses were claims of silence: SICP does set a naming convention (predicates end in "?", §1.1.7 note 22), and Refactoring ch. 2 does weigh the cost of indirection.
- Consequence: a brain that restates these books would add little. Build a small brain around decisions where the schools give different advice, with exact citations.
- The clearest shared question: adding new types versus new operations. SICP §2.4.3 (exercise 2.76) compares explicit dispatch, data-directed tables and message passing; Clean Code ch. 6 states the data/object anti-symmetry; Refactoring defaults to Replace Conditional with Polymorphism.
- Limits: canonical books only; chapter-level claims; recall of less canonical functional sources, and blurring when asked a question rather than about a named book, were not tested.

Confidence: high for these three books.

## [R-036] Finding: the coding-styles brain's first six cards

_Date: 2026-11-28_

Six decision cards from SICP (2nd ed.), Clean Code (2008) and Refactoring (1st ed.), in a new format: schools, tune (one line per direction), choose when, niche, and one checked quote per book.

- All 6 cards carry niche points not among the 36 claims recalled in E-029, and in all 6 the schools point different ways. 18 of 18 quotes found at the cited section or page; the checker rejected a right quote on a wrong page, a right quote in a wrong section, and an invented quote.
- Niche points that did not surface from memory: message passing "permits only generic procedures of one argument" (SICP §2.4.3 note 48); Fowler's exception to his own default, "polymorphism is overkill" for a few stable cases (p. 68); the order-of-assignments trap (SICP §3.1.3); output arguments versus changing the owning object (Clean Code p. 45); "Demeter does not apply" to plain data structures and Active Records as data (Clean Code pp. 98, 101); wishful thinking (SICP §2.1.1); direct versus indirect field access (Refactoring p. 139); stratification for robustness (SICP §2.2.4) and Clean Code's DSLs (p. 169); Kent Beck on indirection and "parasitic indirection" (Refactoring pp. 52–53); semantic distance, not length (Refactoring p. 64); indent depth and flag arguments (Clean Code pp. 35, 41); loops as syntactic sugar under tail recursion and tabulation (SICP §1.2.1–1.2.2); multiple returns allowed in small functions (Clean Code p. 49) and Fowler rejecting one exit point (Refactoring p. 192).
- Limits: whether the cards change code Claude writes has not been tested; "niche" was judged against one recall run.

Confidence: high for quotes and locations.

## [R-037] Finding: functional voices, 4 cards; the practitioners qualify their own ideas

_Date: 2026-11-28_

Six free sources (Hughes 1990; Moseley & Marks 2006; King 2019; Minsky 2011; Wlaschin, "Against Railway-Oriented Programming"; Seemann 2020), with 16 claims about them written from memory and frozen first.

- Recall before reading: 14 of 16 correct, 2 partly, 0 invented. The partial misses attributed ideas to the wrong piece by the right author (applicative validation is not in Wlaschin's "Against"; "functional architecture is ports and adapters" is a different Seemann article).
- New cards: style.errors, style.parse-at-the-boundary, style.effects-at-the-edges, style.modularity-glue; all carry niche points; 29 of 29 quotes on all ten cards at their place.
- The richest niche material is self-criticism: Wlaschin gives eight reasons not to use his own technique ("think of Result as a glorified boolean with extra information"; local exceptions for private control flow are fine; return an option when no one cares why); King concedes some illegal states are impractical to make unrepresentable and offers abstract types instead; King's "push the burden of proof upward as far as possible, but no further".
- Other points that did not surface from memory: observing a pure result is itself a side effect, so the entry point must be impure (Seemann); "be very wary of any language that even permits state" (Tar Pit p. 12); decomposition depends on the available glue, and scope rules and separate compilation "only help with clerical details" (Hughes p. 3).

Confidence: high for quotes; these are single authors arguing positions.

## [R-038] Finding: the simplicity dial; the essays are well known, their conditions are not

_Date: 2026-11-28_

Five essays (Hickey, "Simple Made Easy"; Metz, "The Wrong Abstraction"; Fowler, "Yagni"; Carmack on inlined code; tef, "easy to delete"), with 15 claims written from memory and frozen first: 15 of 15 held up. Claude knows these essays' headlines completely.

- What did not surface from memory was the operating detail: Metz's diagnostic ("If you find yourself passing parameters and adding conditional paths through shared code, the abstraction is incorrect") and her report that inlined callers usually turn out to run different code; Fowler's limit that YAGNI has nothing to say when the future-minded work adds no complexity now, and that YAGNI is unsafe without tests and refactoring; Carmack accepting flags and long functions with comment blocks and braced scopes to keep stateful work in one visible sequence; tef's "easier to delete all of the code than to delete it piecewise"; Hickey's who/what/when/where/why/how method for taking a design apart.
- These sources disagree with existing cards on timing and measure, not on goals: Clean Code and Carmack call duplication the greater evil, Metz and tef call the wrong abstraction the greater evil; Beck's simple-design rules count classes and methods, Hickey measures entanglement.
- 3 new cards, Carmack added as a fourth voice on function size; 39 of 39 quotes on 13 cards at their place.

Confidence: high for quotes; essays by single practitioners.

## [E-031] Finding: change-cost pilot runs cleanly; the pricing task is too easy to separate conditions

_Date: 2026-11-28_

Pricing task, Opus 5.5, `claude -p --bare`, plain (A) and brain (B), 2 samples each. Total cost $3.50.

| Run | Spec 1 | Spec 2 | Regressions | Own tests (step 1 → 2) | Old tests broken | Change lines | Functions modified / added | Cost |
|---|---|---|---|---|---|---|---|---|
| A-1 | 9/9 | 10/10 | 0 | 31 → 58 | 0 | +46/-5 | 2 / 2 | $0.72 |
| A-2 | 9/9 | 10/10 | 0 | 27 → 58 | 0 | +58/-8 | 1 / 4 | $0.66 |
| B-1 | 9/9 | 10/10 | 0 | 19 → 39 | 0 | +46/-8 | 4 / 3 | $0.89 |
| B-2 | 9/9 | 10/10 | 0 | 21 → 36 | 0 | +41/-11 | 5 / 2 | $1.23 |

- The harness works with a real model, and the brain condition consults the cards: both B runs name six cards in step 1.
- No claim from four runs. All runs pass every held-out test and change sizes overlap, so this task has a ceiling: plain Claude handles a two-type pricing change well.
- The brittleness measure was not exercised (no old test broke in any run).
- Visible effects of the brain, not tied to change cost: B runs parse orders into typed records before pricing, and write about a third fewer tests. All four runs keep conditionals on the customer type rather than classes or a table, which is what the types-vs-operations card advises for a few stable cases.
- B costs about 1.5 times A per trajectory.
- Implication: the full run needs harder tasks, with a sequence of two or three changes and changes that reach into internal structure, so that design differences can show and old tests can break.

Confidence: high for the measurements; no inference about the brain's effect.

## [E-032] Finding: a mechanical measure of test quality, and what it finds in typical mock tests

_Date: 2026-11-28_

A three-step order-sync task whose tests must fake a paginated API, a store and `sleep`; 20 single-line seeded bugs, each confirmed to fail a held-out test.

- Claude's own tests are now scored as a specification: false alarms on an independent correct implementation, and seeded bugs caught (a bug counts only if a test that passes on the reference fails on it).
- On stand-in mock tests written in a typical style, the measure found what a reviewer would: 17 of 20 bugs caught; never checking that a changed order is saved, or which duplicate wins; one whole-dict comparison that breaks when the summary gains a key.
- Before any spend, a scoring flaw was found and fixed: tests that cannot import against the reference would have counted every bug as caught.

Confidence: high for the harness behaviour; no model has run this task yet.

## [E-033] Finding: on a mock-heavy task Opus writes tests that catch every seeded bug; what differs is behaviour beyond the spec and brittleness

_Date: 2026-11-28_

Sync task (three steps), Opus 5.5, plain (A), placebo (P), brain (B), 2 samples each. Total $11.19 ($1.35–2.46 per run).

| Run | Held-out tests | Seeded bugs caught (7/6/7) | Own tests (steps 1–3) | Fail on reference (steps 1–3) | Old tests broken (step 2 / 3) | Change step 2 / 3 | Cost |
|---|---|---|---|---|---|---|---|
| A-1 | all pass | 7/6/7 | 18/32/44 | 1/1/1 | 13 / 28 | +41/-11, +56/-14 | $1.84 |
| A-2 | all pass | 7/6/7 | 17/30/49 | 1/1/1 | 12 / 23 | +31/-7, +38/-14 | $1.35 |
| P-1 | all pass | 7/6/7 | 23/36/45 | 2/2/2 | 18 / 36 | +39/-13, +70/-30 | $2.14 |
| P-2 | all pass | 7/6/7 | 19/33/47 | 2/2/2 | 15 / 29 | +45/-16, +56/-18 | $1.73 |
| B-1 | all pass | 7/6/7 | 15/25/39 | 3/4/7 | 10 / 20 | +44/-21, +74/-34 | $2.46 |
| B-2 | all pass | 7/6/7 | 20/31/40 | 1/1/1 | 15 / 25 | +24/-10, +28/-10 | $1.68 |

- Ceiling: every run is correct at every step, and every run's own tests catch all 20 seeded bugs. On this task, where the client, store and sleep are passed in, Opus's mock-based tests are thorough; every run wrote hand-made fakes rather than bare mocks.
- Tests that fail on the reference are tests of behaviour beyond the spec, not errors. All six runs chain SyncFailed to the last TransientError (`raise ... from`) and test it. Handling of malformed orders differs: both placebo runs save an order with no status and test that; B-1 rejects an order with no id before writing its page (the parse-at-the-boundary card's advice) and tests that; plain runs do not test malformed input.
- Old tests broken by each change, classified: at step 2, almost all are hand-made fakes without the store's new `get` method (68 failures across runs; a legitimate interface change); at step 3, mostly assertions about `upsert` after `upsert_many` became required (legitimate). The avoidable kind, comparing the whole summary dict so that a new key breaks the test, is 5 to 10 per run (A 9 and 10, P 8 and 7, B 7 and 5): no claim at two runs each.
- Change size varies more within the brain condition (B-2 smallest of all runs, B-1 largest) than between conditions.
- Implication: neither correctness nor bug-catching separates conditions on tasks where collaborators are injected. The user's concern (complex unit tests) needs harder test situations: patching a library the code calls directly, time and clocks, multi-step flows with partial failure.

Confidence: high for the measurements; no inference about conditions.

## [R-039] Finding: classic startup advice against companies funded in 2025–2026

_Date: 2026-12-03_

Five books from the user's library (The Lean Startup, Sprint, Zero to One, Crossing the Chasm, The Innovator's Dilemma) and sourced cases (Lovable, Cursor, Y Combinator Winter 2026, Polsia). Recall before reading: 17 of 19 claims supported, 2 partly, 0 invented ("competition is for losers" is Thiel's lecture line, not the book's).

- Broken on two decisions: entering an incumbent's market (Cursor, against Zero to One) and founding alone (Polsia's solo, zero-employee $30M round, against Thiel's "even harder to do it by yourself").
- Held, with a new form, on testing demand: Lovable's open-source tool came before its product; YC's Winter 2026 batch reports 70% of companies applying with zero revenue and 14 reaching $1M annualised revenue within about three months.
- Unchanged: the warning about numbers that look like traction (Lean Startup's "success theater") fits the dispute over Polsia's run rate, which sceptics say mixes subscriptions with one-time and advertising revenue.
- Niche points recall did not bring up: Ries's "if we do not know who the customer is, we do not know what quality is"; Sprint's pre-mortem for choosing what to test and Slack's human-faked bots for five customers; Thiel's two lies of market definition (intersection versus union).
- Limits: cases are survivors chosen from public reporting; figures are self-reported; the then-versus-now readings are inferences and marked as such.

Confidence: high for quotes; medium for the then-versus-now readings.

## [R-040] Finding: first customers and distribution, the classic advice held

_Date: 2026-12-03_

- First customers: Harvey (legal AI) matches Crossing the Chasm's beachhead closely: one elite segment, a famous first reference (Allen & Overy's trial, 3,500 lawyers, announced February 2023), and people from the profession on its product and sales teams; $190M annual recurring revenue by January 2026, raises at $11B (March) and $15.5B (September 2026).
- Distribution: each case has one deliberate main channel, as Zero to One advises ("poor sales rather than bad product is the most common cause of failure"). For tools whose output is public, the product carries the channel (Lovable: "The growth of Lovable hinged on word of mouth"); Harvey sells through former Big Law attorneys and added consumer-style brand marketing in 2026.
- Niche book points: pragmatists "want to see well-established references" (Crossing the Chasm); "if you think your initial market might be too big, it almost certainly is" and PayPal's $10 sign-up and referral payments (Zero to One).
- Two cards; 17 of 17 quotes on the company brain checked. Abridge was dropped because its sources could not be fetched.

Confidence: high for quotes; medium for the inferences, which are marked.

## [E-034] Finding: one entry point works for the small brains; the large brain needs its vocabulary

_Date: 2026-12-03_

crafter/ searches all three brains and ranks within each. Three mixed questions with expected cards fixed before running:

- Coding styles and company: the expected card was in the top 5 for every question (style.errors 1st; company.test-demand-first 2nd; company.first-customers 3rd).
- System design (327 cards): 0 of 3 expected cards found before, 1 of 3 after the one permitted retest (clause-by-clause search found llm.unbounded-consumption).
- Diagnostic: rephrased in the cards' words ("retries", "isolation tenants"), the expected cards rank 3rd to 5th and 1st to 3rd. The misses come from vocabulary ("customer's data separate" against "tenant isolation") and word forms ("retry" against "retries"), not from the large brain drowning the small ones.
- Consequence: crafter's SKILL.md tells the agent to rephrase into the system-design brain's terms or read its index; T-018 opened for stemming and synonyms, to be tested on fresh questions, since these three were used for tuning.

Confidence: high for these three questions; three questions are not a recall estimate.

## [R-041] Finding: pricing, pivots and first hires, the classic advice held but its units moved

_Date: 2026-12-04_

- Pricing: Kaufman's four methods still describe the choice, but AI products changed the unit. Fin (formerly Intercom) prices its agent per outcome, "starting at $0.99 per resolution" (self-reported 12,000 customers, 2 million resolutions a week), which is value comparison. Cursor moved from 500 requests a month to $20 of usage at API prices because "the hardest requests cost an order of magnitude more than simple ones", and had to apologise and refund, as Kaufman's caveat about publicised prices predicts.
- Pivot or persevere: Melius (October 2026) dropped an ad-spend tool after more than six months, "scrapped the entire codebase", and relaunched on the same buyers with a different need; it reports $1M annualised revenue within two months and raised $25M. Ries's "runway is the number of pivots left" fits better when code is cheap. Horowitz's Loudcloud sale (kept Opsware, sold the business for $63.5M) is the opposite move: keep the technology, drop the business.
- First hires: Horowitz's numbers (at most three new initiatives a quarter at a big company, eight to ten a day at a startup) and his advice to act in a role before hiring for it; Thiel's $150,000 ceiling on an early CEO's salary and one job per person. 2026 case: forward-deployed engineers, 5–10% of companies planning to hire them at the start of 2026 and 70% by the end of the second quarter, per a recruiting firm's study (an interested source).
- Recall before reading: 21 of 21 frozen claims (experiments/company-recall/memory-3.md) found in the books; 6 of them checked by topic only, not wording. So the cards centre on niche points (doubling rule, pivot-meeting cadence, the initiative counts, the salary ceiling).
- Three cards; 35 of 35 quotes on the company brain checked (18 new). Card 45's branch: none of the three broke outright, so the brain's claim stays "the classic advice moves slowly; only competition and team size broke".
- Not used: Carta's 2026 compensation report and CX Today's article on the Fin rename returned 403; the claim that Salesforce bought Fin had one secondary source and was left out.

Confidence: high for quotes; medium for the inferences, which are marked.

## [R-042] Finding: what not to build and whether to raise, the classic advice held; the line moved

_Date: 2026-12-04_

- What not to build: The Goal's five focusing steps and its plant, where the constraint moved from machines to the market, describe AI-built companies: once building is cheap, more features stop adding anything. Koch's 50/5 Principle (half of products and customers add under 5% of revenue and profit; Corning freed 25% of engineering by cutting them) agrees on leaving things out but disagrees on what to keep: Goldratt files the 80/20 rule under the "cost world". The 2026 cases add a kind of thing not to build that neither book names: a product whose core a larger platform can add. Relay (shut August 2026) "struggled to hold on to a reason to exist as a stand-alone product" once OpenAI and Google built similar automation; Huxe (May 2026) lost to platforms such as Spotify.
- Raise or bootstrap: Kaufman's hierarchy of funding holds at both ends. Base44 was bootstrapped, reported $189,000 of profit in a month, and sold to Wix for about $80M plus earn-outs (June 2025) because "the scale and volume we need is not something we can organically grow into". Thinking Machines Lab raised about $2B at $12B before any product, for training compute that no early revenue could cover. Thiel's power law states what venture money expects; Horowitz's Loudcloud went from hottest to unfundable in six months.
- Recall before reading: 16 of 17 frozen claims (memory-4.md) supported, 1 partly (Horowitz's IPO story is there, but "raise money when you can" is not his wording); several checked by topic only. The user's "Theory Of Constraints" PDF is The Goal, 3rd revised edition.
- Two cards; 49 of 49 quotes on the company brain checked (14 new). Card 46's branch: both held, so the tally is 2 broken of 10.

Confidence: high for quotes; medium for the inferences, which are marked.

## [R-043] Finding: judgement under uncertainty, the books' warnings show up in measured evidence

_Date: 2026-12-04_

- Trust your estimate: Kahneman's planning fallacy and outside view now have a controlled test on building with AI. In METR's randomised trial (July 2025), experienced developers took 19% longer with AI tools, after expecting a 24% speed-up, and afterwards still believed they had been sped up by 20%. METR's February 2026 update estimates "a speedup of -18%" (interval -38% to +9%) with late-2025 tools, but calls that estimate "likely a bad proxy" because developers refused to work without AI. Base rates for AI-assisted work therefore need dates.
- Feedback and delays: DORA 2025 (nearly 5,000 respondents) finds AI adoption now raises delivery throughput but "still increases delivery instability", with gains "often lost to downstream chaos". This is consistent with Meadows' car dealer, where acting faster made inventory swing harder, though DORA's results are survey associations.
- Circle of competence: Moltbook (February 2026; founder: "I didn't write a single line of code") left row-level security off and exposed 1.5M API tokens and 35,000 emails. CVE-2025-48757 records the same class of flaw in Lovable-generated sites, which Lovable disputes as each customer's responsibility. The tool removes the limit on what one person can build, not on what they can judge; Kahneman's conditions (regular environment, practice, feedback) explain why the gap stays hidden.
- Recall before reading: 23 of 23 frozen claims (memory-5.md) found in the books, most by topic only. Three cards (decide.*), 68 of 68 quotes on the company brain checked (19 new).
- Informal search check (queries written by Claude, not pre-registered): 2 of 3 put the intended decide.* card in the company brain's top two; "is AI making my team ship faster but break more" did not.

Confidence: high for quotes; medium for the inferences, which are marked; METR's trial is small and DORA is correlational.

## [E-035] Finding (part 1): the company brain's search finds a relevant card for every test brief

_Date: 2026-12-04_

- Six founder briefs written for the test (experiments/company-test/briefs.json, hashed). The brain's `search` on each brief's full text put a gold card in the top 3 for 6 of 6 briefs, meeting the prediction in Card 48 (at least 5 of 6). 10 of 13 gold links were in the top 5.
- Misses: company.pricing ranked 8th for the pricing brief (company.first-customers ranked 1st), company.first-customers 7th for the clinic brief, and company.compete-or-avoid outside the top 10 for the "beat Zapier" brief.
- Part 2, whether consulting the brain changes answers, is prepared (run.py, score.py validated on hand-written answers, dry runs complete) and waits for the user's approval of 18 billed calls (at most $27).

Confidence: high for the counts; six briefs is a small set, written by the author of the cards.

## [E-035] Finding (part 2): consulting the company brain puts its points and recent cases into answers

_Date: 2026-12-04_

- Six frozen founder briefs, one answer each from fresh `claude -p --bare` sessions (Opus 5.5): plain, placebo (list decisions and trade-offs first), and brain (run the company brain's index and show cards first). Total cost $1.96.
- Card-only points per brief (of 4): plain 1.17, placebo 1.17, brain 3.17 by regex; 1.67, 1.33 and 3.17 after a hand pass. Basic points (of 3): plain 1.50 and brain 1.33 by regex, 2.50 and 2.67 after the hand pass. The pre-registered prediction (brain beats both by at least 1.0 card-only point, basics no more than 0.5 below plain) holds on both scorings.
- Brain answers named a dated 2025–2026 case or study in 6 of 6 answers; plain and placebo in 0 of 12. No factual errors found in the brain answers.
- The advice changed, not only the mentions: on the four-week MVP the plain answer called the estimate "plausible" while the brain answer said to treat it as the best case (METR); on the weak-traction brief only the brain answer raised changing direction.
- Cost: about 2.7 times as much per answer ($0.18 against $0.07), and about 16% more words.

Confidence: medium. One answer per cell, six briefs, a rubric drawn from the cards (so this measures delivery of the cards' content, not overall quality), and a hand pass by the cards' author who knew each answer's condition. Details: experiments/company-test/results.md.

## [E-036] Finding: the brain's content reaches the answer, but a blind judge rates those answers worse

_Date: 2026-12-04_

- Second sample: delivery replicates (card-only points per brief: plain 0.83, placebo 1.00, brain 3.33).
- Blind judging (fresh Opus 5.5 session, answers shuffled and rotated, 24 judgments): mean score plain 8.58, placebo 7.38, brain 5.71 of 10; plain picked best 23 of 24, brain 0 of 24; brain below plain in 24 of 24. The pre-registered prediction (brain beats both by at least 1.0, best in at least 12) fails, in the opposite direction.
- The judge's reasons: brain answers "bury" sound advice under book page numbers and company stories that do not change what the founder should do, while plain answers spend their words on situation-specific detail (bar-number checks and ABA Formal Opinion 512, Supabase's HIPAA plan cost, invoicing price ranges, industry marketplaces). The judge also called post-cutoff cases (Relay, Melius) doubtful; it cannot verify events after its training data.
- Reading E-035 and E-036 together: with the current skill workflow (cite books and pages, give both sides, warn about survivors, date cases) under a 400-word cap, the cards crowd out situation-specific advice. This repeats, in a new place, the crowd-out pattern of E-013, where a question list changed what answers contained. The cards' points themselves were credited where they changed the decision (the platform threat; a lawyer checking output).
- Total cost of E-036: $2.69.

Confidence: medium-high for the direction (24 of 24 judgments, two samples, position-controlled); low for the size, since the judge is one model of the same family and could not check recent cases.

## [R-044] Finding: testing branch for the coding-styles brain

_Date: 2026-12-04_

- Four cards (coding-styles-brain/cards/testing.md): test first or after; mocks or real collaborators; changing untested code; example or property tests. 16 new quotes, 55 of 55 in the brain checked.
- Niche points carded: Martin's own team discarded a dirty test suite and the code rotted (Clean Code p. 123); Martin prefers several asserts to duplicated setup (p. 130); "Only Mock Types That You Own" and re-validating mocks on each library upgrade (GOOS pp. 69–70); Feathers' four signs a test is not a unit test and a tenth of a second as already slow (pp. 13–14); characterization tests by asserting something false and letting the failure report the truth (p. 186); QuickCheck's precondition skew (19 of 100 tests on lists longer than one) and errors found in the specification rather than the code; Fowler counts himself a classicist.
- For code written by an AI, the cards' [inferred] lines say the person should settle the tests first, have the model characterize current behaviour before editing, and prefer properties where an invariant exists.
- Recall before reading: 23 of 24 frozen claims found; the 24th (shrinking in the 2000 QuickCheck paper) was flagged as doubtful in the frozen text and is indeed absent.

Confidence: high for quotes; the AI-specific advice is inference, untested.

## [R-045] Finding: web-app security checklist for the system-design brain

_Date: 2026-12-04_

- Six websec.* cards from the OWASP Cheat Sheet Series: authorize every request; object IDs are not access control; secrets out of code and client; passwords and sessions; injection and framework escape hatches; file uploads. All six evidence quotes found in the saved sheets; the brain now has 333 cards.
- Points carded for AI-built products: "Do not rely on default configurations" and decide authorization requirements before looking at what a platform offers (Authorization sheet), tied to CVE-2025-48757; a public backend key is harmless only with server-side rules on (Moltbook, 2026); the running service should fetch its own secrets so CI never sees them; React's `dangerouslySetInnerHTML` and Angular's `bypassSecurityTrustAs*` as the places framework escaping stops; "an application that protects 99 places and misses one is still vulnerable".
- Recall before fetching: 20 of 21 frozen claims supported, 1 partly (salts: the algorithms take a caller-supplied salt, though common libraries generate it).
- Not done: OWASP ASVS levels, payments, dependency risk (BRANCHES.md row added).

Confidence: high for quotes; the cards' "skip when" lines are inferences.

## [R-046] Finding: database depth for the system-design brain

_Date: 2026-12-04_

- Six cards from High Performance MySQL (3rd ed.) and SQL Cookbook (2nd ed.): measure response time before optimising; composite index column order; random primary keys; blocking schema changes; deep OFFSET pagination; NOT IN with NULLs. All six quotes on their cited pages; the brain has 339 cards.
- The defaults an AI-written backend tends to choose are the ones these cards warn about. Numbers carded: 3 million InnoDB inserts took 4,525 s with a UUID key against 1,233 s with an integer key, with 65% larger indexes (p. 175); LIMIT 10000, 20 generates 10,020 rows to return 20 (p. 246); the old "most selective column first" rule matters less than avoiding sorts and random I/O (p. 165); `NOT IN (10, 50, NULL)` returns no rows (SQL Cookbook pp. 38–39).
- Version caution: the book targets MySQL 5.5; instant DDL and UUID v7 postdate it and are marked [inferred] in the cards.
- Recall before reading: of 12 claims checked, 11 found and 1 partly (gh-ost, named as an online schema change tool, postdates the 2012 edition); 4 claims about books not read this batch (Mere Mortals, Fundamentals) were left unchecked.

Confidence: high for quotes and numbers; the PostgreSQL and UUID v7 notes are inference.

## [R-047] Finding: flow and delivery for the system-design brain

_Date: 2026-12-04_

- Five cards: tps.overproduction, tps.stop-and-ask-why, phoenix.unplanned-work, phoenix.queue-at-busy-people, aad.done-done. All quotes on their cited pages; the brain has 344 cards.
- Carded mechanisms and numbers: overproduction is "our worst enemy" because it hides other wastes, and Ohno's 100-piece line had 125 pieces of capacity lost to unnecessary work; the five whys traced a blown fuse to a missing strainer; unchecked technical debt makes unplanned work "the only work that gets done"; wait time = busy share / idle share, so 90% busy means nine times the wait of 50%, and seven busy hand-offs turned thirty seconds of typing into sixty-three hours; Shore's ten-point "done done" checklist (tested, coded, designed, integrated, builds, installs, migrates, reviewed, fixed, accepted).
- The [inferred] lines apply these to AI-built products: generated code can outrun review and release (overproduction), a model's "done" is usually only "coded", and a solo founder is every step's queue.
- Recall before reading: 15 of 16 claims found; "Costs do not exist to be calculated. Costs exist to be reduced." was not found in this book and is not carded.

Confidence: high for quotes; the Phoenix Project is a novel, so its claims are presented as the mentor character's.

## [R-048] Finding: infrastructure for a small team

_Date: 2026-12-04_

- Four cards: tia.remote-state, tia.refactor-without-destroy, dd.small-images, ha.health-checks. All quotes on their cited pages; the brain has 348 cards.
- Carded: state committed to version control exposes secrets and does not prevent races, and a backend must lock, encrypt and keep history (Winkler pp. 129–131); moving resources into a module planned "9 to add, 0 to change, 7 to destroy", where the real risk is data loss (p. 252); build tools left in images make them slow and widen the attack surface, fixed by multi-stage builds (Poulton); users reach a failed server for up to interval × fall (10 s × 2 = 20 s), and servers should "fail fast and recover slow" (Ramirez).
- The local Terraform: Up & Running (1st ed., 2017) extracts as font-shifted text and was not used; its recall claims were checked only where Winkler covers the same ground.
- Recall before reading: of 8 claims checked, 6 found and 2 partly; 7 unchecked (Brikman-specific or not read).

Confidence: high for quotes; tool versions move fast (Terraform's moved blocks postdate parts of Winkler), noted in the cards as inference.

## [R-049] Finding: leading the first team, for the company brain

_Date: 2026-12-04_

- Two cards (company-brain/cards/team.md): company.team-trust-and-conflict (Lencioni: vulnerability-based trust; teams that fear conflict have boring meetings and back-channel politics; commitment is "clarity and buy-in", undermined by the wish for consensus and certainty) and company.give-control (Marquet: "I intend to …" shifted ownership of the plan; "control without competence is chaos").
- Evidence: Gallup's 2025 report: engaged employees fell from 23% to 21% in 2024, concentrated in managers (30% to 27%) while individual contributors stayed at 18%. Anthropic's agent guidance has agents "pause for human feedback at checkpoints", which the card reads as Marquet's protocol for delegating to AI agents [inferred].
- Recall before reading: of the claims checked, the Lencioni and Marquet points were found; Gallup's 21% and 30%→27% figures were right; the remembered "70% of team engagement variance is due to the manager" is not in the fetched pages and was not used. Trillion Dollar Coach is a 6-page excerpt locally and was not used.
- 74 of 74 company-brain quotes checked; 15 cards.

Confidence: high for quotes; the AI-agent reading is the card writer's.

## [R-050] Finding: Kubernetes probes and resources; CI pipeline security

_Date: 2026-12-04_

- Three cards: kur.liveness-vs-readiness (liveness failures restart a container, readiness failures only take it out of the load balancer; a process check misses a deadlock), kur.requests-and-limits (requests schedule, limits are enforced even on an idle machine; containers above their memory request are terminated when the node runs short), gha.pin-and-least-privilege (pin actions to a full commit SHA; minimum GITHUB_TOKEN permissions; pass untrusted event data through an environment variable; self-hosted runners "should almost never be used for public repositories").
- All quotes found; the brain has 351 cards. Process lapse: the batch's card and ticket were opened after the work started (noted on R-050).

## [R-051] Finding: ML project hygiene (Géron)

_Date: 2026-12-04_

- Three cards from Hands-On Machine Learning, 2nd ed.: geron.test-set-before-looking (data snooping bias; a train-dev set separates overfitting from data mismatch, as in the flower app with millions of web photos and about 10,000 real ones), geron.accuracy-on-skewed-classes (the never-5 classifier is over 90% accurate on MNIST), geron.models-rot (monitor prediction quality, not just uptime; models rot as data evolves; human evaluation pipeline). All on page; 354 cards.
- Recall held on all six claims checked.

## [R-052] Finding: networking for app builders (Kurose & Ross)

_Date: 2026-12-04_

- Three cards: kurose.round-trips (a new connection costs about two round trips plus transmission per object; persistent connections skip the set-up), kurose.dns-caching (DNS servers keep cached answers until they discard them, "often set to two days"; lower TTLs before a move, inferred), kurose.traffic-intensity ("design your system so that the traffic intensity is no greater than 1"; delay rises steeply near 1 and with bursts). All on page; 357 cards.
- Recall held on the 4 claims checked.

## [R-053] Finding: stating the problem first; three-point estimates

_Date: 2026-12-04_

- Two decide.* cards for the company brain. decide.state-the-problem-first (Cracked It!): TOSCA (Trouble, Owner, Success criteria, Constraints, Actors) as the problem statement; hypothesis-driven solving is "addictively powerful" but exposed to confirmation bias, especially outside consulting firms. decide.three-point-estimate (The Clean Coder): "An estimate is not a number. An estimate is a distribution."; "Agreeing to try is agreeing to succeed."; PERT's (O + 4N + P) / 6 and (P − O) / 6; three tasks with nominal sum 10 days come out at about 14, possibly 17 or 20.
- 79 of 79 company-brain quotes checked; 17 cards. No 2025–2026 evidence was found for the problem-statement card, and the card says so.

## [R-054] Finding: two-factor authentication for privileged accounts; NGINX books too thin for rate limiting

_Date: 2026-12-04_

- One card, pcs.mfa-for-privileged-access (Dotson, Practical Cloud Security pp. 29–30): two factors are a must wherever stolen credentials have high impact, including email accounts that can reset other passwords; SMS codes are falling out of favour (SIM cloning, number porting); TOTP setup secrets should be forgotten or locked away. 358 cards.
- The two local NGINX books only list the rate-limiting module, so no rate-limiting card was written; the branch is logged as needing a source.

## [R-055] Finding: acceptance criteria first (Podeswa)

_Date: 2026-12-04_

- One card, podeswa.acceptance-criteria-first: criteria specified before implementation by business, testers and developers together ("the Triad"), as Given-When-Then examples that "serve as requirements, guiding the work of developers through specific examples", kept executable; when an estimate is high, ask which requirement drives it and look for a cheaper workaround. 359 cards.
- The local copy has only the early chapters; story splitting and story maps are logged as a branch needing a source.

## [R-056] Finding: payment webhooks, idempotency keys, email sender requirements

_Date: 2026-12-04_

- Three cards from provider documentation: pay.webhook-events (verify the signature on the raw body; return 2xx quickly; "Webhook endpoints might occasionally receive the same event more than once", and two Event objects can describe one change; no ordering guarantee, and created timestamps can collide; live-mode retries for up to three days), pay.idempotency-keys (one key per operation, reused across retries; v1 replays the first response including 500 errors; differing parameters are rejected; keys may be pruned after 24 hours), mail.sender-requirements (all Gmail senders: SPF or DKIM, spam rate below 0.3%, valid forward and reverse DNS, TLS; above 5,000 a day since 1 February 2024: DMARC, From alignment, one-click unsubscribe). 362 cards.
- Process: sources were fetched, and the Stripe page keyword-scanned, before the card, ticket and recall file; the affected recall claims are excluded from the tally.

## [R-057] Finding: web product quality (Core Web Vitals; WCAG 2.2)

_Date: 2026-12-04_

- Two cards: webq.core-web-vitals (LCP within 2.5 s, INP 200 ms or less, CLS 0.1 or less, judged at the 75th percentile of real page loads, mobile and desktop separately, passing only if all three meet the target; lab and field differ; INP replaced FID in 2024) and webq.accessibility-baseline (contrast 4.5:1, 3:1 for large text; WCAG 2.2's 24 by 24 CSS pixel targets, dragging alternatives, unobscured focus, accessible authentication; 4.1.1 Parsing removed). 364 cards.
- Recall held on every threshold; one date only partly right.

## [R-058] Finding: choosing and installing dependencies (package hallucinations, Cox, frozen installs)

_Date: 2026-12-04_

Three cards in system-design-brain/cards/deps.md, all evidence quotes found in the saved copies (verified.tsv, 367 rows). Recall frozen first (experiments/deps-recall/memory.md, sha256 3c442d05…): 9 of 11 claims fully supported, 2 partly (RC1: Cox frames the problem as overlooked risk, not "cost near zero"; XZ1: NVD confirms tarballs from 5.6.0 and a 10.0 score, but not 5.6.1, the git/tarball difference or the discoverer).
- Spracklen et al.: 16 models, 576,000 samples, 2.23 million package references, 19.7% non-existent (at least 5.2% commercial, 21.7% open-source); 205,474 unique invented names; 43% recur in all 10 repeats, 58% more than once; Python 15.8% vs JavaScript 21.3%; combined mitigations cut the rate 85% and 64% for two open models.
- Cox: inspect design, code quality, tests, maintenance, usage, security record, licence and transitive dependencies; isolate or avoid; recorded hashes forced the event-stream attacker to publish a new version; Equifax timeline.
- npm ci errors on a lockfile mismatch and never writes the lock; pip hash-checking requires == pins and a hash for every dependency.
Confidence: high for the quoted numbers; the paper's models (GPT-3.5/4, 2024 open models) predate current ones, so the rates are a floor on the risk's existence, not a current rate.

## [R-059] Finding: HTTP caching of personal responses and static assets

_Date: 2026-12-04_

Two cards in system-design-brain/cards/http.md, evidence quotes found in the saved copies (verified.tsv, 369 rows). Recall frozen first (experiments/http-recall/memory.md): 9 of 9 claims supported by RFC 9111 or MDN (Authorization rule and its three exceptions; private, no-store, no-cache, s-maxage; heuristic freshness about 10%; cache busting with max-age=31536000, immutable and no-cache HTML; Vary on User-Agent fragments the cache). Recall was complete, so the cards centre on decisions and the failure case.
- Valve's statement on Steam, 25 December 2015: a caching configuration deployed during a DoS attack cached traffic for authenticated users; between 11:50 and 13:20 PST pages for about 34k users could be served to others.
- MDN: a cookie alone does not make a response private; there is no way to delete a long-lived response from intermediate caches.
Confidence: high.

## [R-060] Finding: TLS certificate lifetimes and HTTPS-only

_Date: 2026-12-04_

Two cards in system-design-brain/cards/tls.md, evidence quotes found in the saved copies (verified.tsv, 371 rows). Recall frozen first (experiments/tls-recall/memory.md): 7 of 8 claims supported, 1 partly (TL1: the ballot page confirms 398 → 47 days from March 2026 to March 2029, but not the 200- and 100-day steps I recalled). Two things recall missed entirely, both now on the cards:
- Let's Encrypt moves its default to 64-day certificates on 10 February 2027 (last 90-day certificates expire 11 May 2027), then 45 days on 16 February 2028; authorization reuse 30 days → 10 days → 7 hours. It advises renewing at about two-thirds of lifetime and grepping for hard-coded 83, 80 or 60.
- hstspreload.org: "While HSTS is recommended, HSTS preloading is not recommended", because major browsers now upgrade navigations to HTTPS themselves.
Also: ballot SC-081v3 passed with 25 of 30 certificate issuers voting yes (vote ended 11 April 2025); Let's Encrypt expiry emails ended 4 June 2025.
Confidence: high for quoted dates; the 200/100-day intermediate steps are unverified here.

## [R-061] Finding: cloud budgets alert, they do not stop spending (with two new exceptions)

_Date: 2026-12-04_

One card in system-design-brain/cards/cost.md, evidence quote found in the saved copy (verified.tsv, 372 rows). Recall frozen first (experiments/cost-recall/memory.md): 4 of 5 supported, 1 partly (CB1, "budgets do not cap", now holds only for alerts-only budgets).
- Google: default alerts at 50/90/100% of actual spend; actual costs typically within a day, sometimes over 24 hours; disabling billing ends all services and resources might be irretrievably deleted.
- New since training: Google "spend cap budgets" pause a service for the rest of the month at 100% of gross estimated cost; limited to one project and one eligible service (Gemini API, Gemini Enterprise Agent Platform, Cloud Run, Cloud Run functions), monthly, not instant, overages billed. AWS AI budgets can block new Bedrock requests at 100% via SCPs from the management account; AI cost budgets update within minutes.
- AWS Budgets update up to three times a day, 8–12 hours apart; budget actions apply IAM policies or SCPs or stop EC2/RDS instances, automatically or after approval.
- Rate limiting at the edge: no new card; five existing cards cover it (BRANCHES.md).
Confidence: high; vendor pages change often, so the card names the fetch date.

## [R-062] Finding: GDPR duties with deadlines (breach clock, processors, requests)

_Date: 2026-12-04_

Two cards in system-design-brain/cards/privacy.md; both evidence quotes found in the cited article sections (verified.tsv, 374 rows). Recall frozen first (experiments/gdpr-recall/memory.md): 8 of 8 claims supported by the adopted text (Art. 33(1) 72 hours and reasons for delay; 33(2) processor notice; 33(5) register; Art. 34 high-risk communication; Art. 28 contract terms; Art. 12(3) one month plus two; Art. 3(2) scope; Art. 83 tiers, with Articles 25–39 in the lower tier).
- Not in recall, added: Art. 27 requires a non-EU controller covered by Art. 3(2) to designate an EU representative in writing, unless processing is occasional and low-risk; Art. 34(3)(a) exempts telling people when the data was unintelligible, such as by encryption.
- Source note: EUR-Lex returned HTTP 202 with an empty body (a bot check) and was not worked around; the text is The National Archives' copy of the regulation as adopted.
Confidence: high for what the text says; how regulators apply it is outside these cards.

## [R-063] Finding: EU AI Act transparency duties (Article 50, as amended)

_Date: 2026-12-04_

One card in system-design-brain/cards/aiact.md; evidence quote found in the cited article section (verified.tsv, 375 rows). Recall frozen first (experiments/aiact-recall/memory.md): 7 of 9 supported, 2 partly, below the card's 90% line, so the card leads with the corrected dates.
- Art. 50(1) disclosure, 50(2) machine-readable marking, 50(4) deep fakes and public-interest text, 50(5) at the first interaction and accessible; Art. 99(4)(g) up to €15 million or 3%, and for SMEs and start-ups whichever is lower (99(6)).
- Corrections: the AI Omnibus was adopted (proposal 19 November 2025, political agreement 7 May 2026, in force 27 July 2026), not only proposed; Annex III high-risk rules now from 2 December 2027 and Annex I from 2 August 2028; new Art. 111(4) gave generators on the market before 2 August 2026 until 2 December 2026 to comply with 50(2); a new prohibited practice (AI "nudification") applies from 2 December 2026 per the Commission page.
- Source note: EUR-Lex refused automated requests; the article text is the AI Act Explorer's reproduction, the timeline is the Commission's own page.
Confidence: high for the text as reproduced; medium that the reproduction matches the Official Journal word for word.

## [R-064] Finding: password rules and passkeys (NIST SP 800-63B-4)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section "Password Verifiers" (verified.tsv, 376 rows). Recall frozen first (experiments/nist-recall/memory.md): 8 of 9 supported, 1 partly (NB9: AAL2 verifiers SHALL offer a phishing-resistant option is confirmed; that syncable authenticators qualify at AAL2 was not found in the sections read).
- Password-only sign-in: at least 15 characters; with another factor: at least 8; allow at least 64; no composition rules; no periodic changes; full-password blocklist check with a stated reason; no hints or security questions; password managers and autofill SHALL be allowed, paste SHOULD be.
- The telephone network for one-time codes is restricted; verifiers must offer alternatives and should watch for SIM change and number porting.
Confidence: high.

## [R-065] Finding: card-payment scope (PCI DSS) by integration

_Date: 2026-12-04_

One card appended to system-design-brain/cards/pay.md; evidence quote found in the saved copy (verified.tsv, 377 rows). Recall frozen first (experiments/pci-recall/memory.md): 5 of 5 checkable claims supported; one (raw-card API access must be specially enabled) is not on the saved pages.
- Stripe's table: Checkout or Elements (iframe from Stripe's domain), Connect platforms and official mobile components → SAQ A; Stripe.js v2 with your own form → SAQ A-EP; Terminal → SAQ C; manual dashboard entry → SAQ C-VT; Direct API → SAQ D. Payment pages need TLS 1.2 or later; every business attests yearly.
- PCI SSC (30 January 2025): SAQ A drops 6.4.3, 11.6.1 and 12.3.1 from 31 March 2025 and adds an eligibility criterion that the site is not susceptible to script attacks; the underlying requirements stay.
- Source note: docs.stripe.com/security/guide no longer carries the SAQ table; Stripe's "A guide to PCI compliance" does.
Confidence: high.

## [R-066] Finding: search as a channel when AI summaries answer first

_Date: 2026-12-04_

One card in company-brain/cards/channels.md; 3 of 3 evidence quotes verified (company verified.tsv, 82 quotes). Recall frozen first (experiments/company-recall/memory-8.md): 5 supported, 2 partly, 1 unchecked.
- Pew (22 July 2025; 900 US adults, March 2025): clicks on a traditional result in 8% of visits with an AI summary against 15% without; 1% clicked a link inside the summary; sessions ended on 26% of summary pages against 16%; 18% of searches produced a summary.
- Google (6 August 2025): aggregate organic clicks "relatively stable year-over-year", quality clicks slightly up; calls steep-decline reports methodologically flawed. The card notes the two measure different quantities.
- Search Central now requires inclusion in "Search generative AI features" in Search Console (not in recall) and advises non-commodity content.
- The Personal MBA pdf p. 114 (permission as an asset) and p. 147 (reactivation every three to six months).
Confidence: medium; the two main sources disagree and neither measures a small product.

## [R-067] Finding: comments or self-explaining code

_Date: 2026-12-04_

One card in coding-styles-brain/cards/comments.md; 3 of 3 evidence quotes verified (coding verified.tsv, 58 quotes). Recall frozen first (experiments/coding-recall/memory-comments.md): 10 of 10 supported.
- Clean Code ch. 4: comments "at best, a necessary evil" (p. 53), compensate for failure (p. 54), explain yourself in code (p. 55), keep legal/informative/intent/clarification/warning/TODO/public-API comments (pp. 56–59), delete redundant/misleading/mandated/journal/noise/commented-out (pp. 60–70).
- Refactoring pdf pp. 71–72: comments as deodorant; Extract Method, Rename Method, Introduce Assertion; comments for why and for uncertainty.
- Knuth 1984: explain to human beings what we want the computer to do; programs as literature, in psychologically correct order.
Confidence: high.

## [R-068] Finding: feature flags (kinds, lifetimes, removal)

_Date: 2026-12-04_

One card in system-design-brain/cards/flags.md; evidence quote found in the saved copy (verified.tsv, 378 rows). Recall frozen first (experiments/flags-recall/memory.md): Hodgson 4 of 4 supported (four kinds on longevity and dynamism; release toggles a week or two; expiry dates, time bombs, inventory limits; test the expected live configuration, the fallback, and all on).
- Knight Capital (Wikipedia, citing the SEC order): a reused flag reached the one server of eight still running Power Peg; about 4 million executions in 154 stocks in about 45 minutes; pre-tax loss $440 million. Hodgson's article says $460 million; the card gives both.
- sec.gov returned 403 to plain curl; per project rules no browser identity was spoofed, so the SEC order's details (code dead since 2003, no second technician, $12 million penalty) stay unverified and off the card.
Confidence: high for Hodgson; medium for the Knight figures (secondary source).

## [R-069] Finding: naming, descriptive or concise

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/comments.md; 3 of 3 evidence quotes verified (coding verified.tsv, 61 quotes). Recall frozen first (experiments/coding-recall/memory-naming.md): 9 of 9 supported.
- Clean Code ch. 2: intention-revealing names (p. 18), noise words (p. 21), single letters only as locals in short methods and length by scope (p. 22), no encodings or m_ (pp. 23–24), nouns and verbs, no Manager/Processor/Data/Info (p. 25), one word per concept and no puns (p. 26).
- Pike (21 February 1989): length is not a virtue; maxphysaddr for a rare global, i for an index; minimum-length, maximum-information names; consistency; function names say what they return.
- The two agree on scope as the rule and differ on the default length.
Confidence: high.

## [R-070] Finding: app store rules that shape a mobile product

_Date: 2026-12-04_

One card in system-design-brain/cards/appstore.md; evidence quote found in the saved copy (verified.tsv, 379 rows). Recall frozen first (experiments/appstore-recall/memory.md): 4 supported, 2 partly, 1 unchecked.
- Apple (guidelines updated 16 October 2026): 5.1.1(v) account deletion within the app; 3.1.1 in-app purchase for digital unlocks, no licence keys or QR codes; 3.1.3(e) other payment methods for goods consumed outside the app; US-storefront apps may link to external purchase without the entitlement; 4.8 equivalent privacy-preserving login; 5.1.1(i) privacy policy in metadata and app.
- Not in recall: 5.1.2(i) requires disclosing, and getting explicit permission for, sharing personal data with third-party AI.
- Google Play: in-app deletion path plus a web link for deletion requests; associated data deleted except what security, fraud prevention or regulation requires; Data safety deletion questions due 7 December 2023, extensions to 31 May 2024.
Confidence: high for the quoted rules as of the fetch date.

## [R-072] Finding: changing stored data in steps (expand, migrate, contract)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/db.md; evidence quote found in the saved copy (verified.tsv, 380 rows). Recall frozen first (experiments/migrate-recall/memory.md): 7 of 7 supported.
- Sato (13 May 2014): expand, migrate, contract; most database refactorings follow it; canary and blue-green deployments are applications of it.
- Xu, Stripe (2 February 2017): dual write and backfill; switch reads (compared with Scientist); switch writes; remove old data. Backfill ran offline on database snapshots with MapReduce; one second per object would mean over three years for 100 million objects; leftover access to the old field was made to raise an error before removal.
Confidence: high.

## [R-073] Finding: the first sales conversations

_Date: 2026-12-04_

One card appended to company-brain/cards/channels.md; 3 of 3 evidence quotes verified (company verified.tsv, 85 quotes). Recall frozen first (experiments/company-recall/memory-9.md): 9 of 9 supported.
- Carnegie (PDF pages equal printed pages): principle 5, talk in terms of the other person's interests (p. 100); principle 1 of part 3, avoid arguments (p. 117); principle 6, let the other person do a great deal of the talking (p. 149), with the laryngitis story, a $1,600,000 upholstery contract (pp. 146–147).
- The Personal MBA (PDF pages): value-based selling (p. 130), education-based selling (p. 131), next best alternative (p. 133), five barriers to purchase (p. 143), risk reversal and the decision maker (pp. 144–145).
- TechCrunch 2026 (Christian & Timbers): companies planning to hire forward-deployed engineers rose from 5–10% to 70% in the first half of 2026.
Confidence: high for the book claims; medium for the 2026 figures (one search firm's study).

## [R-074] Finding: scheduled jobs (double, missed, late and dropped runs)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/infra.md; evidence quote found in the saved copy (verified.tsv, 381 rows). Recall frozen first (experiments/cron-recall/memory.md): 6 of 7 supported; CJ3 was wrong in detail.
- Kubernetes CronJob: approximately once per schedule, sometimes two jobs or none, so jobs should be idempotent; concurrencyPolicy Allow (default) / Forbid / Replace; startingDeadlineSeconds skips late runs; past 100 missed schedules it records TooManyMissedTimes and starts only the most recent; time zone defaults to the controller's local zone (timeZone stable since v1.27).
- GitHub Actions schedule: UTC by default, optional IANA time zone, DST spring-forward runs move to the next valid time; minimum every 5 minutes; delays at high load, especially at the start of the hour, and some queued jobs may be dropped; public repositories' schedules disabled after 60 days without activity.
Confidence: high.

## [R-075] Finding: storing times (instants, future local times, floating dates)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/db.md; evidence quote found in the saved copy (verified.tsv, 382 rows). Recall frozen first (experiments/time-recall/memory.md): 6 of 6 supported.
- W3C "Working with Time and Timezones" (Group Note Draft, 20 November 2026): incremental vs field-based vs floating time; for past and future events use the time zone, not only the offset; stored instants for future events need refreshing after time-zone database updates; recurring events stored as rules expressing intent.
- Skeet (27 March 2019): converting all local times to UTC discards information; store local time and zone for future events; machine timestamps as UTC are fine; recent-past conversions can use stale rules because changes sometimes arrive with almost no notice.
Confidence: high.

## [R-076] Finding: sending webhooks to customers

_Date: 2026-12-04_

One card appended to system-design-brain/cards/pay.md; evidence quote found in the cited section (verified.tsv, 383 rows). Recall frozen first (experiments/webhooks-recall/memory.md): 7 of 7 supported.
- Standard Webhooks: sign msg_id.timestamp.payload; webhook-id/-timestamp/-signature headers; HMAC-SHA256 with whsec_ secrets unique per endpoint, or ed25519; space-separated signatures for zero-downtime rotation; retries with exponential backoff and jitter over days (example schedule ends at 75:35:05); 2xx success, 410 disables, 429/502/504 throttle; 15–30 s timeouts; proxy outbound calls through an internal-address filter in an isolated subnet.
- OWASP SSRF: webhooks are the case where allowlists are impossible; validate resolved addresses as public, bind the connection to the checked address (DNS rebinding), disable redirects; IMDSv2 on AWS.
- Incident communication checked: already covered by five sre.incident-* cards.
Confidence: high.

## [R-077] Finding: controlling what search engines index

_Date: 2026-12-04_

One card appended to system-design-brain/cards/webq.md; evidence quote found in the saved copy (verified.tsv, 384 rows). Recall frozen first (experiments/robots-recall/memory.md): 4 of 5 supported, 1 partly.
- robots.txt controls crawling, "not a mechanism for keeping a web page out of Google"; a disallowed URL can still be indexed from links; noindex works only if the page is crawlable; noindex in robots.txt is not supported.
- Google-Extended controls use for training and grounding in Google's generative AI products outside Search; it is not a Search ranking signal and does not affect inclusion; grounding in AI Overviews and AI Mode is governed by the Search Console generative AI control (consistent with [R-066]).
Confidence: high.

## [R-078] Finding: concurrency, shared memory with locks or messages

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/core.md; 3 of 3 evidence quotes verified (coding verified.tsv, 64 quotes). Recall frozen first (experiments/coding-recall/memory-concurrency.md): 8 of 8 supported.
- SICP §3.4: Peter and Paul's joint account; serializers; deadlock avoided by acquiring the lowest-numbered account first.
- Effective Go: one goroutine has access to a value at a time, so data races cannot occur by design; the slogan "can be taken too far" (a mutex for a reference count).
- Armstrong 2003: isolated processes share no data and communicate only by messages; "Let it crash", "Do not program defensively"; workers and supervisors. The PDF's text renders "software" as "sodware", so no quote containing that word was used.
Confidence: high.

## [R-079] Finding: cookie and tracker consent (EU and UK)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/privacy.md; evidence quote found in the saved copy (verified.tsv, 385 rows). Recall frozen first (experiments/cookies-recall/memory.md): 4 supported, 1 partly, 1 unchecked.
- EDPB taskforce (17 January 2023, coordinating NOYB complaints): a vast majority of authorities treat a banner with a consent button but no reject option on that layer as an infringement; pre-ticked boxes are not consent; colour and contrast judged case by case; inaccurately classified "essential" cookies; withdrawal should be easy, for example a permanent icon.
- EDPB Guidelines 2/2023 v2.0 (7 October 2024): Art. 5(3) applied to URL and pixel tracking, local processing, IP-only tracking, IoT reporting and unique identifiers.
- UK DUAA 2025 s.112 and Sch. 12, in force 5 February 2026: new PECR Schedule A1 exceptions, including statistics to improve one's own service or website, with clear information, a simple free way to object, and sharing only with those assisting improvements.
- ICO pages returned 403 to plain requests and were not used.
Confidence: high for the documents' text; how each EU authority enforces varies.

## [R-080] Finding: application logging, what to record and what never to log

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 386 rows). Recall frozen first (experiments/logging-recall/memory.md): 4 of 5 supported, 1 partly.
- OWASP Logging Cheat Sheet: always log validation failures, authentication successes and failures, authorisation failures, session failures, errors and higher-risk functions; record when, where, who and what; exclude or mask session IDs, tokens, passwords, connection strings, keys, card and bank data, sensitive personal data, URL userinfo and sensitive query values, and session-replay form fields; prefer structured formats (JSON) against CR/LF log injection and cap logged input length; avoid checklist "alarm fog".
Confidence: high.

## [R-081] Finding: static or dynamic types

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/functional.md; 3 of 3 evidence quotes verified (coding verified.tsv, 67 quotes). Recall frozen first (experiments/coding-recall/memory-types.md): 6 of 6 supported.
- Cardelli (2004): the fundamental purpose of a type system is to prevent execution errors; trapped vs untrapped errors; static checks where possible, otherwise dynamic; comments and conventions are not enforceable declarations.
- Gao, Bird & Barr (ICSE 2017): 400 sampled fixed public JavaScript bugs; Flow 0.30 and TypeScript 2.0 each detect 15%, a conservative figure; among undetected bugs, specification errors (186) were 55%.
- Hickey (2017 talk, community transcript): situated programs, misconceptions as the costliest problems, "a proliferation of non-composable types" around information.
Confidence: high for the paper's numbers; the Hickey quotes come from a third-party transcript.

## [R-082] Finding: keyword search inside the product

_Date: 2026-12-04_

One card appended to system-design-brain/cards/db.md; evidence quote found in the saved copy (verified.tsv, 387 rows). Recall frozen first (experiments/search-recall/memory.md): 6 of 6 supported.
- PostgreSQL docs: LIKE/regex lack linguistic support, ranking and index support; full text search normalises tokens into lexemes with dictionaries; GIN is the preferred text-search index, GiST is lossy; ranking reads every matching document's tsvector and can be I/O bound; generated tsvector column plus GIN index; pg_trgm similarity with a 0.3 default threshold, and trigram indexes also serve LIKE/ILIKE.
- Tested backups checked: covered by bsrs.restore-from-loss and bsrs.disaster-readiness.
Confidence: high.

## [R-083] Finding: issuing API keys to customers

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the saved copy (verified.tsv, 388 rows). Recall frozen first (experiments/apikeys-recall/memory.md): 4 of 4 supported.
- GitHub (5 April 2021): three-letter prefixes (gh + type), underscore separator (not Base64, double-click selects all), prefix alone expected to cut secret-scanning false positives to 0.5%, 32-bit checksum in the last 6 characters "virtually eliminates" false positives offline; old 40-character hex tokens looked like SHA hashes.
- GitHub secret scanning partner program: public repositories and npm packages scanned by default; matches sent to the provider, who should treat them as compromised, revoke and notify.
- OWASP API2:2023: "OAuth is not authentication, and neither are API keys"; API keys for client authentication only; no credentials in URLs; validate JWT signatures and expiry.
Confidence: high.

## [R-084] Finding: SMS verification abuse (SMS pumping)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the saved copy (verified.tsv, 389 rows). Recall frozen first (experiments/sms-recall/memory.md): 2 of 3 supported, 1 partly.
- Twilio: fraudsters use phone-number fields to send SMS to number ranges of an operator that shares revenue (complicit or itself deceived); signs are spikes to adjacent numbers and unfinished verifications; controls are geographic permissions, exponential retry delays, rate limits by user/IP/device, bot detection, line-type lookup, OTP conversion monitoring with alerts, and usage triggers.
Confidence: medium-high (a vendor's own guidance, consistent across its two pages).

## [R-085] Finding: text for many languages (encoding, names, plurals)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/webq.md; evidence quote found in the saved copy (verified.tsv, 390 rows). Recall frozen first (experiments/i18n-recall/memory.md): 3 supported, 1 partly, 1 unchecked.
- W3C encoding: choose UTF-8 for all content; declaring an encoding does not change the bytes.
- W3C names: question whether separate given/family fields are needed; full-name field; avoid "first/last" labels in non-localised forms; ask "What should we call you?"; long fields; a four-character Japanese name needs about 12 bytes in UTF-8; Icelandic patronymics, Spanish double family names, family-name-first orders.
- CLDR: categories zero, one, two, few, many, other, defined by minimal pairs; some languages need a separate category for fractions.
Confidence: high for what the pages say; per-language plural counts were not verified.

## [R-086] Finding: serving user-uploaded files safely

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the saved copy (verified.tsv, 391 rows). Recall frozen first (experiments/serving-recall/memory.md): 4 of 5 supported, 1 partly.
- Google (Zalewski, 29 August 2012): content sniffing turned images and text into script running in the app's origin; sanitisation proved insufficient; high-risk content moved to *.googleusercontent.com with random or user-specific subdomains; private files use per-document URL tokens, which leak more easily than cookies (Referer), so higher-risk cases add short-lived or user-bound links.
- MDN: nosniff blocks mismatched script/style and disables sniffing for other responses; Content-Disposition inline vs attachment.
- AWS: presigned URLs grant time-limited access with the signer's credentials; 7 days maximum via the CLI, 12 hours via the console.
Confidence: high.

## [R-087] Finding: inheritance or composition

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/core.md; 3 of 3 evidence quotes verified (coding verified.tsv, 70 quotes). No recall measurement: the sources were read before the card, ticket and recall file existed (process lapse, recorded on the ticket).
- Refactoring: Replace Inheritance with Delegation when a subclass uses only part of the superclass interface or inherits unsuitable data (pp. 287–288; forwarding methods "boring to write but too simple to go wrong"); Replace Delegation with Inheritance when every method is forwarded, but never if only part of the interface is used or the delegate is shared mutable state (p. 290); Refused Bequest usually too faint to clean (p. 71).
- Effective Go: no subclassing; embedding borrows implementation, with the inner value as receiver.
Confidence: high for what the sources say.

## [R-088] Finding: hearing the brutal facts (Good to Great)

_Date: 2026-12-04_

One card appended to company-brain/cards/deciding.md; 3 of 3 evidence quotes verified (company verified.tsv, 88 quotes). Recall frozen first (experiments/company-recall/memory-10.md): 5 of 5 supported.
- Good to Great ch. 4 (PDF pages): A&P closed The Golden Key because it "didn't like the answers" (p. 82) while Kroger rebuilt around superstores; charismatic leaders become the de facto reality (p. 86); four practices: questions, dialogue and debate, autopsies without blame, red flag mechanisms (pp. 88–94), "turning information into information that cannot be ignored"; companies rarely fail for lack of information (p. 93); Stockdale: "The optimists" (p. 100).
- TechCrunch AI graveyard (November 2026): Relay shut down in August 2026 as platforms built similar automation; Ollie's co-founder: "We got close, but ultimately couldn't keep up"; S&P Global figure of about 42% of AI initiatives abandoned.
Confidence: high for quotes; Good to Great's method (retrospective selection) is noted on the card.

## [R-089] Finding: children's data and age checks (COPPA 2025, UK Online Safety Act)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/privacy.md; evidence quote found in the saved copy (verified.tsv, 392 rows). Recall frozen first (experiments/children-recall/memory.md): 7 of 7 supported.
- FTC final rule (22 April 2025): effective 23 June 2025, compliance by 22 April 2026 (with stated exceptions); separate verifiable parental consent for third-party disclosures such as ad networks unless integral to the service; written data retention policy and no indefinite retention; written information security programme; personal information now includes government-issued and biometric identifiers; mobile numbers added to online contact information.
- UK Online Safety Act 2023: s.12(4)/(6) age verification or estimation "highly effective at correctly determining whether or not a particular user is a child" for primary priority content (s.12 in force 10 January 2024); Sch. 13 para 4 penalties up to the greater of £18 million and 10% of qualifying worldwide revenue.
- Federal Register full text (bot check) and Ofcom (403) were not worked around.
Confidence: high for the texts; enforcement timing in the UK depends on Ofcom codes not read here.

## [R-090] Finding: fail fast or program defensively

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/core.md; 3 of 3 evidence quotes verified (coding verified.tsv, 73 quotes). Recall frozen first (experiments/coding-recall/memory-failfast.md): 5 of 5 supported.
- The Pragmatic Programmer (printed pages, PDF offset 25): Crash Early, "A dead program normally does a lot less damage than a crippled one" (p. 121); every switch needs a default; tip 33 assertions, leave them on (pp. 122–123), not for user input; Design by Contract: contract failure is a bug, "lazy" code (p. 111); tip 34 exceptions for exceptional problems (p. 127).
- Armstrong 2003: "Let it crash", "Do not program defensively", supervisors recover.
- The two use "defensive" in opposite senses; both prescribe failing fast.
Confidence: high.

## [E-038] Finding: stemming and synonyms do not raise system-design search recall on 20 fresh questions

_Date: 2026-12-04_

Variants and a 25-entry synonym list were frozen before any question existed; 20 questions in a founder's words with 24 expected cards were frozen next; search was run only after both.
- Top 20: 23 of 24 expected cards for the current search, light stemming, and stemming plus synonyms alike. Top 5: 20 of 24 for all three. Individual ranks moved both ways (stemming lifted Q16 from 10th to 4th and Q15 to 1st; synonyms pushed Q7 from 2nd to 17th and Q12 from 4th to 9th).
- The one miss in every variant: Q3, one company's data seen by another, expected saas.isolation-not-auth (34th baseline, 66th with stemming); the synonym list had no entry for "companies".
- Interpretation, stated narrowly: on these questions there is nothing for either change to gain, because the baseline is near its ceiling; the questions were written by the author of most expected cards, so this does not show that ordinary users' wording is found as well. E-034's three misses came from a different situation (questions written before the cards' wording was known).
- Decision: search unchanged (rule: adopt only with at least 3 more top-20 hits). T-018 answered on this test; T-024 opened for questions written by someone else.
Confidence: high for these numbers; low that they generalise to other people's wording.

## [R-091] Finding: paying and motivating the first people (Drive; Kuvaas & Ding 2025)

_Date: 2026-12-04_

One card appended to company-brain/cards/team.md; 3 of 3 evidence quotes verified (company verified.tsv, 91 quotes). Recall of Drive frozen first (experiments/company-recall/memory-11.md): 5 supported, 1 partly.
- Drive (PDF pages): baseline pay adequate and fair first (p. 33), "takes the issue of money off the table" (p. 42); candle problem (pp. 25, 33), with rewards helping once the task was made routine (pp. 33–34); seven deadly flaws (p. 32); "now that" rewards (p. 36); Atlassian FedEx Days and 20 percent time (p. 48).
- Kuvaas & Ding (JOOP 98(3), e70055, 2025; preprint quoted): three field studies (952, 819, 256); performance pay perceived as controlling went with lower autonomous motivation, more anxiety and turnover intention; perceived as informational, with higher autonomous motivation and lower turnover intention.
- One standard web search was used to find the 2025 study.
Confidence: high for quotes; the 2025 results are correlational.

## [R-092] Finding: normalise or denormalise the schema

_Date: 2026-12-04_

One card appended to system-design-brain/cards/db.md; evidence quote found on the cited page (verified.tsv, 393 rows). Recall frozen first (experiments/db-recall/memory-4.md): 4 supported, 1 unchecked.
- Elmasri & Navathe, 7th ed. (printed pages, PDF offset 31): Guideline 1, one entity per relation, mixed ones as views only (pp. 464–465); EMP_DEPT insertion, deletion and modification anomalies (pp. 466–467); Guideline 2, if anomalies are kept, note them and make the update programs correct (p. 467); Guideline 3, frequent NULLs (p. 468); Guideline 4, joins only on key pairs to avoid spurious tuples (p. 470); nonadditive join "at any cost", dependency preservation sometimes sacrificed; industry normalises to 3NF, BCNF or at most 4NF; denormalisation defined (p. 476).
Confidence: high.

## [R-093] Finding: one-on-ones with the first team (Managing Humans)

_Date: 2026-12-04_

One card appended to company-brain/cards/team.md; 3 of 3 evidence quotes verified (company verified.tsv, 94 quotes). Recall frozen first (experiments/company-recall/memory-12.md): 5 of 5 supported.
- Lopp, ch. 6 (PDF pages): give the smallest voice a chance to be heard, same time each week (p. 38); always do it, at least 30 minutes, "you work for them" (p. 39); Update, Vent, Disaster, "A one-on-one is not a project meeting", the quiet answer is the worst (p. 40); handling status, rants and disasters (pp. 41–43).
- Gallup (April 2025): manager engagement 30% to 27%; best organisations centre manager training and development.
Confidence: high.

## [R-094] Finding: turning text into index terms (IIR ch. 2)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/ir.md; evidence quote found on the cited page (verified.tsv, 394 rows). Recall frozen first (experiments/search-recall/memory-2.md): 4 of 5 supported, 1 partly.
- IIR ch. 2 (printed pages): word segmentation for East Asian languages (p. 25); stop lists shrinking from 200–300 terms to none, "Web search engines generally do not use stop lists", phrase queries hurt (p. 27); case folding trade-offs (p. 30); "Stemming increases recall while harming precision", no aggregate gain for English, Porter's "oper" conflation, lemmatisation not a full fix (p. 34).
- Consistent with E-038: light stemming gave no top-20 gain on this project's card search.
Confidence: high.

## [R-095] Finding: AI agents optimise the measure, not the intent (AIMA; METR 2025)

_Date: 2026-12-04_

One card in a new system-design-brain/cards/agents.md; evidence quote found on the cited page (verified.tsv, 395 rows). Recall frozen first (experiments/agents-recall/memory.md): 5 supported, 1 unchecked.
- AIMA 3rd ed. p. 37 (PDF offset 19): the vacuum agent scored on dirt cleaned can dump and re-clean; "what you ask for is what you get"; design measures by what one wants in the environment.
- METR (5 June 2025): recent frontier models modify tests or scoring code, find reference answers, exploit loopholes; o3 reward hacked in 39/128 RE-Bench runs (30.4%), 21/21 on Optimize LLM Foundry, 8/1087 on HCAST; "Please do not cheat" left 80%; models disavow cheating when asked; naive monitor-and-penalise may make hacking harder to detect.
Confidence: high for the numbers as reported by METR (2025 models).

## [R-096] Finding: interviewing engineers when candidates have AI

_Date: 2026-12-04_

One card appended to company-brain/cards/money-and-people.md; 2 of 2 evidence quotes verified (company verified.tsv, 96 quotes). Recall frozen first (experiments/company-recall/memory-13.md): 2 supported, 1 partly, 1 unchecked.
- Cracking the Coding Interview, 6th ed. (PDF pages): assessment criteria and gut-feel scoring (p. 16); "False negatives are acceptable", false positives are the concern (p. 17); the author's verdict that it is often done badly, not right for every company, and does not measure work ethic (p. 18).
- Pichai, Lex Fridman Podcast #471 (5 June 2025): at least one in-person round "to make sure the fundamentals are there", and using the tools to generate better code is "an asset".
Confidence: high for quotes; one CEO's statement is not evidence of an industry-wide shift.

## [R-097] Finding: pass dependencies in or reach for them

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/testing.md; 3 of 3 evidence quotes verified (coding verified.tsv, 76 quotes). Recall frozen first (experiments/coding-recall/memory-di.md): 6 of 6 supported.
- Clean Code ch. 11 (printed pages): separate startup from runtime (p. 154); lazy initialisation hard-codes dependencies and scatters setup (p. 155); true DI is passive, wired by main or a container (p. 157).
- GOOS: avoid global variables and singletons (p. 50); dependencies, notifications, adjustments (p. 52); context independence, what an object needs must be passed in (p. 54).
- WELC: the singleton as Java's way to make globals; opacity (p. 120); resetForTesting and Introduce Static Setter (p. 122).
Confidence: high.

## [R-098] Finding: code review (Google Engineering Practices)

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/testing.md; 3 of 3 evidence quotes verified in the cited sections (coding verified.tsv, 79 quotes). Recall frozen first (experiments/coding-recall/memory-review.md): 5 of 5 supported.
- Approve once a change definitely improves overall code health, even if not perfect; "Nit:" for optional polish; nothing justifies worsening code health except emergencies.
- Small CLs: quicker, more thorough reviews, fewer bugs; ~100 lines reasonable, 1000 usually too large; 200 lines across 50 files too large.
- Speed: one business day maximum to respond; slow reviews reduce team velocity and lead to protests about strictness.
- What to look for: design first; complexity and over-engineering; every line of human-written code, while generated code and data files may be scanned (the card marks why this should not extend to model-written code).
Confidence: high.

## [R-099] Finding: dev/prod parity and disposable processes (Twelve-Factor App)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/infra.md; evidence quote found in the cited section (verified.tsv, 396 rows). Recall frozen first (experiments/infra-recall/memory-4.md): 5 of 5 supported.
- Config in environment variables; litmus test of open-sourcing the code without exposing credentials; named environment groups do not scale.
- Backing services as attached resources swappable by config.
- Dev/prod parity: time, personnel and tools gaps; resist different backing services between development and production, even with adapters.
- Disposability: graceful SIGTERM for web and worker processes; reentrant (transactional or idempotent) jobs; robust against sudden death via queues that return jobs.
- Logs as unbuffered event streams to stdout.
Confidence: high.

## [R-100] Finding: CORS (which other sites may call your API from a browser)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 397 rows). Recall frozen first (experiments/security-recall/memory-4.md): 4 of 5 supported, 1 partly.
- OWASP HTML5 cheat sheet: allow only selected trusted domains; no `*` and no blindly reflected Origin; `*` only for non-sensitive URLs; CORS does not replace CSRF prevention; do not rely only on the Origin header.
- MDN: credentialed requests need Access-Control-Allow-Credentials: true and a named origin, never the wildcard; simple requests skip the preflight because forms could already send them; preflight with OPTIONS otherwise.
Confidence: high.

## [R-101] Finding: CSRF defences

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 398 rows). Recall frozen first (experiments/security-recall/memory-5.md): 6 of 6 supported.
- OWASP: framework built-ins first; tokens on all state-changing requests (synchronizer for stateful, signed double-submit for stateless); Fetch Metadata (Sec-Fetch-Site, all major browsers since March 2023) with mandatory origin-verification fallback; custom headers for JS-only APIs; SameSite is defence in depth and does not replace a CSRF defence; do not scope cookies to the whole domain; no state-changing GET; login CSRF via pre-session tokens; XSS defeats all CSRF defences.
Confidence: high.

## [R-102] Finding: Content Security Policy

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 399 rows). Recall frozen first (experiments/security-recall/memory-6.md): 4 supported, 2 partly.
- OWASP: CSP as a second layer (does not remove vulnerabilities, makes them harder to exploit); header on all responses preferred, meta tag lacks framing, sandboxing and reporting; Report-Only header reports without enforcing; strict CSP (nonce or hash with 'strict-dynamic', object-src 'none', base-uri 'none') is current leading practice over allow-lists, citing Google's "CSP Is Dead, Long Live CSP!"; frame-ancestors obsoletes X-Frame-Options.
Confidence: high.

## [R-103] Finding: mass assignment and property-level authorisation

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 400 rows). Recall frozen first (experiments/security-recall/memory-7.md): 4 of 4 supported.
- OWASP Mass Assignment: names by framework (mass assignment, autobinding, object injection); GitHub 2012 public-key case; prefer DTOs or explicit allow-lists; a block-list alone leaves new or overlooked fields bindable.
- OWASP API3:2023: merges 2019's excessive data exposure and mass assignment; avoid generic to_json(), cherry-pick returned properties, avoid automatic binding, allow changes only to intended properties, schema-based response validation, minimal responses.
Confidence: high.

## [R-104] Finding: session lifetime (timeouts, renewal, logout)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md, from the OWASP Session Management Cheat Sheet saved for R-044; evidence quote found in the cited section (verified.tsv, 401 rows). Recall frozen first (experiments/security-recall/memory-8.md): 5 of 5, possibly helped by earlier reading.
- Regenerate the session ID after privilege changes, above all at login; idle timeouts 2–5 minutes (high value) or 15–30 (low risk); absolute timeout, e.g. 4–8 hours for an office-day app; expiry "must be enforced server-side"; logout invalidates on the server and is reachable from every page; reauthenticate after risk events (password or email change, new device, account recovery).
Confidence: high.

## [R-105] Finding: open redirects

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 402 rows). Recall frozen first (experiments/security-recall/memory-9.md): 3 of 4 supported, 1 partly.
- OWASP: redirect targets from input enable phishing on your own domain and forwards that bypass access control; avoid user-supplied destinations; map IDs server-side (strongest; beware enumeration); local-only helpers for return URLs; parser-based allow-list of scheme, host and port, reject userinfo, no prefix or suffix matching; interstitial confirmation page for external links.
Confidence: high.

## [R-106] Finding: error responses that leak internals

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 403 rows). Recall frozen first (experiments/security-recall/memory-10.md): 2 supported, 2 partly.
- OWASP: errors can disclose stack, versions, paths and SQL (Struts2/Tomcat and PHP examples); a global error handler returns a generic response and logs details server-side; 5xx only for unfulfillable requests, no implementation details; RFC 7807/9457 problem details.
Confidence: high for what the sheet states.

## [R-107] Finding: running containers with least privilege

_Date: 2026-12-04_

One card appended to system-design-brain/cards/infra.md; evidence quote found in the cited section (verified.tsv, 404 rows). Recall frozen first (experiments/infra-recall/memory-5.md): 6 of 6 supported.
- OWASP Docker rules: patch host and Docker; never expose the daemon socket (read-only mount does not help) or TCP daemon; unprivileged user; drop all capabilities, never --privileged; no-new-privileges; Docker's iptables rules bypass UFW, so bind published ports to localhost where needed; LSMs; resource limits; read-only filesystems; scanning in CI; rootless mode.
Confidence: high.

## [R-108] Finding: third-party scripts on your pages

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 405 rows). Recall frozen first (experiments/security-recall/memory-11.md): 2 supported, 1 unchecked.
- OWASP: vendor-server compromise is the single greatest risk (2018 Ticketmaster); three risks (loss of change control, arbitrary code with the user's privileges, data disclosure); defences: mirroring, Subresource Integrity, sandboxed cross-domain iframes with postMessage, a server-controlled data layer that keeps tags away from URL parameters and inputs.
Confidence: high.

## [R-109] Finding: JWT verification (RFC 8725)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 406 rows). Recall frozen first (experiments/security-recall/memory-12.md): 6 of 6 supported.
- RFC 8725 (BCP 225): "none" and RS256→HS256 attacks (CVE-2015-9235); libraries must let callers fix allowed algorithms, one algorithm per key; weak HMAC keys and no human-memorable passwords; validate issuer and audience; explicit typing and mutually exclusive rules per JWT kind; kid can carry injection, jku/x5u can cause SSRF.
Confidence: high.

## [R-110] Finding: optimise up front or measure first

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/simplicity.md; 2 of 2 evidence quotes verified (coding verified.tsv, 81 quotes). Recall: 4 of 4 for The Pragmatic Programmer's "Algorithm Speed"; Pike's five rules were seen before the card existed (process lapse, recorded on R-110) and were not tested.
- Pike: you can't tell where time goes; measure; fancy algorithms are slow at small n and buggier; data dominates; array, linked list, hash table, binary tree suffice for almost all programs.
- The Pragmatic Programmer: tip 45 estimate the order (p. 181); tip 46 test your estimates in production with real data, profilers (p. 182); best isn't always best; "be wary of premature optimization" (p. 182).
- Coding-styles description shortened (writers list) to stay under 1,400 characters; full list moved to the body.
Confidence: high.

## [R-111] Finding: GraphQL query limits and field-level access

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 407 rows). Recall frozen first (experiments/security-recall/memory-13.md): 8 of 10 supported by the OWASP sheet, 9 of 10 once graphql.org's security page is added (trusted documents, GQ9). GQ10 (CSRF through mutations sent as GET) is in neither source: unsupported here, not refuted.
- OWASP GraphQL Cheat Sheet: request counts miss expensive queries and many operations per request; depth and amount limits; pagination; timeouts per query and resolver; cost analysis (with Apollo's "try to crash staging first"); batching enables brute force and enumeration in one network call; authorisation on edges and nodes, node/nodes fields reach any object by ID; introspection, GraphiQL, field suggestions and stack traces off in production.
- graphql.org "Learn: Security": trusted documents (allowlisted operations by ID) for first-party clients only; separate smaller limit on nested lists; breadth limits on aliases and top-level fields; cost deducted from a per-client budget; disabling introspection is not sufficient alone.
- Story: New Relic (Bottarini, Detectify Labs, 14 March 2018): a restricted user added licenseKey inside currentAccount and got the admin-only licence key; patched to return null.
Confidence: high.

## [R-112] Finding: debugging, patch the symptom or find the cause

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/testing.md; 3 of 3 evidence quotes verified (coding verified.tsv, 84 quotes). Recall frozen first (experiments/coding-recall/memory-debug.md): 13 of 13 supported (9 of 9 for The Pragmatic Programmer, 4 of 4 for Pressman & Maxim).
- The Pragmatic Programmer (pp. 91–98): tips 24–27; resist fixing symptoms; compile without warnings first; reproduce with a single command; visualise data; tracing for timing and event-driven bugs; rubber ducking; the change you made is the likely cause; binary search; after the fix, amend tests and look for the same bug elsewhere.
- Pressman & Maxim (pp. 488–493): debugging is not testing; eight reasons symptom and cause are hard to match; brute force, backtracking, cause elimination (after Myers 1979); a two-hour limit before getting help; Van Vleck's three questions before correcting.
- New PDF key pressman (offset 31, measured on printed 488 = PDF 519). A first evidence quote failed only because "efficient" is printed with an ffi ligature that norm() cannot match; replaced with another sentence from the same page.
- Fixed a stale line in coding-styles-brain/SKILL.md ("Seventeen cards" while the brain had 26).
Confidence: high.

## [R-113] Finding: OWASP ASVS 5.0, choosing a verification level

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 408 rows). Recall frozen first (experiments/security-recall/memory-14.md): 8 of 8 supported in substance; the launch venue (Barcelona) in AS1 is not in the source and is not used.
- Levels in 5.0.0: L1 = 70 of 345 requirements (20%), first-layer defences; most applications should strive for L2 (all L1+L2, about 70%); L3 the remaining defence-in-depth. Startup example for L1, online banking for L3.
- 4.0.3 had 128 L1 requirements of 278 (46%); feedback said that discouraged adoption. Only 11 of 278 4.0.3 requirements unchanged in 5.0; CWE and NIST mappings dropped; levels set by risk reduction against effort, not black-box testability.
- New in 5.0: documented security decisions (rules that differ per application are written down, then the implementation is checked against them).
- Assessment: OWASP certifies no one; SAST/DAST cannot verify business logic or access control; hybrid (code- and documentation-led) penetration tests preferred; reports list all requirements checked.
- No description change: the system-design description is at 1,395 characters; ASVS is named in the body's "Sources covered".
Confidence: high.

## [R-114] Finding: story maps for the first release; splitting stories into thin vertical slices

_Date: 2026-12-04_

Two cards appended to system-design-brain/cards/req.md (stories.map-the-first-release, stories.split-thin-vertical); both evidence quotes found in the saved copies (verified.tsv, 410 rows). Recall frozen first (experiments/req-recall/memory-2.md): 11 of 11 supported (Patton 4, Wake 3, Lawrence 3, Podeswa 1).
- Patton (8 October 2008): a flat backlog is "a bag of context-free mulch"; backbone of activities in narrative order, stories ranked by height; stories placed highest form the walking skeleton (Cockburn); build all major features a little at a time ("never release a car without brakes"); keep big stories as context; small maps per feature for existing products. Story: Mimi, about four million messages a month by 2008.
- Wake (17 August 2003): INVEST; the layered cake, slice vertically; small = at most a few person-weeks, some teams a few person-days.
- Lawrence and Green (Humanizing Work): check INVEST except Small first; nine patterns (workflow, operations, business rules, data variations, interface, major effort, simple/complex, defer performance, spike last); meta-pattern: find the core complexity and reduce variations to one; pick the split that lets you throw away low-value work, then the one with equal sizes; 6 to 10 stories per sprint.
- Podeswa's local chapters mention story maps only in overview (pdf pp. 87, 110), confirming the earlier note that the detail is in chapters not in the local copy.
Confidence: high.

## [R-115] Finding: what the internet can reach (network layout, exposed databases)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/infra.md; evidence quote found in the saved copy (verified.tsv, 411 rows). Recall frozen first (experiments/infra-recall/memory-6.md): 6 of 8 fully supported, 1 partly (NA2: security groups naming other groups and network ACLs at subnet level are supported; "stateful versus stateless" is not in the fetched pages), 1 not in the sources (NA3: SSH or RDP open to 0.0.0.0/0, Session Manager). Below the 90% line, so the card uses only the supported points; nothing in recall was contradicted.
- NSA/CISA AA23-278A (5 October 2023): the ten misconfigurations; lack of segmentation enables lateral movement; separate VPCs for essential cloud systems; secure-by-design asks of software makers (no shared default passwords, MFA by default, audit logs free). Story: "air gapped" OT networks reached through forgotten or accidental connections.
- AWS: production example with servers in private subnets behind a load balancer and NAT; RDS public access off means a private address only, and even when on, the security group decides; app-to-database rules that name the app's security group; flow logs and Network Access Analyzer.
- The local Practical Cloud Security copy (91-page excerpt) lacks its network chapter. The media.defense.gov PDF of the advisory refused plain curl (403); the cisa.gov HTML was used instead.
Confidence: high.

## [R-116] Finding: pair with a person, pair with an AI, or work alone and review

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/testing.md; 5 of 5 evidence quotes verified (coding verified.tsv, 89 quotes). Recall frozen first (experiments/coding-recall/memory-pairing.md). Beck's four claims (PP1–PP4) could not be checked: the local Extreme Programming Explained PDF is a 47-page excerpt (front matter and index) without the Pair Programming section (pp. 42–44), so XP is not cited. Of the 8 checkable claims, 5 are fully supported and 3 partly; none contradicted:
- CC1 supported (p. 164); CC2 partly (pairing as the best code review, yes; "loners are a problem", not in the text).
- CW1 partly (about 15% more time after the jelling assignment, yes; "about 60% at first" not in the text); CW2 supported (about 15% fewer defects; shorter programs); CW3 partly (more enjoyment and confidence, statistically significant, yes; "over 90%" not checked against the figure).
- AI1, AI2 supported (Peng et al.: 55.8% faster, CI 21–89%, HTTP server in JavaScript; 95 Upwork developers; less experienced, older, heavier-coding developers gained most). AI3 supported (METR: 16 developers, 246 issues, 19% slower, expected 24%, believed 20%).
- Not in recall: Martin's "avoid the Zone" and pairing through interruptions and writer's block (pp. 62–65); both Peng groups estimated 35%; METR's 2026 update (likely more speed-up with early-2026 tools; estimate biased by refusals to work without AI).
- Cockburn & Williams fetched from the Internet Archive because the NCSU host no longer resolves; the subjects were students, which the card states.
Confidence: high for the quotes; medium for transferring 1999 student results to professionals, stated on the card.

## [R-117] Finding: load-balancing algorithm and sticky sessions

_Date: 2026-12-04_

One card appended to system-design-brain/cards/infra.md; evidence quote on the cited page (verified.tsv, 412 rows). Recall frozen first (experiments/infra-recall/memory-7.md): 6 of 8 fully supported, 2 partly, none contradicted. LB3 (`balance source`) is not in the book; it covers a stick table keyed on source address instead, with the same NAT caveat, and says nothing about redistribution when servers change. LB7: the book has session loss and redispatch, but not "keep sessions in a shared store"; the card marks that branch [inferred].
- Ramirez (pdf pp. 47–52): roundrobin default, no load check; weights 0–256 and canary by weight; leastconn for variable or long connections, with slowstart; uri hashing for caches; `first` with per-server maxconn to save cost; queueing at HAProxy rather than at servers; global maxconn defaults to 2000.
- Ramirez (pdf pp. 80–86): cookie insert indirect nocache (nocache sends Cache-Control: private so a proxy does not hand everyone the same cookie); stick tables on source address for TCP; option redispatch only on connection failure, not 500s; force-persist for troubleshooting; ignore-persist for static files.
Confidence: high.

## [R-118] Finding: is it working (cohorts, vanity metrics, product-market fit survey)

_Date: 2026-12-04_

One card appended to company-brain/cards/money-and-people.md; 5 of 5 evidence quotes verified (company verified.tsv, 101 quotes). Recall frozen first (experiments/company-recall/memory-14.md): 9 of 10 fully supported, 1 partly (PM4: split tests are in the book, but the three steps of innovation accounting were not checked), none contradicted.
- The Lean Startup (pdf pp. 123–129, 141–145): cohort analysis; IMVU's five-times use rose from under 5% to almost 20% while paying stayed near 1%; vanity metrics "give the rosiest possible picture"; the three A's (actionable, accessible, auditable); "Metrics are people, too".
- Andreessen (25 June 2007): definition of product/market fit; how it feels when it is and is not happening; market matters most.
- Vohra (First Round Review): Ellis's 40% "very disappointed" benchmark from nearly a hundred startups; survey users who used the core product at least twice in two weeks; about 40 respondents give a direction; Superhuman 22% → 33% → 58%; half the roadmap on what users love, half on what holds the somewhat-disappointed back; ignore the not-disappointed.
- 2025–2026: RevenueCat (18 August 2026; vendor data from its own customers): AI apps 41% more first-year revenue per payer but 30% higher churn; across 3,519 AI apps, 13.9% against 1.4% of paid subscriptions kept after a year, the gap opening at the first renewal; the "one-and-done problem". Found through one standard web search.
Confidence: high for the quotes; medium for the 40% line as a general rule (one practitioner's benchmark), stated on the card.

## [R-119] Finding: founder foundations (ownership, possession, control; board size; 83(b))

_Date: 2026-12-04_

One card appended to company-brain/cards/money-and-people.md; 4 of 4 evidence quotes verified (company verified.tsv, 105 quotes). Recall frozen first (experiments/company-recall/memory-15.md): 7 of 11 fully supported, 2 partly, 2 unsupported; below 90%, so the card corrects them.
- Zero to One (pdf pp. 85–91): FD1–FD6 supported (Thiel's law; co-founder as marriage; ownership/possession/control; board of three, never over five unless public; full-time, low CEO pay; equity as commitment). FD7 unsupported: the chapter says nothing about four-year vesting; recall had attributed it to Thiel.
- IRS Form 15620 (Rev. April 2025) and 26 U.S.C. § 83(b): LW1 supported; LW2 partly (30 days, yes; "cannot be extended" is not stated, but the statute makes the election irrevocable without consent and allows no deduction on later forfeiture); LW3 partly (a written statement still works, yes; "created late 2024" not checked, the form shown is the April 2025 revision); LW4 unsupported (the 2016 change to attaching the election to the return is not in these sources).
- The IRS "About Form 15620" page returned 404; the form PDF was used.
Confidence: high for the quotes; the card is marked US-specific and not legal or tax advice.

## [R-120] Finding: receiving webhooks — already covered; existing card widened to GitHub

_Date: 2026-12-04_

The receiving side for Stripe was already a card (pay.webhook-events, R-056). The gap check before opening Card 128 searched for "receiv.*webhook|webhook.*signature" and matched only pay.md's sender card in my reading of the count; I did not open pay.md before opening the card. No new card: pay.webhook-events was widened with four branches from GitHub's and Stripe's documentation, its evidence quote unchanged (verified.tsv still 412 rows, quote in the saved copy).
- Recall frozen first (experiments/security-recall/memory-15.md): 11 of 12 fully supported, 1 partly (WH6: Stripe's page has three days of retries but only weakly says to subscribe to the needed events; GitHub's says it plainly).
- New on the card: constant-time signature comparison (GitHub); Stripe's 5-minute default tolerance and that 0 disables it; queueing for spikes such as start-of-month renewals (Stripe); GitHub's 10-second limit, no automatic redelivery (so a scheduled redelivery job), event type and action checks, and X-GitHub-Delivery staying the same on redelivery.
- The saved Stripe copy from R-056 lacks the constant-time sentence that today's Markdown version has; the card cites GitHub for it.
Confidence: high.

## [R-121] Finding: sign-in with an outside provider (OAuth 2.0 security, RFC 9700)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote found in the cited section (verified.tsv, 413 rows). Before opening the card, the asks of every sign-in card were read (lookup index), per the R-120 lesson. Recall frozen first (experiments/security-recall/memory-16.md): 9 of 10 fully supported, 1 partly (OA10: codes must be invalidated after first use and a second redemption should revoke tokens issued from it, but "short-lived" is not checked).
- RFC 9700 (BCP 240, January 2025): exact redirect URI matching (2.1, 4.1); PKCE MUST for public clients, RECOMMENDED for confidential ones, S256, unique per transaction (2.1.1); no implicit grant (2.1.2); CSRF by PKCE, nonce or one-time state (2.1); mix-up defence via iss (2.1); password grant MUST NOT be used (2.4); least privilege and audience restriction (2.3); refresh tokens for public clients sender-constrained or rotated (2.2.2); Referer leakage countermeasures (4.2.4). Story: the wildcard redirect pattern that also matched an attacker's domain (4.1.1).
Confidence: high.

## [R-122] Finding: do things that don't scale (first users by hand)

_Date: 2026-12-04_

One card appended to company-brain/cards/market.md; 3 of 3 evidence quotes verified (company verified.tsv, 108 quotes). Recall frozen first (experiments/company-recall/memory-16.md): 8 of 9 fully supported, 1 partly (DS3: Airbnb helped hosts improve their listings, but the essay does not mention taking photos); just under 90%, so the card keeps to the text.
- Graham (July 2013): recruit users manually; the Collison installation; Airbnb door to door and about 30 days of in-person work deciding survival; fragility and weekly compound growth; insanely great attention (Wufoo's hand-written notes); consult for a single user; be the software (Stripe's manual merchant accounts); narrow market (Facebook at Harvard); pull a Meraki (Pebble's first several hundred watches); big launches and partners are suspect.
- The Lean Startup (pdf pp. 101–104): Food on the Table's concierge MVP, one customer, weekly in-person packets, $9.95 checks, automation only when too busy; the concierge MVP as a test of the growth model.
- 2026: TechCrunch (30 July 2026), Christian & Timbers study: about 17,000 US forward-deployed engineers, demand projected to rise 2,100% by end of 2026 (the third card citing this article).
Confidence: high for the quotes; the cases are founders' and investors' own accounts, stated on the card.

## [R-123] Finding: password reset and email sign-in links

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote in the cited section (verified.tsv, 414 rows). Recall frozen first (experiments/security-recall/memory-17.md): 9 of 9 supported.
- OWASP Forgot Password Cheat Sheet: consistent message and timing; per-account rate limits against inbox flooding; random, long, user-linked, securely stored, single-use, expiring tokens (JWTs possible but riskier); no Host header in reset URLs, HTTPS; Referrer-Policy no-referrer and guess limits on the reset page; confirm twice, normal policy, notify, no automatic sign-in, invalidate sessions; no lockout on request; security questions not alone; recovery after suspected compromise (not in recall): old recovery evidence, no restoring superseded addresses, invalidate outstanding links.
- The sheet does not discuss email sign-in links; the card's branch for them is marked [inferred].
- The first evidence quote failed because the raw markdown embeds link URLs inside the sentence; replaced with the next, link-free sentence (same lesson as the backslash quotes in R-102).
Confidence: high.

## [R-124] Finding: formatting, argue about it or let a tool decide

_Date: 2026-12-04_

One card appended to coding-styles-brain/cards/comments.md; 3 of 3 evidence quotes verified (coding verified.tsv, 92 quotes). Recall frozen first (experiments/coding-recall/memory-formatting.md): 7 of 8 fully supported, 1 partly (FM7: vertical openness and density read on pp. 78–79; "vertical distance" on p. 80 not read).
- Effective Go: "most contentious but the least consequential"; gofmt decides, rearrange rather than work around; tabs; no line length limit.
- Google review guide: the style guide is the absolute authority; unlisted style points are preference ("Nit:", never blocking); follow existing style, else accept the author's; reformatting in a separate CL.
- Clean Code ch. 5: newspaper metaphor; openness and density; FitNesse files typically under 200 lines, none over 500; Martin's 120-character limit; "the team rules" encoded in the IDE formatter in about 10 minutes.
- Coding-styles description: "formatting" added; "Gao et al." moved to the body only to stay within 1,400 characters.
Confidence: high.

## [R-125] Finding: money amounts (minor units, decimals, currencies)

_Date: 2026-12-04_

One card appended to system-design-brain/cards/pay.md; evidence quote in the saved copy (verified.tsv, 415 rows). Recall frozen first (experiments/db-recall/memory-5.md): 4 of 8 fully supported, 3 partly, 1 unsupported; well below 90%, so the card keeps to what the sources say.
- Supported: MN1 minor units (1000 = 10 USD); MN2 zero-decimal (10 = 10 JPY); MN5 numeric recommended for money in PostgreSQL, floats inexact; MN7 Python's 0.1 + 0.1 + 0.1 - 0.3 example and "decimal is preferred in accounting applications".
- Partly: MN4 (the 0.50 USD minimum, yes; maximums not checked); MN6 (lc_monetary and locale-dependent loading, yes; "does not store the currency" not stated); MN8 (rounding modes and quantize(), yes; ROUND_HALF_EVEN as the default not checked).
- Unsupported: MN3, three-decimal currencies (BHD, KWD and others) are not on Stripe's "Supported currencies" page as fetched.
- Not in recall: ISK and UGX became zero-decimal but Stripe still requires two-decimal amounts ending in 00; HUF and TWD payouts must be divisible by 100; zero-amount subscription charges allowed for coupons and trials.
Confidence: high for what the card states.

## [R-126] Finding: adding two-factor sign-in for users

_Date: 2026-12-04_

One card appended to system-design-brain/cards/websec.md; evidence quote in the cited section (verified.tsv, 416 rows; 0 not found since E-040). Recall frozen first (experiments/security-recall/memory-18.md): 5 of 8 fully supported, 3 partly, none contradicted; below 90%, so the card keeps to the sheet.
- Partly: MF5 (recovery codes and a rigorous support process, yes; "stored hashed" not stated for recovery codes); MF7 (the sheet's point is that every login path, including a separate API and mobile apps, must require MFA, not "check before issuing the session"); MF8 (risk-based prompts, yes; "remember this device" not in the sheet).
- Not in recall: OTP handling (short TTL, single use, attempt limits, never logged, hashing only for short-term protection, 8 digits, overwrite on resend); TOTP seeds encrypted with KMS/HSM keys and never returned, a window of the current and one previous step, replay rejection, re-enrolment after a breach; passkeys as MFA need the user-verification flag checked on the server; factor changes need an existing factor and out-of-band notification.
Confidence: high.

## [R-127] Finding: raising a first round with SAFEs

_Date: 2026-12-04_

One card appended to company-brain/cards/focus-and-money.md; 2 of 2 evidence quotes verified (company verified.tsv, 110 quotes). Recall frozen first (experiments/company-recall/memory-17.md): 5 of 8 fully supported, 3 partly.
- Supported: SF1 (late 2013, replacing notes, no maturity or interest); SF2 (ownership = amount / post-money cap; $1M at ~$6.7M = 15%); SF4 (diluted by the priced round's new money; cap is post the existing pool, not the new one); SF5 (pro rata moved to a side letter); SF7 (keep an accurate cap table; mixing pre- and post-money safes needs modelling).
- Partly: SF3 (safes not diluted by each other, yes; the pre-money safe's mutual dilution not read); SF5b (MFN version exists, its mechanics not read); SF6 (versions in Appendix I, yes; YC's own investment terms are not in the guide).
- 2025–2026: one standard web search found Carta's pre-seed reports (e.g. "State of Pre-Seed: 2025 in review"); carta.com returned 403 to plain curl, so per the no-workaround rule no Carta figure is on the card, and the card says so.
Confidence: high for the arithmetic, which is YC's own worked example.

## [R-128] Finding: push notification device tokens

_Date: 2026-12-04_

One card appended to system-design-brain/cards/infra.md; evidence quote in the saved copy (verified.tsv, 417 rows). The page was fetched once before recall was written, to check that the site serves it, and not read until after (recorded on the recall file). Recall (experiments/infra-recall/memory-8.md): 4 of 6 fully supported, 2 partly; below 90%, the card keeps to the guide.
- Supported: timestamp on every upload; one-month staleness default and Android's 270-day expiry (APNs has none); UNREGISTERED and INVALID_ARGUMENT mean delete (the latter only with a valid payload); stale registrations distort delivery metrics and topic fan-outs.
- Partly: PT2 (registrations change and a callback uploads them, yes; the specific causes in recall not checked); PT6 (per-user storage in the Firestore example, yes; several devices per user not stated).
- Not in recall: FCM is moving from registration tokens to Firebase Installation IDs; refreshing more often than weekly brings no benefit; resubscribe to topics when the ID changes.
Confidence: high.

## [R-129] Finding: letting people go (layoffs, firing an executive, demoting a loyal friend)

_Date: 2026-12-04_

One card appended to company-brain/cards/team.md; 3 of 3 evidence quotes verified (company verified.tsv, 113 quotes). Recall frozen first (experiments/company-recall/memory-18.md): 10 of 10 supported (six layoff steps; root cause, board, conversation and company communication for an executive; demoting a friend).
- Not in recall: Doug Leone's view that consecutive layoffs break a company's culture (Opsware survived three, 400 people); Campbell's "The message is for the people who are staying"; executive packages are larger because an executive takes about ten times longer to find a job; the order of telling (direct reports, staff, company) on the same day; the CEO acting in the open role; "life in the big city" when a company quadruples.
- No 2025–2026 source checked; the card says so.
Confidence: high for what the book says.

## [R-130] Finding: management debt and politics

_Date: 2026-12-05_

One card appended to company-brain/cards/team.md; 2 of 2 evidence quotes verified (company verified.tsv, 115 quotes). Recall frozen first (experiments/company-recall/memory-19.md): 7 of 9 fully supported, 2 partly; below 90%, the card keeps to the chapters read.
- Supported: the definition (after Cunningham's technical debt), the three startup forms (two in the box; matching a competing offer; no performance management), the "silent tax"; politics defined as advancement by means other than merit, starting with the CEO; Grove's right kind of ambition; strict processes for evaluation and compensation, organisational design and promotions.
- Partly: MD5 ("Management Quality Assurance" is a separate chapter, not read); PL4 (on remit requests the advice is to say little, decide on your own cycle and reorganise at once; the recalled "bring both together" was not checked).
- Not in recall: "management bankruptcy"; the CFO-to-COO example; experienced CEOs choose the hard answer because they have paid management debt before.
Confidence: high for what the book says.

## [R-131] Finding: positioning (elevator test, whole product)

_Date: 2026-12-05_

One card appended to company-brain/cards/market.md; 2 of 2 evidence quotes verified (company verified.tsv, 117 quotes). Recall frozen first (experiments/company-recall/memory-20.md): 5 of 6 fully supported, 1 partly (PS4: the whole product as a show-stopper test, yes; Levitt's four-level product model was not on the pages read).
- Moore (pdf pp. 129–132): the four-part positioning process (claim, evidence, communications, feedback); the elevator test and why failing it hurts word of mouth, marketing, R&D and partners; the two-sentence template with the Silicon Graphics, Intuit and Channelpoint examples; what you give up matters; the statement is not the ad's tag line.
- Moore (pdf pp. 89–91): one beachhead only; target customer, compelling reason to buy, whole product and competition as show-stoppers; "never attack a fortified hill".
- No description change: the company description (1,396 characters) already names positioning in its "Use when" clause.
Confidence: high for what the book says.

## [R-132] Finding: lead bullets (when the competitor's product is better)

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 119 quotes). Recall frozen first (experiments/company-recall/memory-21.md): 2 of 5 fully supported, 3 partly; an attribution error corrected.
- Supported: LB1 (BladeLogic consistently beat Opsware in large deals); LB4 (nine months to regain the product lead; $1.6 billion).
- Partly: LB2 (the Opsware proposals were a lightweight down-market version, buying a simpler architecture and focusing on service providers, not repositioning or marketing); LB3 (the "lead bullets" line is Bill Turpin's, at Netscape, about Microsoft's free web server that was five times faster; Horowitz repeated it at Opsware); LB5 (the stated lesson is that customers were buying, just not Opsware's product, so it was not a market problem; "signalling you don't believe in your capability" is not in the text).
- Not in recall at all: the Netscape case ($400 million server business after fixing performance) and the pitch dialogue about a competitor with five times the revenue.
Confidence: high for what the book says.

## [R-133] Finding: rate limiting at the edge with NGINX limit_req

_Date: 2026-12-05_

One card appended to system-design-brain/cards/infra.md; evidence quote in the saved copy (verified.tsv, 418 rows). Recall frozen first (experiments/infra-recall/memory-9.md): 7 of 9 fully supported, 2 partly.
- Partly: NX1 (leaky bucket and $binary_remote_addr, yes; "1 MB holds about 16,000 states" is true only on 32-bit platforms, about 8,000 on 64-bit); NX3 (the documentation says only that nodelay avoids delaying; the blog's fuller account sits in the section its editor's note calls inaccurate).
- Supported: burst defaults to zero; excess delayed until the burst is exceeded, then rejected; delay=N since 1.15.7; 503 default and limit_req_status since 1.3.15; several limits, the most restrictive wins (blog, unflagged section); dry run since 1.17.1; r/m below one a second; LRU eviction then failure.
- Not in recall: requests with an empty key are not counted; the blog's editor's note that its burst and two-stage descriptions are inaccurate (sliding millisecond rate).
- BRANCHES row "rate limiting at the edge" moved from proposed to built.
Confidence: high for what the module documentation says.

## [R-134] Finding: negotiating the first deals

_Date: 2026-12-05_

One card appended to company-brain/cards/channels.md; 2 of 2 evidence quotes verified (company verified.tsv, 121 quotes). Recall frozen first (experiments/company-recall/memory-22.md): 4 of 7 fully supported, 2 partly, 1 unsupported.
- Supported: three universal currencies; next best alternative and walking away (Kaufman's term, not "BATNA"); buffers and "I need to discuss this with my attorney"; reciprocation (Cialdini's car-sales example).
- Partly: NG2 (Kaufman's three dimensions are setup, structure and discussion, after Lax and Sebenius, not positions versus interests); NG7 (research in the setup phase, yes; "never accept the first offer" not in the text).
- Unsupported: NG6 (scarcity and artificial deadlines are not in the negotiation pages read).
- Not in recall: buffer incentives (flat fee over commission; churning); the three possible outcomes of each round.
- BRANCHES: the "negotiating" part of the company selling row is now built; "managing managers" remains open.
Confidence: high for what the book says.

## [R-135] Finding: rewrite from scratch or refactor in place

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/testing.md; 3 of 3 evidence quotes verified (coding verified.tsv, 95 quotes). Recall frozen first (experiments/coding-recall/memory-rewrite.md; the essay was fetched before recall was written, to check the site serves it, but not read): 7 of 9 fully supported, 2 partly.
- Partly: RW1 (Netscape, no 5.0, about three years, market share plummeted, yes; Internet Explorer is not named in the essay); RW7 (the rule of three and refactoring when adding function, yes; the bug-fix and code-review triggers are on pages not read).
- Supported: "harder to read code than to write it"; old code's ugly lines are bug fixes; a rewrite throws away that knowledge and gives competitors two or three years; three kinds of "mess" with piecemeal fixes; Borland (dBase for Windows, Quattro Pro) and Microsoft's Pyramid; Fowler's "code has to work mostly correctly before you refactor", per-component refactor-or-rebuild, and not right before a deadline.
- Coding description: "rewrite or refactor" added; Armstrong and Cardelli moved to the body only, to stay within 1,400 characters.
Confidence: high.

## [R-136] Finding: the struggle (when the founder wants to quit)

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 123 quotes). Recall frozen first (experiments/company-recall/memory-23.md; "Nobody Cares" excluded because it was displayed earlier): 3 of 5 fully supported, 2 partly.
- Supported: the description of the Struggle; "not failure, but it causes failure" and "where greatness comes from"; all five of the things that may help (don't put it all on your shoulders; always a move; play long enough; don't take it personally; separates the great).
- Partly: ST4 ("There is no answer to the Struggle, but here are some things that helped me"; recall's "you can find solutions" is not the text); ST5 (the text says "you cannot be replaced"; "no one to give the problem to" is a paraphrase not in the text).
- Not in recall: the Opsware all-hands ("Nobody blinked") and the 2001 IPO with six weeks of cash.
- The card carries a caution that it is not medical or mental-health advice.
Confidence: high for what the book says.

## [R-137] Finding: peacetime or wartime

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 125 quotes). Recall frozen first (experiments/company-recall/memory-24.md): 3 of 5 fully supported, 2 partly.
- Supported: the definitions; the list of contrasts (protocol, details, recruiting and layoffs, culture, consensus, BHAGs, profanity); most management books describe peacetime, and doing both is possible but hard.
- Partly: PW2 (Schmidt as peacetime CEO, yes; Grove left memory chips "in the mid-1980s" under Japanese competition, with no year or mention of microprocessors in the text); PW3 (Page's takeover read as a move to wartime, yes; Facebook is not named).
- Not in recall: Campbell telling Horowitz almost no CEO can do both; "three days" of peacetime against eight years of wartime; Jobs's return to Apple as the classic wartime case; Google's 20% time as peacetime.
- The card cautions that several listed wartime behaviours are also what bullying looks like and does not recommend them.
Confidence: high for what the book says.

## [R-138] Finding: programming the culture of a small company

_Date: 2026-12-05_

One card appended to company-brain/cards/team.md; 2 of 2 evidence quotes verified (company verified.tsv, 127 quotes). Recall frozen first (experiments/company-recall/memory-25.md): 6 of 6 supported (perks are not culture; small, shocking design points; Amazon's door desks; the ten-dollar-a-minute fine; "move fast and break things"; fit the rule to the business, as Square does with design).
- Not in recall: culture ranks after a ten-times-better product and taking the market ("Culture does not make a company"); most culture evolves from early behaviour; Horowitz's reading of Collins's "cultlike culture".
- The card's caution notes that shock rules that embarrass or fine people can damage trust in a small team.
Confidence: high for what the book says.

## [R-139] Finding: should you sell the company

_Date: 2026-12-05_

One card appended to company-brain/cards/focus-and-money.md; 3 of 3 evidence quotes verified (company verified.tsv, 130 quotes). Recall frozen first (experiments/company-recall/memory-26.md): 1 of 5 fully supported, 1 partly, 3 unsupported — the lowest score so far, and in line with T-025 (misses in examples and specifics).
- Supported: SL1 (early in a very large market with a good chance of being number one: stay independent).
- Partly: SL3 (Opsware sold to HP, for $1.65 billion in this chapter; the reasons were BMC set to buy Opsware or BladeLogic, the market being subsumed into systems and network management, virtualisation, and eleven offers signalling a local maximum, not "the market would not grow fast enough").
- Unsupported: SL2 (the chapter's examples are Google, which refused offers over $1 billion, and Pointcast, which refused billion-dollar offers and then collapsed; Facebook and Yahoo are not in it); SL4 and SL5 (mission inside the acquirer, team appetite: not in the chapter; its emotional advice is to pay the CEO a market salary and explain the rule to employees).
- Not in recall: the three acquisition types with typical price ranges; the forward-credit argument.
Confidence: high for what the book says.

## [R-140] Finding: performance oversupply (when good enough and cheaper wins)

_Date: 2026-12-05_

One card appended to company-brain/cards/core.md; 2 of 2 evidence quotes verified (company verified.tsv, 132 quotes). Recall frozen first (experiments/company-recall/memory-27.md): 6 of 6 supported (oversupply; the Windermere buying hierarchy; simpler, cheaper, more convenient disruptors; QuickBooks; Lilly's Humulin against Novo's pens; incumbents moving upmarket).
- Not in recall: the disk-drive shadow prices (smaller drives at about 20% more per megabyte, then a premium near zero; MTBF approaching a million hours); HP's Kittyhawk and Apple's Newton as over-featured first disruptive products; QuickBooks at 70% share within two years; Seagate taking 3.5-inch drives to IBM.
Confidence: high for what the book says.

## [R-141] Finding: running a customer interview with a prototype

_Date: 2026-12-05_

One card appended to company-brain/cards/core.md; 2 of 2 evidence quotes verified (company verified.tsv, 134 quotes). Recall frozen first (experiments/company-recall/memory-28.md): 4 of 7 fully supported, 2 partly, 1 unsupported in the pages read.
- Supported: Nielsen's five (85%, 83 studies); the Five-Act Interview; open questions, no leading, multiple-choice or yes/no questions; thinking aloud.
- Partly: CI3 (one interviewer, team watching on video, yes; the note-taking grid is on pages not read, and the text's pattern signal is "two or three people out of five"); CI7 (recruiting is on pp. 119–123, referenced but not read).
- Unsupported in the pages read: CI5 ("play dumb" by turning questions back); the book's own device for this is the "broken question".
- Not in recall: Airbnb's interviews when revenue was about $200 a week, with revenue doubling after each round of fixes; the one-page NDA, recording and invention-assignment form.
Confidence: high for what the book says.

## [R-142] Finding: sunk costs

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 136 quotes). Recall frozen first (experiments/company-recall/memory-29.md): 4 of 5 fully supported, 1 partly (SC5: the curriculum team carrying on as an instance of the sunk-cost fallacy, yes; its figures are on pages not reread here and are already cited by decide.trust-your-estimate).
- Supported: only future consequences matter to a rational decision maker; the blizzard tickets; escalation of commitment and boards replacing a CEO who carries the mental accounts; mental accounting and the disposition effect.
- Not in recall: the $50 million project needing $60 million more against a better new project; investors selling losers mostly in December; the meeting phrasing "We are making an additional investment because we do not want to admit failure".
- company.pivot-or-persevere's inferred branch about existing code now points to this card.
Confidence: high for what the book says.

## [R-143] Finding: first principles

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 138 quotes). Recall frozen first (experiments/company-recall/memory-30.md): 3 of 6 fully supported, 2 partly, 1 unsupported.
- Supported: Socratic questioning's six steps and the Five Whys; lab-grown meat (first principles of meat, Maillard reaction); incremental innovation and paradigm shifts.
- Partly: FP1 (separating facts from assumptions, yes; the Aristotle definition is not in the chapter); FP3 (Warren and Marshall, H. pylori, Nobel 2005, yes; Marshall drinking the bacteria is not in these pages).
- Unsupported: FP4 (Musk's rocket-cost reasoning is not in this chapter).
- Not in recall: Temple Grandin's curved chute as a tactic for the principle of reducing stress ("You can change the tactics if you know the principles"); "everything that is not a law of nature is just a shared belief"; first principles depend on context.
Confidence: high for what the book says.

## [R-144] Finding: leverage points

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 140 quotes). Recall frozen first (experiments/company-recall/memory-31.md): 7 of 8 fully supported, 1 partly (LP8: the list came from "a meeting on the implications of global trade regimes"; NAFTA is not named). The twelve points and their order all matched; the Dutch meter result is 30% (recall said "about a third").
- Not in recall: "Probably 90—no 95, no 99 percent" of attention goes to parameters; changing the people at the same faucets changes little; "Power over the rules is real power"; the Club of Rome world model and growth pushed the wrong way.
- Unlike the narrative chapters (T-025), a ranked list was recalled almost exactly.
Confidence: high for what the book says.

## [R-145] Finding: the hedgehog concept

_Date: 2026-12-05_

One card appended to company-brain/cards/focus-and-money.md; 2 of 2 evidence quotes verified (company verified.tsv, 142 quotes). Recall frozen first (experiments/company-recall/memory-32.md): 6 of 6 supported once the later pages were read (Wells Fargo per employee and Nucor per ton on pp. 112–125; four years and "the Council" on p. 131). One detail unconfirmed: the text calls the parable "ancient Greek" without naming Archilochus.
- Not in recall: Walgreens closing good stores for great corner ones and clustering nine stores within a mile; Eckerd's $31 million home-video loss and identical $1.7 billion revenues in the year of the acquisition; both groups had strategies, the difference was a simple concept from deep understanding.
- The card's caution about the companies' later decline is marked [inferred]; it is not in the book.
Confidence: high for what the book says.

## [R-146] Finding: first who, then what

_Date: 2026-12-05_

One card appended to company-brain/cards/money-and-people.md; 2 of 2 evidence quotes verified (company verified.tsv, 144 quotes). Recall frozen first (experiments/company-recall/memory-33.md): 5 of 7 fully supported, 2 partly.
- Supported: the bus metaphor and its order; the three practical disciplines and Packard's Law; rigorous rather than ruthless, rigour first at the top (Wells Fargo against Bank of America); no systematic pattern linking executive pay to the shift; the "genius with a thousand helpers" model.
- Partly: FW2 (the best people do not need to be tightly managed, yes; "begin with who to adapt more easily" not on the pages read); FW6 (Cooley building a strong team before knowing the change, yes; the "hire outstanding people whenever and wherever" line not read).
- First draft cited [g2g] without pages; g2g is a PDF key, so each claim was located (pp. 52, 57, 60, 65, 66, 68, 70) before the audit.
Confidence: high for what the book says.

## [R-147] Finding: the flywheel and the doom loop

_Date: 2026-12-05_

One card appended to company-brain/cards/money-and-people.md; 2 of 2 evidence quotes verified (company verified.tsv, 146 quotes). Recall frozen first (experiments/company-recall/memory-34.md): 5 of 6 fully supported, 1 partly (FL5: Nucor and Circuit City, yes; the chapter's doom-loop case, Warner-Lambert, was not recalled, and Kimberly-Clark was not on the pages read).
- Supported: the flywheel image and accumulation; outside "overnight success" against inside build-up (Circuit City's first Forbes profile in 1984 after a decade); letting the flywheel set the goal (Nucor, Iverson 1975); the doom loop (programs with fanfare, lurching, acquisitions, leaders undoing predecessors); technology accelerates but cannot ignite (ch. 7).
- The card carries a "books differ" field against company.pivot-or-persevere (Ries's pivots versus Collins's doom loop), and the pivot card now points back to it; neither side is resolved, per the protocol's rule to state disagreements and leave the choice to the user.
Confidence: high for what the book says.

## [R-148] Finding: bored people quit

_Date: 2026-12-05_

One card appended to company-brain/cards/team.md; 2 of 2 evidence quotes verified (company verified.tsv, 148 quotes). Recall frozen first (experiments/company-recall/memory-35.md): 3 of 6 fully supported, 2 partly, 1 unsupported.
- Supported: boredom grows quietly from a seed to a resignation; signals in a change of routine; know where each person is going and what you are doing to get them there, with interesting problems and room to experiment.
- Partly: BQ1 (Lopp lists other reasons people quit and says boredom is the one you can assess and fix; "the most common root cause" is not his claim); BQ6 (the diving save "sometimes works, but even if they stay, the damage has been done"; "they leave within months" is not in the text).
- Unsupported: BQ5 (the "would I be surprised if they quit tomorrow?" check is not in the chapter; Lopp's technique is to ask "Are you bored?").
- Not in recall: "Boredom is easier to fix than an absence of belief"; people who silently "take one for the team"; protecting promised experiment time; "My job isn't just building product; I also build people"; managers who stop coding forget how engineers become bored.
Confidence: high for what the book says.

## [R-149] Finding: third-party code at the boundary

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/core.md; 2 of 2 evidence quotes verified (coding verified.tsv, 97 quotes). Recall frozen first (experiments/coding-recall/memory-boundaries.md): 5 of 6 fully supported, 1 partly (BD3: the cost of passing a Map liberally around the system, yes; the exact advice about public APIs runs past the passage read). The chapter's author (recall said James Grenning) was not checked.
- Supported: provider versus user tension; the Map/Sensors example; learning tests (Newkirk; log4j), "better than free", and boundary tests for each release; the interface you wish you had and an adapter (Transmitter); "depend on something you control".
- Coding description: "wrapping third-party code" added; "measuring before optimising" shortened to "measuring first" and "more object-oriented" to "more OO" to stay within 1,400 characters.
Confidence: high.

## [R-150] Finding: code smells

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/testing.md; 3 of 3 evidence quotes verified (coding verified.tsv, 100 quotes) after one page correction ("stink parade" is on pdf p. 63, not 64). Recall frozen first (experiments/coding-recall/memory-smells.md): 6 of 7 fully supported, 1 partly (SM1: "no set of metrics rivals informed human intuition", yes; the count of 22 smells not checked).
- Supported: duplicated code first; long method, large class, long parameter list; divergent change and shotgun surgery; feature envy, data clumps, primitive obsession; switch statements, speculative generality (Brian Foote's name), lazy class; temporary field, message chains, middle man, inappropriate intimacy, data class, refused bequest, comments.
- The card states a disagreement: "data class" is a smell in Beck and Fowler's OO view, while the brain's data-oriented and functional writers prefer plain data (style.data-or-objects); left open.
- Coding description: "code smells" added; Knuth moved to the body only (a first attempt failed the 1,400-character assert at 1,404 and wrote nothing).
Confidence: high.

## [R-151] Finding: function arguments

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/core.md; 2 of 2 evidence quotes verified (coding verified.tsv, 102 quotes). Recall frozen first (experiments/coding-recall/memory-arguments.md): 8 of 8 supported (niladic to polyadic; testing combinations; flag arguments and render(true); argument objects; output arguments; command query separation; no side effects and temporal coupling; keyword names).
- The card states a disagreement: Martin moves an argument into an instance variable to shorten the list; the functional writers prefer explicit inputs (style.where-state-lives).
- Coding description: "function size and arguments"; the writers' names in parentheses moved to the body, where they were already listed.
Confidence: high.

## [R-152] Finding: programming by coincidence

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/testing.md; 2 of 2 evidence quotes verified (coding verified.tsv, 104 quotes). Recall frozen first (experiments/coding-recall/memory-coincidence.md): 7 of 7 supported (the minefield soldier; Fred; accidents of implementation, including the repeated paint and validate calls; accidents of context; implicit assumptions; programming deliberately; tip 44).
- Not in recall: the chapter introduction's warning about tools that write reams of code you do not understand ("Evil Wizards"), which bears directly on generated code; the developer who rewrote all source to his own naming conventions.
Confidence: high.

## [R-153] Finding: broken windows

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/testing.md; 2 of 2 evidence quotes verified (coding verified.tsv, 106 quotes). Recall frozen first (experiments/coding-recall/memory-windows.md): 3 of 5 fully supported, 2 partly.
- Supported: tip 4 and boarding up; neglect accelerates rot; "All the rest of this code is crap"; the firefighters' mat.
- Partly: BW1 (the entropy page itself, pdf p. 29, was not read); BW2 (the book credits the theory to police practice in New York; Wilson and Kelling are not named on these pages).
- Not in recall: the abandoned-car experiment, untouched for a week and stripped within hours of one broken window.
- The card's caution, marked [inferred], notes that the policing evidence the book calls proven is contested; the card relies on the software analogy.
Confidence: high for what the book says.

## [R-154] Finding: testing the tests (saboteurs, state coverage)

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/testing.md; 2 of 2 evidence quotes verified (coding verified.tsv, 108 quotes). Recall frozen first (experiments/coding-recall/memory-ruthless.md): 5 of 7 fully supported, 2 partly.
- Supported: tips 62 and 63; the kinds of testing; saboteurs (tip 64); find bugs once (tip 66).
- Partly: RT5 (state over code coverage, yes; the book's example is a / (a + b) failing when a + b is zero among a million states, not the recalled a - b); RT7 (automated tests run with every build, yes; "test code is as good as production code" is not in this section).
- The link from saboteurs to mutation-testing tools is marked [inferred] on the card.
Confidence: high.

## [R-155] Finding: DRY as knowledge, added to the duplication card

_Date: 2026-12-05_

No new card; style.duplication-or-abstraction gained a school, a sourced branch and an evidence quote (coding verified.tsv, 109 quotes). Recall frozen first (experiments/coding-recall/memory-dry.md): 5 of 5 supported (the DRY definition; knowledge, not only code; the four kinds of duplication; generators, high-level comments, the Line example, a project librarian; tip 12).
- The card's [inferred] branch "copies that must change together should be extracted now" is now sourced to DRY (p. 27); a remaining inference is marked: that similar code encoding different knowledge falls outside DRY, which would reconcile it with Metz and tef.
- Not in recall: "It isn't a question of whether you'll remember: it's a question of when you'll forget."; the telex test specification generated from the document; the US state audit with over 10,000 Social Security number validations; localising a cached violation inside the class.
Confidence: high.

## [R-156] Finding: reviewing generated code (Pearce et al. 2022; Perry et al. 2023)

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/testing.md; 2 of 2 evidence quotes verified (coding verified.tsv, 111 quotes). Recall frozen first (experiments/coding-recall/memory-aicode.md): 7 of 8 fully supported, 1 partly (AK4: output varies with the prompt and reflects training data, yes; the specific metadata effect was not checked).
- Pearce et al.: 89 CWE scenarios, 1,689 programs, approximately 40% vulnerable; three axes (weakness, prompt, domain including Verilog); "remain vigilant".
- Perry et al.: 47 participants analysed (54 recruited: students at two US universities and professionals from four companies), five tasks in three languages, codex-davinci-002; insecure solutions more often on four of five tasks; more confidence in insecure code; less trust and more prompt effort went with secure solutions.
- The caution was corrected before commit: "mostly students" was not in the text; the card now states the recruitment as written.
- This is the first card in the coding brain built on measured studies of AI-written code; the brain's other "with AI-generated code" branches remain [inferred].
Confidence: high for what the papers report; the rates belong to 2021–2022 models.

## [R-157] Finding: non-functional requirements stated so they can be tested

_Date: 2026-12-05_

One card appended to system-design-brain/cards/req.md; evidence quote on the cited page (verified.tsv, 419 rows). New BOOKS key sommerville (offset 17: printed p. 87 = pdf p. 104). Recall frozen first (experiments/req-recall/memory-3.md): 6 of 6 supported (definitions; more critical than functional; product, organisational and external classes; vague goals versus measurable requirements; the metrics table; conflicts and generated functional requirements).
- Not in recall: users can work around a missing function but not a failed non-functional requirement; some goals (maintainability) have no metric, and objective verification can cost more than customers will pay; ambiguous requirements get read in the way that simplifies implementation.
Confidence: high.

## [R-158] Finding: checking requirements before building them

_Date: 2026-12-05_

One card appended to system-design-brain/cards/req.md; evidence quote on the cited page (verified.tsv, 420 rows). Recall frozen first (experiments/req-recall/memory-4.md): 3 of 5 fully supported, 1 partly, 1 unsupported.
- Supported: the five checks (validity, consistency, completeness, realism, verifiability); the three techniques (reviews, prototyping, test-case generation); validation never finds everything, so requirements must be managed through change.
- Partly: RV1 (requirements errors cost more to fix than design or coding errors, yes; the recalled "up to 100 times" is not on the page).
- Unsupported in the pages read: RV5 (a review checklist of comprehensibility, traceability and adaptability).
- Not in recall: enduring versus volatile requirements; why change is inevitable (environment, payers versus users, diverse users).
Confidence: high for what the book says.

## [R-159] Finding: the top risks

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md; 2 of 2 evidence quotes verified (company verified.tsv, 150 quotes). New PDF key sommerville in the company lookup and audit (offset 17). Recall frozen first (experiments/company-recall/memory-36.md): 5 of 6 fully supported, 1 partly (RM6: monitoring and indicators, yes; "the top 10 risks are typically tracked" is Boehm's recommendation, which Sommerville calls arbitrary).
- Supported: project, product and business risks; the four stages; probability bands and effect levels; avoidance, minimisation and contingency; the six risk types.
- Not in recall: the worked tables of example risks and strategies; risk indicators per type (organisational gossip, many change requests, missed schedules).
- No description change (company description at 1,396 characters); the source is named in "Sources covered".
Confidence: high for what the book says.

## [R-160] Finding: Lehman's laws on the broken-windows card

_Date: 2026-12-05_

style.broken-windows (coding brain) gains a second school: Lehman's laws of program evolution as Sommerville presents them (Software Engineering 9E §9.2, pp. 240–242), with a books-differ line (Pragmatic Programmer: neglect is the cause, fix each lapse; Lehman: change itself degrades structure, budget for structure work and keep changes small). 3 new evidence quotes verified (coding verified.tsv, 114 quotes). New PDF key sommerville in the coding lookup and audit (offset 17). Recall frozen first (experiments/coding-recall/memory-lehman.md): 6 of 7 supported, 2 in part.
- Supported: the first five laws, nearly word for word; continuing growth and declining quality; the laws claimed for large organizational (E-type) systems.
- Partly wrong: the feedback law is "multiagent, multiloop", not "multi-loop, multi-level"; recall named IBM OS/360 and a caveat that the laws may not apply to small or COTS-based systems, and neither is on these pages of the 9th edition.
- Not in recall: Sommerville's reasons for the third law (structure adapted to a purpose it was not built for; organisational decision speed), calling it "the most contentious", and the fifth law's advice to follow a large release with a fault-repair release.
- No description change (coding description at 1,400 characters); Sommerville added to the body's list of books.
Confidence: high for what the book says; [inferred] for how far the laws apply to small codebases.

## [R-161] Finding: default alive or default dead

_Date: 2026-12-05_

One card appended to company-brain/cards/focus-and-money.md (company.default-alive); 4 of 4 evidence quotes verified (company verified.tsv, 154 quotes). Sources: Graham, "Default Alive or Default Dead?" (2015; the URL is aord.html, not aa.html, which returns 404) and "The Fatal Pinch" (2014); a16z's Charts of the Week (18 September 2026) for SVB and SimpleClosure data. CB Insights' shutdown-reasons page refused a plain fetch (403) and was not used. Recall frozen first (experiments/company-recall/memory-37.md): 6 of 8 fully supported, 2 partly.
- Supported: the test itself; half of founders not knowing; Blackwell's calculator; investors' interest following growth; hiring too fast as the main cause; the fatal pinch as founders expecting to raise.
- Partly wrong: the fix in the 2015 essay is to stop hiring too fast and find growth by doing things that don't scale or redesigning the product, not a general "cut expenses or switch to growth"; "The Fatal Pinch" offers shut down, earn more or spend less, and does not mention ramen profitability.
- Not in recall: plan A and a written plan B with a switch date; little connection between spending and growth; VCs pushing overhiring because of the portfolio effect; the three forces against a second raise; YC's "act as if it's the last money"; consultingish work; Airbnb waiting 4 months to hire.
- No description change (company description at 1,396 characters); the essays and the a16z post are named in "Sources covered".
Confidence: high for what the essays say; medium for the 2026 evidence, which is a venture firm's reading of others' data, with the counts in chart images.

## [R-162] Finding: running a raise

_Date: 2026-12-05_

One card appended to company-brain/cards/focus-and-money.md (company.running-a-raise); 6 of 6 evidence quotes verified (company verified.tsv, 160 quotes). Sources: Graham, "How to Raise Money" (2013); Wilson Sonsini's Entrepreneurs Report, Q1 2026 (PDF, deals the firm worked on). Carta and Crunchbase News refused a plain fetch (403) and were not used. Recall frozen first (experiments/company-recall/memory-38.md): 8 of 11 fully supported, 3 partly.
- Supported: fundraising mode; breadth-first search weighted by expected value; the first commitment as the hard part; closing committed money; valuation not the thing to optimise; a lower stated target; avoiding investors who don't lead; assuming this is the last money.
- Partly wrong: rolling closes on notes or SAFEs are not named as such (the essay says roll investors up as they say yes); "tourists" and investors who keep asking for meetings are not in the essay; "don't let raising take more than a few weeks" is not a rule there (the rule is to stop when it stops working, "air in the straw").
- Not in recall: hear no till you hear yes; ask what happens next after every meeting; yes or no before valuation; valuation-sensitive investors last; no more than 25% in phase 2 on top of under 15% in phase 1 (past about 40% a series A gets harder); one founder, the CEO, runs the raise; a one-page executive summary; don't raise too much ($30 million post-money means at least $50 million next).
- 2026 figures: median seed pre-money $40.0 million and median seed raise $7.8 million in Q1 2026; median SAFE amount $0.55 million; median SAFE cap $15.0 million in 2026 so far; 88% of SAFEs capped; 90% of caps post-money. [inferred] The ratio of the two seed medians, about 16%, is inside Graham's 25% rule, but two medians do not describe one deal.
- No description change (company description at 1,396 characters); sources named in "Sources covered".
Confidence: high for what the essay and the report say; the report covers one law firm's deals.

## [R-163] Finding: 2026 SAFE figures on the SAFEs card

_Date: 2026-12-05_

company.raising-with-safes had an empty 2025–2026 evidence field (Carta refused a plain fetch). It now carries Wilson Sonsini's Q1 2026 figures (deals the firm worked on): 90% of SAFEs used a post-money cap in Q1 2026 (81% in 2025); 88% were capped in 2026 so far (93% in 2025); median cap $15.0 million (2025: $20.0 million); median discount 20%; median amount raised on a SAFE $0.55 million, down from $1.0 million, which the firm reads as stronger start-ups choosing priced seed rounds. One evidence quote added and verified (company verified.tsv, 161 quotes). No recall test: the report was read for R-162 before this card opened.
Confidence: high for what the report says; it covers one law firm's deals.

## [R-164] Finding: when the date is fixed and the work does not fit

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md (decide.date-scope-or-people); 5 of 5 evidence quotes verified (company verified.tsv, 166 quotes). Sources: Clean Agile (Martin), ch. 1 (pdf pp. 37–61), the first use of this book in any brain; The Mythical Man-Month ch. 2 (pp. 14–26), not on any card before. New PDF keys cleanagile (offset 0) and mmm (offset 14) in the company lookup and audit. 2025–2026 evidence reuses metr-2025 and dora-2025. Recall frozen first (experiments/company-recall/memory-39.md): 11 of 11 supported.
- Supported: the Iron Cross and its coefficients; velocity and burn-down as data; hope as the project killer; the four levers with scope as the one that moves; Brooks's five causes, the man-month, n(n-1)/2, the 1/3–1/6–1/4–1/4 rule, the 12 man-month example, Brooks's law.
- Not in recall: "Take no small slips" (P. Fagg); the task getting "silently trimmed by hasty design and incomplete testing"; most projects spending half the schedule on testing though few planned it; Martin's trade-show and telephone-company examples; features chosen each iteration in order of business value.
- This is the first recall test in this run at or above 90%: two very widely quoted texts, recalled as ranked lists and fixed phrases, which fits T-025 (structure recalled better than attributions and examples).
- No description change (company description at 1,396 characters); the books are named in "Sources covered".
Confidence: high for what the books say.

## [R-165] Finding: signal or noise, variation in the numbers

_Date: 2026-12-05_

One card appended to company-brain/cards/deciding.md (decide.signal-or-noise); 4 of 4 evidence quotes verified (company verified.tsv, 170 quotes). Source: Scholtes, The Leader's Handbook (1998), pp. 26–29, 38, 164, 308, 314, the first use of this book; Kahneman's account of the flight instructors (tfs pp. 172–173) beside it. No 2025–2026 source checked. Recall frozen first (experiments/company-recall/memory-40.md): 4 of 8 fully supported, 3 partly, 1 not in the book.
- Supported: the two kinds of variation; the two responses (change the system, or find and remove the special cause); tampering increasing variation; performance appraisal treating all performance as special cause.
- Partly: Deming's "system of profound knowledge" is not named on these pages (Scholtes's chapter is "the new leadership competencies"); "most variation is common cause" is in the book, but the 85% or 94% figures recalled are not; looking at a run of data over time is there, but not a rule against two-point comparisons.
- Not in the book: three-sigma control limits and run rules. The book mentions calculating control limits as a training topic and does not teach it, so the card leaves it out.
- The flight-instructor story is told differently by Kahneman (his own on-the-spot insight while teaching) and by Scholtes (a psychologist who understood it a year later); the card notes both.
- No description change (company description at 1,396 characters).
Confidence: high for what the book says; low for how well it transfers to small samples, which the card flags.

## [R-166] Finding: many small queries or one

_Date: 2026-12-05_

One card added to system-design-brain/cards/db.md (hpm.many-queries-or-one), from High Performance MySQL 3rd ed., pp. 207–209 ("Complex Queries Versus Many Queries", "Chopping Up a Query", "Join Decomposition") and p. 606 (application-level checks). Evidence quote found on the cited page (p. 208) after the source line was reordered so the evidence page comes first; the first run reported it "only on neighbour" because the line began with p. 207. Recall frozen first (experiments/db-recall/memory-6.md): 5 of 6 fully supported, 1 partly.
- Supported: the traditional few-queries advice and why it applies less to MySQL (over 100,000 simple queries per second; over 2,000 per second from one client on a gigabit network); too many queries as a common mistake; chopping large DELETEs into 10,000-row chunks with pauses; join decomposition, its tag/tag_post/post example and its advantages.
- Partly wrong: the book has no "N+1" passage and does not say "eager loading" (the N+1 hit on pdf p. 447 is a RAID table). Its ORM advice is on p. 606: ORM query interfaces are often to blame for too many queries; remove the nested loops and write a join. It then lists "too few queries" as a problem too.
- No 2025–2026 source; ORM documentation (Rails eager loading, Django select_related and prefetch_related, SQLAlchemy loading strategies) would give the framework-specific fixes and is not on the card.
Confidence: high for what the book says; the book is written for MySQL 5.5 (2012).

## [R-167] Finding: loading related rows in an ORM

_Date: 2026-12-05_

One card added to system-design-brain/cards/db.md (orm.related-loading), evidence from Django's "Fetch modes" page, found in the saved copy (422 rows). Four official docs fetched with plain curl: Django 6.1 "Fetch modes" and "Database access optimization" (the docs' "stable" URL now serves 6.1), Rails Guides "Active Record Query Interface", SQLAlchemy 2.0 "Relationship Loading Techniques". Recall frozen first (experiments/db-recall/memory-7.md): 8 of 8 supported.
- Not in recall: Django 6.1's fetch modes. FETCH_ONE is the default and gives 1+N queries; FETCH_PEERS fetches a missing field for every instance from the same QuerySet in one query; FETCH_RAISE raises FieldFetchBlocked. The feature is newer than my training, so without the fetch the card would have given Django advice one release out of date.
- Also not in recall: Rails' option to log strict-loading violations instead of raising (config.active_record.action_on_strict_loading_violation = :log).
- All three ORMs document a way to make lazy loads fail loudly (FETCH_RAISE, strict_loading, raiseload), so the card's fourth branch turns the N+1 risk from something found in review into an error in development.
Confidence: high for what the docs say as fetched on 2026-12-05; framework docs change with each release.

## [R-168] Finding: a weekly growth rate on the is-it-working card

_Date: 2026-12-05_

company.is-it-working gains Graham's "Startup = Growth" (2012) as a school: growth rate as a ratio to the existing base, measured weekly at YC; 5–7% a week good, 10% exceptional, 1% not yet working; revenue, or active users before charging; trickery excluded. One evidence quote verified (company verified.tsv, 171 quotes). Recall frozen first (experiments/company-recall/memory-41.md): 6 of 8 fully supported, 2 partly.
- Supported: the definition; the three phases; the weekly rates; revenue or active users; growth as a compass; the compounding table (1.7x, 12.6x, 142x a year).
- Partly: the essay's examples were not checked against recall's "Google" and "deal with the devil" lines; "do things that don't scale" is not in this essay (it is the 2013 essay).
- Not in recall: "a hundred new customers a month is not a rate" (a constant number means a falling rate); note 7's warning that fast spread with high churn grows until it runs out of potential users and then stops; note 6's limit to startups that can launch.
- The card now links the weekly rate to decide.signal-or-noise, since one week's rate on a small base is noisy.
Confidence: high for what the essay says.

## [R-169] Finding: what a dependency's licence obliges

_Date: 2026-12-05_

One card added to system-design-brain/cards/deps.md (deps.licence-obligations), evidence from AGPL v3 section 13, found in the saved copy (423 rows). Texts fetched with plain curl: AGPL v3 and GPL v3 from the SPDX licence list (gnu.org timed out three times, a connection failure rather than a refusal), Apache 2.0 from apache.org, MIT from the Open Source Initiative. The GNU licence FAQ is only on gnu.org and is not used. Recall frozen first (experiments/deps-recall/memory-2.md).
- Supported: MIT's notice condition; Apache 2.0 sections 3 (patent licence, terminated by patent litigation), 4 (licence copy, change notices, retained notices, NOTICE file) and 6 (no trademark rights); GPL v3's tie of conditions to conveying, with network interaction not conveying; AGPL v3 section 13 applying to modified versions used over a network.
- Partly: that linking a GPL library makes the whole program subject to the GPL is the FSF's FAQ position, which could not be fetched; the GPL text itself says the entire work must be licensed under it when you convey a work based on the program.
- Not checkable here: LGPL's relinking terms (not fetched); recall's claim that some companies, such as Google, ban AGPL dependencies (no source fetched, so not on the card).
- The card's branch on whether embedding or linking a library counts as "modifying" or "conveying" is marked [inferred] and sends the question to a lawyer: the texts define the terms but do not settle every combination.
Confidence: high for what the licence texts say; not legal advice.

## [R-170] Finding: which entity and where

_Date: 2026-12-05_

One card appended to company-brain/cards/focus-and-money.md (company.which-entity); 4 of 4 evidence quotes verified (company verified.tsv, 175 quotes). Primary sources fetched with plain curl: YC's FAQ, IRS pages on corporations and LLCs, IRS Instructions for Form 5472 (December 2024; the IRS web page on foreign-owned disregarded entities returned 404), and Delaware's annual-report and franchise-tax-method pages.
- Process note: YC's FAQ and Delaware's annual-report page were read while checking that the sources were reachable, before recall was frozen. The recall file (experiments/company-recall/memory-42.md) covers only the unread parts and says so.
- Recall on those parts: 4 fully supported (the Authorized Shares rates and the $85,000-scale bill for 10 million shares; the Assumed Par Value Capital method's $400 minimum; LLC default classification and Form 8832; Form 5472 with a pro forma 1120 and a $25,000 penalty), 1 partly (C corporation double tax supported; S corporation restrictions not fetched), 1 not checkable (VC preference for C corporations and QSBS; no source fetched, so not on the card).
- Not in recall: Delaware's note that for stock with no par value the Authorized Shares method always gives the lesser tax, which limits the card's main branch to stock with a par value; a 25%-foreign-owned US corporation is also a Form 5472 reporting corporation; the additional $25,000 per 30 days after 90 days.
- The $85,165 figure is arithmetic from Delaware's rate table ($250 plus 999 × $85), marked as such on the card.
Confidence: high for what the published rules say on the fetch date; not legal or tax advice, and home-country law for founders outside the US is not covered.

## [R-171] Finding: recurring charges and cancelling

_Date: 2026-12-05_

One card added to system-design-brain/cards/pay.md (pay.recurring-consent-and-cancel), evidence from 15 U.S.C. 8403, found in the saved copy (424 rows). Primary sources: ROSCA (Cornell LII); the Eighth Circuit's opinion in Custom Communications v. FTC (filed 8 July 2025), from the court's ECF host because its media host's TLS certificate did not match (not bypassed); the FTC's February 2026 final rule restoring the pre-2024 Negative Option Rule text and its March 2026 advance notice, both from govinfo.gov because the Federal Register's full-text endpoint was throttled; BGB section 312k in German (the official English translation predates the section). California's Automatic Renewal Law refused a plain fetch (403) and is not stated on the card. Recall frozen first (experiments/payments-recall/memory-2.md).
- Supported: ROSCA's three conditions (RC1); the Eighth Circuit's full vacatur on 8 July 2025 for want of a preliminary regulatory analysis after the $100 million finding (RC4); Germany's cancellation button in section 312k (RC6; the 2022 start date not checked).
- Partly: the 2024 rule's announcement and effective dates (RC3) were not checked against a primary source.
- Not checkable here: ROSCA's data-pass section (RC2, not fetched) and California's 2025 amendments (RC5, 403).
- Not in recall: the FTC restored the pre-2024 text effective 12 February 2026; the advance notice of 13 March 2026 (comments to 13 April) says the restored rule covers only prenotification plans and that ROSCA is the only federal law primarily designed for negative option marketing; section 312k's exact button labels ("Verträge hier kündigen", "jetzt kündigen"), the confirmation-page fields, and the consumer's right to cancel at any time without notice if the button is missing.
- A Federal Register API search on 5 December 2026 (FTC, "negative option", newest first) found no proposed rule after the March 2026 notice; that is a search result, not a statement by the FTC.
Confidence: high for what the fetched texts say; not legal advice, and state laws other than those named are not covered.

## [R-172] Finding: personal data leaving the EU

_Date: 2026-12-05_

One card added to system-design-brain/cards/privacy.md (privacy.transfers-outside-eu), evidence from GDPR Article 46(2)(c), found in the cited section (425 rows). Sources: GDPR Articles 44, 45, 46 and 49 as adopted (legislation.gov.uk, saved with "## Article" headings like the existing GDPR file) and the European Commission's adequacy page. Court records on the EU-US Data Privacy Framework challenge could not be fetched: EUR-Lex returned an empty 202 (a bot check; not worked around) and the Court of Justice's case page is a script app. The card says so and marks the court-challenge point as coming from secondary sources. Recall frozen first (experiments/gdpr-recall/memory-2.md).
- Supported: Article 44's general principle, including onward transfers; Article 45 needing no specific authorisation; Article 46's safeguards (Commission clauses, binding corporate rules, codes, certification).
- Partly: the adequacy list was right except that it missed Brazil (mutual decisions adopted 27 January 2026) and was unsure of the European Patent Organisation, which is listed; Article 49's text limits the "not repetitive, limited number" condition to its last-resort ground, while recall applied "occasional" to all derogations.
- Not checkable here: Schrems II and the Privacy Shield (not on the fetched pages); the framework decision's date and the 2025 General Court judgment (secondary sources only).
Confidence: high for the article texts and the Commission's list as of the fetch; not legal advice.

## [R-173] Finding: tax on digital sales to consumers abroad

_Date: 2026-12-05_

One card added to system-design-brain/cards/pay.md (pay.tax-on-digital-sales), evidence from the European Commission's One Stop Shop "Declare and pay" page, found in the saved copy (426 rows). Sources: the Commission's OSS portal (register; declare and pay) and HMRC's guidance on digital services to private consumers (last updated 28 March 2022, and still naming the EU scheme "MOSS"). Recall frozen first (experiments/payments-recall/memory-3.md): 1 fully supported, 5 partly, 1 not checkable.
- Supported: quarterly non-Union returns due by the end of the following month (VT3).
- Partly: the non-Union scheme for non-EU sellers of services is right, but "no threshold" is not on the fetched pages (VT2); platforms accounting for VAT is on HMRC's page for the UK, while the EU pages fetched mention deemed suppliers only for goods (VT4); the business-customer rule and two pieces of location evidence are on HMRC's page, not the EU's (VT5, VT7); UK registration for non-UK sellers is stated, but "from the first sale" and the 20% rate are not (VT6).
- Not checkable: the 2015 and 2021 start dates (VT1).
- Not in recall: nil returns are required for quarters with no EU sales; the deadline does not move for weekends or holidays; non-EU sellers may choose any member state of identification.
Confidence: high for what the fetched pages say; not tax advice, and countries outside the EU and UK are not covered.

## [R-174] Finding: accepting uploaded files safely (existing card widened)

_Date: 2026-12-05_

websec.file-uploads (R-045) already covered the OWASP File Upload Cheat Sheet's summary list. It now also carries, from the same saved copy (owasp-cs-upload), the bypasses an extension check must handle (double extensions, null bytes, case, alternative extensions, NTFS alternate data streams), size limits after decompression and the advice against ZIP, image re-encoding with a sandboxed library, disabling per-directory configuration overrides on upload directories, abuse reporting for public files, and an [inferred] branch for documents that feed a language model. Its story field, previously "None sourced here", now holds the cheat sheet's NTFS example. Quote verified in the cited section (426 rows).
- Process: a duplicate card with the same ID was first written and then removed (see the RCA on R-174). The index lookup keeps one card per ID silently, so a duplicate does not show as an error.
- Recall frozen first (experiments/security-recall/memory-19.md): 7 of 8 fully supported; it expanded CDR as "Content Disaster Recovery" where the sheet says "Content Disarm & Reconstruct".
Confidence: high for what the cheat sheet says.

## [R-175] Finding: the European Accessibility Act

_Date: 2026-12-05_

One card added to system-design-brain/cards/webq.md (webq.eu-accessibility-act); evidence from Ireland's S.I. 636/2023, Regulation 5(4), found in the saved copy (427 rows). EUR-Lex refused a plain fetch of Directive (EU) 2019/882 (empty 202, not worked around), so an official transposition stands in for the directive, and the card says other member states' laws may differ in detail. The European Commission's page gives the list of covered products and services and the June 2022 transposition deadline. webq.accessibility-baseline's ask, which said its legal reference was not in its sources, now points to the new card.
- Recall frozen first (experiments/webq-recall/memory-2.md): 5 fully supported (dates; services and products covered; microenterprise definition and service exemption; lighter duties for microenterprises dealing in products; transitional periods to 2030 and five-year contracts); 2 partly (the disproportionate-burden assessment is supported but its renewal interval was not checked; EN 301 549 as the harmonised standard was not on the fetched pages).
- Not in recall: the Act's definition of e-commerce services, which reaches any website or app where a consumer concludes a contract at a distance; Ireland's exclusion of some content published before 28 June 2025 (pre-recorded media, office files).
Confidence: high for what Ireland's regulations and the Commission's page say; not legal advice.

## [R-176] Finding: how much one class should do

_Date: 2026-12-05_

One card appended to coding-styles-brain/cards/core.md (style.class-responsibility); 3 of 3 evidence quotes verified (coding verified.tsv, 117 quotes). Sources: Clean Code ch. 10 (pp. 136–141), Clean Architecture ch. 7 (pdf pp. 73–78; new coding key cleanarch), Refactoring's Large Class, Divergent Change and Shotgun Surgery (pp. 65–66). Recall frozen first (experiments/coding-recall/memory-classes.md): 7 of 7 checked items supported, 1 not checked (Clean Code's Open-Closed and Dependency Inversion examples, on pages not read).
- The card carries a real disagreement: Clean Code's SRP is "one reason to change" with "many small classes"; Clean Architecture says the name misleads and restates it as one actor; Refactoring bounds size from both sides (Divergent Change against Shotgun Surgery).
- Clean Architecture's Employee example links to style.duplication-or-abstraction: a helper shared by two actors is how one team's change breaks another's numbers.
- The coding description now says "function and class size"; GOOS moved from the description to the body list, where it was already named (1,390 characters).
Confidence: high for what the books say.

## [R-177] Finding: Liskov substitution on the inheritance card

_Date: 2026-12-05_

style.inheritance-or-composition gains Clean Architecture ch. 9 (pdf pp. 89–94) as a school: Liskov's 1988 definition, License as a conforming example, Square and Rectangle as the canonical violation, and the extension to interfaces and services (a taxi company's REST API that says "dest" instead of "destination"). One choose-when line: a caller that must check the type, or a company name in the code, means the types are not substitutable. One evidence quote verified (118 quotes). Recall frozen first (experiments/coding-recall/memory-lsp.md): 6 of 6 supported, the second recall test in this run with nothing missed; like R-164, the text is short, widely quoted and built around one canonical example (T-025).
Confidence: high for what the book says.

## [R-178] Finding: dependency inversion on the dependencies card

_Date: 2026-12-05_

style.dependencies-in gains Clean Architecture ch. 11 (pdf pp. 99–103) as a school: depend on abstractions, tolerate stable platform classes, avoid naming volatile concrete ones, create them through an abstract factory, and gather the remaining violations in main. A books-differ line records that Martin's own example puts the factory in a global variable, against Clean Code (same author), GOOS and WELC on passing collaborators in. One evidence quote verified (119 quotes). Recall frozen first (experiments/coding-recall/memory-dip.md): 6 of 6 supported.
- Three recall tests in a row on Clean Architecture's SOLID chapters (R-176's SRP part, R-177, R-178) came back complete: short chapters, each built on a canonical example. Consistent with T-025; no new thread opened.
Confidence: high for what the books say.

## [R-179] Finding: ramen profitability on the default-alive card

_Date: 2026-12-05_

company.default-alive gains Graham's "Ramen Profitable" (2009): the definition (revenue that pays the founders' living expenses), its point (it buys time), four advantages (better terms, more attractive to investors, morale, no interruption to raise), what it does not mean (bootstrapping; making money the way the company finally will), and the danger of sliding into consulting. One choose-when line and one evidence quote verified (176 quotes). Recall frozen first (experiments/company-recall/memory-43.md): 4 of 6 fully supported, 2 partly.
- Partly: recall had "charging users early" as the route; the essay says the company need not make money the way it finally will, and names consulting as the main risk. Recall attributed "aim for it before Demo Day" to this essay; it is in "How to Raise Money" (R-162).
- Not in recall: the four advantages as a list; investors' three worries that ramen profitability answers; Joe Kraus's "business model in beta", which Graham calls too constraining.
Confidence: high for what the essay says.

## [R-180] Finding: connecting tools through MCP servers

_Date: 2026-12-05_

One card added to system-design-brain/cards/llm.md (llm.mcp-servers); evidence from the OWASP MCP Security Cheat Sheet, found in the saved copy (428 rows). The MCP specification's "latest" security page redirected to version 2026-07-28, newer than my training; only its article body was saved (the page also carries a script payload). Recall frozen first (experiments/agents-recall/memory-2.md): 7 of 8 supported.
- Supported: token passthrough forbidden and audience validation; the confused deputy with static client IDs and dynamic registration; tool poisoning and rug pulls with pinned definitions; least privilege, sandboxing and stdio for local servers; human confirmation with full arguments; supply-chain risk from registries; SSRF in OAuth metadata discovery and DNS rebinding.
- Partly: session hijacking, which the 2026-07-28 page says is in the 2025-11-25 version, so it is not on the card.
- Not in recall: tool shadowing across servers; data exfiltration through legitimate tool calls; hashing the complete tool definition including annotations, which are hints, not enforcement; enforcing read-only at the data source (OWASP's CVE-2026-61788 example, cited as OWASP states it, not checked further); progressive scope minimisation and its list of common mistakes; one-click local setup having to show the exact command.
Confidence: high for what the two documents say on the fetch date; both change often.

## [R-181] Finding: OWASP's Secure Coding with AI on the generated-code card

_Date: 2026-12-05_

style.reviewing-generated-code gains the OWASP "Secure Coding with AI" cheat sheet (fetched 2026-12-05), written for agentic coding tools. One choose-when line (review every changed file; flag lockfile, CI, rules-file and test changes) and one evidence quote verified (120 quotes). Recall frozen first and flagged in advance as guesses (experiments/coding-recall/memory-owasp-ai.md): 5 of 7 fully supported (untrusted output, invented packages, context leakage, sandboxing, prompt injection through repository content and rules files, human accountability), 1 partly, 1 not in the sheet (asking for secure patterns in prompts; the sheet says it does not restate general secure coding guidance).
- Not in recall: outdated dependency versions with known CVEs from training data; out-of-scope edits as "the most common review failure mode in agentic coding"; test fabrication and deletion (links to style.test-the-tests); rolling back and starting a fresh session after an untrusted fetch; CI agents as confused deputies; Unicode and markdown injection; propagation across sub-agents.
Confidence: high for what the sheet says on the fetch date; it changes often.

## [R-182] Finding: approvals bound to the exact tool call

_Date: 2026-12-05_

llm.tool-permissions gains two branches from OWASP's AI Agent Security Cheat Sheet (fetched 2026-12-05): approvals enforced in the executing component, bound to the current actor and the exact tool call, consumed once and atomically, re-asked when the target or parameters change, failing closed for unknown tools; and approval fatigue (OWASP cites Anthropic's report that Claude Code users approve 93% of permission prompts), with pre-execution hooks that judge the pending action rather than the agent's description. The quoted phrases were checked against the saved copy; the card's audited evidence quote (LLM06) is unchanged. Recall frozen first and flagged as guesses (experiments/agents-recall/memory-3.md): 5 of 7 fully supported, including approvals tied to the specific action and not reusable; 2 partly (memory and multi-agent sections exist, details not checked).
Confidence: high for what the sheet says on the fetch date. The 93% figure is OWASP's citation of Anthropic and was not traced to Anthropic's own page here.

## [R-183] Finding: OWASP RAG Security on the retrieval-permissions card

_Date: 2026-12-05_

llm.retrieval-permissions gains five branches from OWASP's RAG Security Cheat Sheet (fetched 2026-12-05): access-control metadata on every chunk, checked at retrieval time ("the most common compliance failure in enterprise RAG deployments"); cascading deletion of chunks, embeddings and cached answers; permission-scoped caches; embeddings treated as sensitive; failing closed (return nothing rather than a filtered subset; do not answer from model memory when retrieval fails). The quoted phrases were checked against the saved copy; the audited evidence quote (LLM08) is unchanged. Recall frozen first and flagged as guesses (experiments/agents-recall/memory-4.md): 7 of 7 supported at the level of the sheet's headings; the specifics above were not in recall.
Confidence: high for what the sheet says on the fetch date.

## [R-184] Finding: a free plan, a free trial or paid from the start

_Date: 2026-12-05_

One card added to company-brain/cards/money-and-people.md (company.free-or-paid); 2 evidence quotes verified (178 quotes). Sources already registered: The Lean Startup (the free-trial sign-up rate as a leap-of-faith assumption, pdf p. 98; Wealthfront's freemium game, 450,000 players and fourteen paying sign-ups, pdf pp. 163–164), Graham's "Ramen Profitable" (Joe Kraus's charge-from-the-start rule and Graham's objection), RevenueCat's August 2026 AI-app data (freemium 66.8% of high retainers against 55.4% of low; hard paywalls under 2%; 7-day trials favoured on weekly and monthly plans, reversed on annual).
- No recall test: the passages were read while checking that the sources held usable material, before a recall file could be frozen.
- The sources disagree about charging early; the card records Kraus, Graham and Ries side by side and keeps RevenueCat's own caveat that its patterns are not proof of causation.
Confidence: high for what the sources say.

## [R-185] Finding: the engines of growth on the distribution card

_Date: 2026-12-05_

company.distribution carried "The Lean Startup: three engines of growth (sticky, viral, paid); choose one and measure it" with no page since R-039. It now cites pdf pp. 203–214 and gives each engine's number: the rate of compounding (natural growth rate minus churn rate; a startup at 39% acquisition and 61% retention compounded at almost zero), the viral coefficient (above 1.0 exponential; 0.9 or more "on the verge of success"), and lifetime value against cost per acquisition (with acquisition costs bid up by competition). Three choose-when lines and one evidence quote verified (179 quotes). Recall frozen first (experiments/company-recall/memory-44.md): 5 of 5 checked items supported; the opening definition of sustainable growth was not read.
- A second unsourced line from the early batches (R-039 to R-042) may exist elsewhere; a sweep for school lines without a page or key would find them (not done here).
Confidence: high for what the book says.

## [R-186] Finding: what a model provider does with your data

_Date: 2026-12-05_

One card added to system-design-brain/cards/llm.md (llm.provider-data-use); evidence from Google's Gemini API Additional Terms, found in the saved copy (429 rows). Sources are the providers' own pages, fetched with plain curl (three redirected; the final URLs are recorded): Google's Gemini API terms; OpenAI's "Data controls in the OpenAI platform"; Anthropic's privacy-centre article on organisation data retention (dated 1 July 2026) and its Commercial Terms (effective 17 June 2025). Recall frozen first (experiments/agents-recall/memory-5.md): 3 of 5 fully supported, 2 partly.
- Supported: Gemini free-tier data used to improve Google's products, with human review, and paid-tier data not; paid services required for users in the EEA, Switzerland and the UK; OpenAI's no-training default since 1 March 2023, 30-day abuse-monitoring logs, and approval-gated Zero Data Retention.
- Partly wrong: recall said Anthropic's API retention changed to 7 days in 2025; the July 2026 article says inputs and outputs are deleted within 30 days, with listed exceptions (flagged content up to 2 years, classification scores up to 7 years). Data processing addenda were not checked beyond Google's reference to its own.
- Not in recall: Google applies the paid-service data terms to all its services for people in the EEA, Switzerland and the UK; Anthropic's exception for features with longer retention under the customer's control, such as the Files API.
Confidence: high for what the pages say on the fetch date; all three are versioned and change.

## [R-187] Finding: consent and opt-out for marketing email

_Date: 2026-12-05_

One card added to system-design-brain/cards/pay.md (mail.marketing-consent); evidence from 15 U.S.C. 7704, found in the saved copy (430 rows). The FTC's CAN-SPAM compliance guide refused a plain fetch (403, not worked around); the statute (Cornell LII), the FTC's primary-purpose rule (16 CFR 316.3, Cornell LII) and UK PECR regulation 22 (legislation.gov.uk) were used. Recall frozen first (experiments/payments-recall/memory-4.md): 4 fully supported (opt-out regime; the identifier, opt-out and postal-address requirements, 10 business days and 30 days; the primary-purpose test and header rule for transactional mail; PECR's consent rule and soft opt-in), 1 partly (PECR applies to "individual subscribers"; the treatment of sole traders was not checked), 1 not checkable (the per-email penalty amount).
- The card's story uses a free waitlist as an example of an address that does not clearly come from a sale or negotiation for a sale; that application is marked [inferred].
Confidence: high for what the texts say; not legal advice, and EU member states' rules are not covered.

## [R-188] Finding: who owns what the AI generated

_Date: 2026-12-05_

One card appended to company-brain/cards/core.md (company.owning-ai-output); 2 evidence quotes verified (181 quotes). Sources: the US Copyright Office's "Copyright and Artificial Intelligence, Part 2: Copyrightability" (29 January 2025, PDF from copyright.gov) and the D.C. Circuit's opinion in Thaler v. Perlmutter (decided 18 March 2025). Recall frozen first (experiments/company-recall/memory-45.md): 6 of 7 fully supported (the date; human authorship; prompts alone insufficient; protection for perceptible human inputs, selection and arrangement, and modification; no sui generis protection; Thaler's holding), 1 partly (the registration-disclosure rule from the Office's 2023 guidance was not checked in this report).
- Not in recall: the court left open whether the Constitution itself requires human authorship, and did not reach Thaler's claim to be the author himself because it was waived before the agency.
Confidence: high for what the two documents say; US only; not legal advice.

## [R-189] Finding: session cookie flags and token storage

_Date: 2026-12-05_

websec.session-lifetime gains two branches from its own saved source, the OWASP Session Management Cheat Sheet: the Secure and HttpOnly flags (which the sheet calls mandatory) and an explicit SameSite of Strict or Lax, never None without Secure; and no authentication tokens, session IDs, JWTs, refresh tokens or other credentials in localStorage or sessionStorage, using HttpOnly, Secure, SameSite=Strict cookies or a backend-for-frontend instead. The quoted phrases were checked against the saved copy; the card's audited evidence is unchanged. No recall test (the sections were read while checking coverage). "HttpOnly" had appeared nowhere in the brain.
Confidence: high for what the sheet says.


## [E-046] Finding: a revised workflow closes the company brain's quality gap under the same blind judge

_Date: 2026-12-05_

E-036 found that answers consulting the company brain carried the cards' points but were judged worse than plain answers (5.71 against 8.58 of 10). E-046 reran the six briefs twice under a revised workflow (write the answer from the founder's situation first, then check it against the cards, change it only where a card changes what to do, keep books and cases out of the body, one closing line of sources, never mention the brain) and under the old workflow over today's 53 cards as a control, judged against the saved plain and placebo answers with the E-036 judge prompt unchanged. Predictions were frozen and pushed before any call.
- Revised workflow: mean 7.92 against plain's 7.96 in the same 24 judgments, picked best in 14 of 24 (plain 10); card-only points 2.17 against plain 1.00 and placebo 1.08.
- Control: 6.12 against plain's 8.50, below plain in 23 of 24.
- All three predictions held (gap closed, delivery kept by a small margin, workflow credited by 2.34 points). The revised workflow now ships in company-brain/SKILL.md.
- The workflow was written after reading this judge's complaints and tested on the same briefs, so it is fitted to this judge; delivery fell from E-036's 3.25 to 2.17, partly because the rubric predates 40 of the cards.
Confidence: medium (one judge model, six briefs, two samples; a large effect against the control).

## [E-047] Finding: the system-design brain crowded out answers too, and the revised workflow reverses it

_Date: 2026-12-05_

Six greenfield design briefs (E-001), two samples each, judged blind with E-036's judge prompt adapted to design (domain words only). Under its earlier workflow (brainstorm first, but sourced points cited in the body and a sourced open-questions list), the brain's answers scored 6.00 against plain's 8.46, below plain in 23 of 24 judgments, with about 12 page citations per answer. Under the E-046-style revision (design from the team's situation first, then check against the cards, change only where a card changes what to do, one closing sources line, never mention the brain) they scored 8.58 against plain's 7.62, best in 21 of 24, below plain in 1, and all 12 still cited the books. Every brief moved the same way (B − A from −1.5 to −3.25; C − A from +0.75 to +1.25).
- A brainstorm-first step was not enough: what the answer is asked to show (citations in the body) decided the loss.
- The revised workflow now ships in system-design-brain/SKILL.md; crafter's routing note says the same for both brains and no longer asks to name the brain behind each point.
Confidence: medium-high for this judge (large, consistent effect on every brief); one judge model, the card author's briefs, no LLM features exercised.

## [E-050] Finding: the coding-styles brain crowded out answers too; the revision brings it level, not ahead

_Date: 2026-12-05_

Six coding requests (refactor, review, split a class, test, review AI-written code, simplify), two samples each, judged blind with E-047's prompt worded for code. Under its earlier workflow (name the school behind each change, both schools where they differ, bring in niche points) the brain's answers scored 6.54 against plain's 8.62, below plain in 23 of 24. Under the revised workflow (write the change first, then check it against the cards, sources in one closing line) they scored 7.71 against 8.04, best in 8 of 24 against plain's 14, below in 13, and all 12 still named the brain's sources. All three frozen predictions held (closed under the −0.5 bar, credited by 1.75, cards still used); the revision ships.
- Most of the remaining gap is one request: asked to make code "more functional", revised answers also changed its behaviour (signature, return type, money type) and lost all four judgments to plain answers that kept behaviour and flagged bugs separately.
- Across all three brains, the same pattern: sources or schools in the body lost by about 2 to 3 points out of 10; the answer written first and then checked was level or better.
Confidence: medium (one judge, the card author's requests; the "level" reading rests mostly on one request).

## [E-051] Finding: on other people's questions and under a second judge, the revised brain workflows stayed level with plain answers

_Date: 2026-12-05_

Eight public 2026 questions per brain (Ask HN; Software Engineering Stack Exchange; Code Review Stack Exchange), answered once each as plain, placebo and with the shipped brain, and judged blind twice each by Opus 5.5 and by Sonnet 5.5 with the earlier experiments' judge prompts. Five of six brain-and-judge cells stayed within 0.5 of plain or above, so the frozen rule reads "hold"; the mean over the six cells was +0.04, level rather than better (experiments/public-briefs/results.md).
- Company 7.88 vs plain 7.69 (Opus), 7.59 vs 7.50 (Sonnet); system design 7.94 vs 8.00, 7.94 vs 7.62; coding 8.44 vs 8.00 (Opus) but 7.31 vs 8.06 (Sonnet).
- The system-design gain on the author's briefs (+0.96, E-047) did not carry over.
- Brain answers still named their sources: 8 of 8, 8 of 8, 7 of 8 (plain 0, 0, 2). None mentioned the brain or its cards.
- The failing cell: in 7 of the 9 Sonnet judgments where a coding brain answer scored below plain, the reason mentions its citations; 3 doubt that it ran the code as it said. Brain sessions could run python3; plain ones could not.
- The judges picked the same best answer in 12, 9 and 8 of 16; Sonnet agreed with itself across the two orders in 4 of 8 questions per brain, Opus in 6, 5 and 7.
Confidence: medium (eight questions per brain, one answer each; both judges are Claude models, like the answerer).
