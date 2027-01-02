# Researcher tickets

### R-001 · Extract greenfield question cards from 9 sources

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
One extraction agent per source reads the chapters relevant to designing a new
system and writes question cards in the schema in
`agents/researcher/extraction-spec.md`. Sources: DDD (Evans), DDIA (Kleppmann),
Clean Architecture (Martin), Release It! (Nygard, 1st ed.), The Site
Reliability Workbook, Building Secure and Reliable Systems, System Design
Interview (Xu) ch. 1–3, GOOS + The Pragmatic Programmer, and Accelerate +
The Mythical Man-Month + Advanced Microservices. Agents never see the eval
briefs, so cards cannot be tailored to them.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/cards/{bsrs,cleanarch,ddd,ddia,goos-pragprog,org,releaseit,sdi,sre}.md (132 cards)
- agents/shared/findings.md → "[R-001] 132 greenfield question cards"

**Closed:** 2026-11-27

---

### R-002 · Merge cards into question list + card deck

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
A fresh agent that has not seen the briefs merges all R-001 card files into
(a) `conditions/questions.md`: a ≤600-word question list in eight phases,
opening with a proportionality rule — this is condition 2; and
(b) `conditions/cards.md`: deduplicated cards with branches, skip-when,
stories and merged sources, ≤7,000 words — appended to (a) for condition 3.
No content beyond what the source cards contain.

**Blockers:**

- R-001

**Artifacts:**

- agents/engineer/workspace/greenfield-cue-test/conditions/questions.md (589 words, 35 questions)
- agents/engineer/workspace/greenfield-cue-test/conditions/cards.md (7,445 words, 35 merged cards, 8 "books differ" lines; 126 of 132 source cards represented)

**Closed:** 2026-11-27

---

### R-003 · Spot-verify card citations against the PDFs

**Status:** closed
**Type:** review
**Priority:** medium
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Sample ≥10 cards across sources and check each `evidence` quote appears on or
near the cited page using pdftotext. Record hit rate. A card whose quote cannot
be found is flagged, not silently fixed. (Done for all 132, not a sample.)

**Blockers:**

- R-001

**Artifacts:**

- agents/researcher/findings/verify_citations.py
- agents/shared/findings.md → "[R-003] card citations check out"

**Closed:** 2026-11-27

---

### R-004 · SRE Workbook ch. 16 "Canarying Releases": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Inline. Read SRE Workbook ch. 16 (printed pp. 335–354, pdf 367–386). Write
cards following agents/researcher/extraction-spec.md, with phase "operate":
only what the book says, [inferred] marked, a ≤20-word verbatim evidence
quote, and printed page numbers. Verify the quotes mechanically, append the
cards to the skill's sre file, reinstall, and log any threads raised.

**Blockers:** none

**Artifacts:**

- 7 cards appended to agents/researcher/findings/cards/sre.md and to the skill (sre.canary-before-full-rollout, -size-and-duration, -metrics, -compare-populations, -isolation, sre.separate-change-rates, sre.test-with-copies)
- 7/7 evidence quotes verified on the cited printed page (offset 32)
- skill reinstalled: 139 cards; description now covers releases and operations

**Closed:** 2026-11-27

---

### R-005 · SRE Workbook ch. 14 "Configuration Design and Best Practices": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method as R-004. Read printed pp. 301–314 (pdf 333–346), write phase
"operate" cards (or "boundaries" where the card is about structure),
verify the quotes, add the cards to the skill, reinstall, log threads.

**Blockers:** none

**Artifacts:**

- 6 cards: sre.config-fewer-questions, -defaults, -code-and-data, -validate-before-commit, -ownership-history, -safe-change
- 6/6 evidence quotes verified on the cited page; skill reinstalled (145 cards)

**Closed:** 2026-11-27

---

### R-006 · SRE Workbook ch. 9 "Incident Response": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method as R-004. Printed pp. 175–194 (pdf 207–226). Phase "operate".
Verify the quotes, add the cards to the skill, reinstall, log threads.

**Blockers:** none

**Artifacts:**

- 6 cards: sre.declare-incidents-early, sre.incident-roles, sre.mitigate-first, sre.incident-communication, sre.incident-drills, sre.rollouts-when-people-are-there
- 6/6 evidence quotes verified; skill reinstalled (151 cards)

**Closed:** 2026-11-27

---

### R-007 · SRE Workbook ch. 10 "Postmortem Culture": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method as R-004. Printed pp. 195–224 (pdf 227–256). Map the sections
first. Read the commentary and lessons in full; skim the long example
postmortem documents, reading only their structure. Phase "operate".

**Blockers:** none

**Artifacts:**

- 6 cards: sre.postmortem-content, sre.postmortem-action-items, sre.blameless-postmortems, sre.share-postmortems, sre.repeating-incidents, sre.empty-means-everything
- 6/6 evidence quotes verified; skill reinstalled (157 cards). Example postmortem documents (pp. 197–199, 203–211) skimmed, not carded.

**Closed:** 2026-11-27

---

### R-008 · SRE Workbook ch. 8 "On-Call": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method as R-007. Printed pp. 147–174 (pdf 179–206). Map the sections,
read the lessons in full, and skim long case-study narrative. Phase "operate".

**Blockers:** none

**Artifacts:**

- 7 cards: sre.pager-budget, sre.new-alerts, sre.pager-load-sources, sre.fix-the-class, sre.page-data, sre.playbooks, sre.on-call-ownership
- 7/7 evidence quotes verified; skill reinstalled (164 cards)

**Closed:** 2026-11-27

---

### R-009 · SRE Workbook ch. 4 "Monitoring": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method as R-004. Printed pp. 61–74 (pdf 93–106). Phase "operate"
(or "working" for what-to-measure cards). Check for overlap with the
existing sre.where-success-measured and releaseit.define-working-per-feature
cards.

**Blockers:** none

**Artifacts:**

- 4 cards: sre.monitoring-system-needs, sre.metrics-or-logs, sre.monitoring-as-a-system, sre.metrics-with-purpose (phase working)
- 4/4 quotes verified

**Closed:** 2026-11-27

---

### R-010 · SRE Workbook ch. 17 "Identifying and Recovering from Overload": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method. Printed pp. 355–370 (pdf 387–402). This is the human and team
overload chapter (Part III Processes), not request load; confirm when read.

**Blockers:** none

**Artifacts:**

- confirmed team (human) overload, not request load
- 3 cards: sre.operational-overload-signs, sre.backlog-triage, sre.overload-recovery
- 3/3 quotes verified; skill reinstalled (171 cards)

**Closed:** 2026-11-27

---

### R-011 · SRE Workbook ch. 6 "Eliminating Toil": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Same method as R-007. Printed pp. 93–130 (pdf 125–162). Map the sections,
read the principles and guidance in full, and skim the case-study
narratives. Phase "operate". This is part of finishing the SRE Workbook
(user, 2026-11-27); the remaining chapters follow as R-012 onward.

**Blockers:** none

**Artifacts:**

- 5 cards: sre.identify-measure-toil, sre.reduce-toil-strategies, sre.uniformity, sre.safe-automation, sre.automation-pragmatics
- 5/5 quotes verified

**Closed:** 2026-11-27

---

### R-012 · SRE Workbook ch. 5 remainder (pp. 77–80, 83–85) and ch. 1 "How SRE Relates to DevOps": cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Ch. 5 was partly read in R-001 (pp. 75–76, 81–82, 86–91). Read the
remaining pages (77–80, 83–85) and card only what is not already covered.
Map ch. 1 (pp. 1–16, pdf 33–48) and card only decision-level content not
already in the brain.

**Blockers:** none

**Artifacts:**

- 2 cards: sre.burn-rate-alerting (ch. 5), sre.reliability-incentives (ch. 1)
- 2/2 quotes verified; skill reinstalled (178 cards)

**Closed:** 2026-11-27

---

### R-013 · System Design Interview (Xu, 2E) ch. 4–15: worked designs → cards

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Only ch. 1–3 are carded. Read each worked-design chapter in full (about
3–4K words each) and card the design decisions and patterns it teaches
(rate-limiting algorithms, consistent hashing, ID generation and so on),
with sdi.* ids. Phases: data, integrations, working, boundaries. PDF pages
(offset 0). Verify quotes against sdi.txt. Do it in batches; each batch
updates the skill.

**Blockers:** none

**Artifacts:**

- 18 sdi.* cards across 5 batches (ch. 4–15; ch. 16 reading list not carded): rate-limit-algorithm, rate-limit-distributed, consistent-hashing, cap-choice, quorum-tuning, replica-conflicts-and-failures, unique-ids, short-codes, fetch-from-many-hosts, crawler-robustness, notification-pipeline, fanout, server-push, message-storage-and-sync, precompute-top-k, upload-pipeline, cdn-cost, file-sync
- 18/18 evidence quotes verified (scratchpad verify.py)

**Closed:** 2026-11-27

---

### R-014 · DDIA ch. 3 (storage), ch. 4 (encoding), ch. 10 (batch), plus unread sections of ch. 5–9: cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Kleppmann, DDIA (printed page = pdf − 22). For each chapter, read the
end-of-chapter Summary and section map first, then only the sections that
drive design decisions. Card what is not already in the 27 ddia.* cards and
the related sdi.* cards (check for overlap before writing). Verify quotes
with scratchpad verify.py at offset 22.

**Blockers:** none

**Artifacts:**

- 9 cards: ddia.storage-engine-choice, index-design, in-memory-data, oltp-vs-analytics (ch. 3); compatibility-both-ways, encoding-format, remote-calls (ch. 4); batch-job-design, raw-data-first (ch. 10)
- 9/9 quotes verified

**Closed:** 2026-11-27

---

### R-015 · DDIA unread sections of ch. 5–9 and 11: gap-fill cards

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
For each chapter, read the Summary and compare it with the existing ddia.*
and sdi.* cards, then read only the unread sections that cover a design
decision no card has (e.g. multi-leader and leaderless replication, partitioning
secondary indexes and rebalancing, isolation levels, clocks and timeouts,
linearizability and consensus, message brokers vs logs, stream time and
windows). Verify the quotes at offset 22.

**Blockers:** none

**Artifacts:**

- 10 cards: ddia.partition-scheme, rebalancing (ch. 6); lost-updates, isolation-level (ch. 7); failure-detection-timeouts, clocks (ch. 8); linearizability-needs, distributed-transactions (ch. 9); queue-or-log, event-time (ch. 11)
- 10/10 quotes verified; skill reinstalled

**Closed:** 2026-11-27

---

### R-016 · BSRS unread chapters (3, 7, 12–18): cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Adkins et al., Building Secure and Reliable Systems (printed page = pdf − 36).
For each design-relevant unread chapter, read the Conclusion and section map,
then the sections that drive design or operations decisions. Skip ch. 1,
11, 19–21 (introduction, CA case study, culture and roles). Check overlap
with the 15 bsrs.* cards and the SRE operate cards (incidents, postmortems,
safe automation) before writing. Verify quotes at offset 36.

**Blockers:** none

**Artifacts:**

- 7 cards: bsrs.patch-readiness, bsrs.front-layer (ch. 7); bsrs.deploy-what-was-reviewed, bsrs.provenance-policies (ch. 14); bsrs.investigation-logging (ch. 15); bsrs.disaster-readiness (ch. 16); bsrs.recover-from-compromise (ch. 18)
- 7/7 quotes verified; skill reinstalled (222 cards)
- Not carded: ch. 3 (overlaps bsrs.narrow-admin-paths), ch. 12–13 (code-level; deferred to a coding-practices brain, T-006), ch. 17 (covered by sre.incident-*), ch. 1, 11, 19–21

**Closed:** 2026-11-27

---

### R-017 · DDD unread chapters (1, 3, 5, 6 remainder, 9, 10, 16): cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Evans, Domain-Driven Design (pdf pages, no printed numbers). Map the
unread chapters and read the sections that drive design decisions:
- the building blocks (entities, value objects, services, modules);
- the life cycle (factories, repositories);
- making implicit concepts explicit (specification);
- supple design;
- large-scale structure.
Code-level detail goes to a future coding-practices brain (T-006). Check
overlap with the 15 ddd.* cards. Verify quotes at offset 0.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/cards/ddd.md (12 new ddd.* cards, 12/12 quotes verified)
- agents/engineer/workspace/system-design-brain/cards/ddd.md; skill reinstalled at 234 cards
- agents/shared/findings.md → [R-017]

**Closed:** 2026-11-27

---

### R-018 · Accelerate (remaining capabilities) and Advanced Microservices ch. 2–9: cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Accelerate (Forsgren, Humble & Kim; cite pdf pages, offset 0): read Appendix A
for the 24 capabilities, then the chapter passages behind capabilities not yet
carded (ch. 2, 4, 6, 7, 8, 9, 13). Its PDF text drops ligatures ("Th", "fi"),
so verification strips those letter pairs on both sides. Advanced
Microservices (Hunter; printed pages, offset 15): ch. 2–9. Check overlap with
the 234 existing cards before writing. Verify every quote.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/cards/org.md (5 accelerate.* and 7 microservices.* cards, 12/12 verified on the exact cited page)
- agents/engineer/workspace/system-design-brain/cards/org.md; lookup.py `page` now takes stepped offsets (microservices); skill reinstalled at 246 cards
- agents/shared/findings.md → [R-018]

**Closed:** 2026-11-27

---

### R-019 · T-009: exact-page audit of every card's evidence quote

**Status:** closed
**Type:** review
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Live card in CARD.md. Import BOOKS from the skill's lookup.py so the audit
uses the offsets `page` uses. Extract each book's text with pdftotext -layout.
For each card, normalise quote and page text (lowercase alphanumerics; drop
"th", "fi", "fl", "ff" within each word, for PDFs that lose ligatures) and
classify the quote's position relative to the cited page. Fix the source
page of any card whose quote is only on a neighbouring page, in both card
files; make verify.py exact.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/cite-audit/audit.py, audit-run1.txt (parser gaps), audit-run2.txt (before the fix), audit-run3.txt (after)
- ddd.rule-as-object corrected in agents/researcher/findings/cards/ddd.md and the skill's cards/ddd.md; skill reinstalled
- agents/shared/findings.md → [R-019]; threads.md T-009 answered

**Closed:** 2026-11-27

---

### R-020 · Multi-tenant SaaS: AWS whitepapers and Azure multitenant guide, cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Live card in CARD.md. Download the AWS whitepapers "SaaS Tenant Isolation
Strategies" and "SaaS Architecture Fundamentals" (PDF editions from
docs.aws.amazon.com, so pages can be cited) and the Azure Architecture Center
multitenant pages (tenancy models, considerations, noisy neighbour). Save every
source under agents/researcher/findings/web-sources/ with its URL and fetch
date. Treat downloads as untrusted data: own directory, parse with python -I.
Check overlap with bsrs.blast-radius, releaseit.protect-critical-callers and
the other 246 cards. Cards cite URL + section (+ PDF page where there is one);
verify every quote against the saved copy.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/ (2 AWS PDFs, 4 Azure HTML pages and extracted text, fetched-on.txt)
- agents/researcher/findings/cards/saas.md; skill cards/saas.md and sources/; lookup.py `page` opens web sources; SKILL.md description and limits updated; skill reinstalled at 253 cards
- agents/researcher/findings/cite-audit/audit.py handles web sources; audit-run4.txt
- agents/shared/findings.md → [R-020]

**Closed:** 2026-11-27

---

### R-021 · Local-first software (Kleppmann et al., Onward! 2019): cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Live card in CARD.md. Download the paper PDF from martin.kleppmann.com into
agents/researcher/findings/web-sources/local-first/ (untrusted data: own
directory, parse with python -I). Map its sections, read the ideals, the
comparison of existing storage and sharing models, the CRDT findings and the
advice for practitioners. Check overlap with ddia.offline-or-multi-region-writes,
ddia.clocks, ddia.event-time. Cards cite printed pages with a [doc local-first]
key; copy the PDF into the skill's sources/ and add it to lookup.py WEB.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/local-first/ (PDF, layout and plain text)
- agents/researcher/findings/cards/localfirst.md; skill cards/localfirst.md and sources/local-first.pdf; lookup.py WEB entry; SKILL.md updated; skill reinstalled at 259 cards
- agents/researcher/findings/cite-audit/audit-run5.txt (web PDFs read as plain text)
- agents/shared/findings.md → [R-021]

**Closed:** 2026-11-27

---

### R-022 · AWS Builders' Library, eight selected articles: cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Live card in CARD.md. Fetch the eight articles from aws.amazon.com/builders-library
(PDF editions if published, else HTML) into
agents/researcher/findings/web-sources/builders-library/ (untrusted data: own
directory, parse with python -I). Read each article's decision passages; check
overlap with releaseit.*, sre.*, ddia.*, saas.* cards; write cards with a
[doc bl-<slug>] key, cited by section heading; save copies in the skill's
sources/ and add them to lookup.py WEB; verify quotes; run the cite audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/builders-library/ (8 HTML pages, extracted text)
- agents/researcher/findings/cards/bl.md; skill cards/bl.md and sources/bl-*.txt; lookup.py WEB entries; SKILL.md updated; skill reinstalled at 267 cards
- releaseit.business-rules-when-dependency-down: "books differ" line added (both card files)
- agents/researcher/findings/cite-audit/audit-run6.txt
- agents/shared/findings.md → [R-022]

**Closed:** 2026-11-27

---

### R-023 · LLM features: OWASP Top 10 for LLM Applications 2025 and Anthropic "Building effective agents"

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Fetch the OWASP 2025 entries (markdown from the
project's GitHub repository) and the Anthropic article into
agents/researcher/findings/web-sources/llm/ (untrusted: own directory, python
-I). Read each entry's description and mitigations, and the article's
workflow/agent guidance. Check overlap with bsrs.* and releaseit.* cards. Cards
cite entry or section, [doc llm-<key>]; save copies to the skill's sources/;
verify quotes; run the audit; update SKILL.md's "not covered" paragraph.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/llm/ (7 OWASP entries, Anthropic article)
- agents/researcher/findings/cards/llm.md; skill cards/llm.md and sources/llm-*.txt; lookup.py WEB entries; SKILL.md coverage paragraph and description; skill reinstalled at 274 cards
- audit.py key pattern fixed (digits); audit-run7.txt
- agents/shared/findings.md → [R-023]

**Closed:** 2026-11-28


---

### R-024 · DORA research after Accelerate: cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Fetch the latest DORA report freely downloadable from
dora.dev into agents/researcher/findings/web-sources/dora/ (untrusted: own
directory, python -I). Read its key findings and the sections on delivery
metrics, AI adoption and platform engineering. Compare with the 11
accelerate.* cards; write cards for new or revised decisions, with page cites
if the report is a PDF; add "books differ" lines where findings disagree.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/dora/ (2024 report PDF and text, metrics guide page)
- agents/researcher/findings/cards/dora.md; skill cards/dora.md and sources/dora-2024.txt (text with page breaks); lookup.py and audit.py read page-numbered text; accelerate.delivery-metrics "books differ" line; SKILL.md updated; skill reinstalled at 277 cards; audit-run8.txt
- agents/shared/findings.md → [R-024]

**Closed:** 2026-11-28


---

### R-025 · Google API Improvement Proposals: cards for the brain

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Fetch AIP-121, 151, 154, 155, 158, 164, 180, 185, 193
as markdown from the aip-dev/google.aip.dev repository into
agents/researcher/findings/web-sources/aip/ (untrusted: own directory,
python -I). Read guidance and rationale; compare with microservices.*,
ddia.retry-twice, releaseit.cap-every-list; card new decisions with a
[doc aip-NNN] key; save copies to the skill; verify; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/aip/ (9 AIP markdown files)
- agents/researcher/findings/cards/aip.md; skill cards/aip.md and sources/aip-*.txt; lookup.py WEB entries; SKILL.md updated; skill reinstalled at 282 cards; audit-run9.txt
- agents/shared/findings.md → [R-025]

**Closed:** 2026-11-28

---

### R-026 · Enterprise AI systems, part 1: applied-llms.org ("What We Learned from a Year of Building with LLMs")

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Fetch https://applied-llms.org/ into
agents/researcher/findings/web-sources/applied-llms/ (untrusted: own directory,
python -I). Map its sections (tactical, operational, strategic); read the
decision passages on evaluation, hallucination, retrieval vs fine-tuning,
guardrails, model versioning, cost and team. Check overlap with llm.*, sre.*,
dora.* cards. Cards cite section, [doc applied-llms]; save a copy to the
skill; verify quotes; audit; update SKILL.md's uncovered line.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/applied-llms/ (HTML and text)
- agents/researcher/findings/cards/applied.md; skill cards/applied.md and sources/applied-llms.txt; lookup.py WEB entry; SKILL.md coverage paragraph and description; skill reinstalled at 290 cards; audit-run10.txt
- agents/shared/findings.md → [R-026]

**Closed:** 2026-11-28

---

### R-027 · Enterprise AI systems, part 2: Chip Huyen, "Building A Generative AI Platform"

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Fetch https://huyenchip.com/2024/07/25/genai-platform.html
into agents/researcher/findings/web-sources/genai-platform/ (untrusted: own
directory, python -I). Map sections; read decision passages on context
construction, guardrails, router and gateway, caching, complex logic and write
actions, observability and orchestration. Check overlap with llm.*, applied.*,
bl.cache-modes. Cards cite section, [doc genai-platform]; save copy to the
skill; verify; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/genai-platform/ (HTML and text)
- agents/researcher/findings/cards/genai.md; skill cards/genai.md and sources/genai-platform.txt; bl.avoid-fallback books-differ line extended; lookup.py WEB entry; SKILL.md updated; skill reinstalled at 295 cards; audit-run11.txt
- agents/shared/findings.md → [R-027]

**Closed:** 2026-11-28

---

### R-028 · Enterprise AI systems, part 3: Azure Architecture Center gateway and baseline chat guidance

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Fetch the Azure Architecture Center pages on gateways in
front of model deployments and the baseline enterprise chat reference
architecture into agents/researcher/findings/web-sources/azure-ai/ (untrusted:
own directory, python -I). Read decision passages; write cards in
vendor-neutral words, cited by page and section, [doc azure-ai-<key>]; save
copies to the skill; verify; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/azure-ai/ (3 pages, HTML and text)
- agents/researcher/findings/cards/azai.md; skill cards/azai.md and sources/azure-ai-*.txt; lookup.py WEB entries; SKILL.md updated; skill reinstalled at 302 cards; audit-run12.txt
- threads.md T-008 answered
- agents/shared/findings.md → [R-028]

**Closed:** 2026-11-28

---

### R-029 · Enterprise AI systems, part 4: AWS Well-Architected Generative AI Lens

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Download the AWS Well-Architected Generative AI Lens PDF
into agents/researcher/findings/web-sources/aws-genai-lens/ (untrusted: own
directory, python -I, pdftotext). Read the best-practice sections; write
cards only for decisions not already on llm.*, applied.*, genai.*, azai.*
cards, in vendor-neutral words, cited by PDF page, [doc aws-genai-lens];
save a copy to the skill's sources/; verify exact page; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/aws-genai-lens/ (PDF, text, fetched-on.txt)
- agents/researcher/findings/cards/awsai.md; skill cards/awsai.md and sources/aws-genai-lens.pdf; lookup.py WEB entry (offset 8); SKILL.md updated; skill reinstalled at 310 cards
- "books differ" lines added to applied.look-at-the-data and llm.tool-permissions
- cite-audit/audit.py now maps the ffi and ffl ligatures; audit-run13.txt
- agents/shared/findings.md → [R-029]

**Closed:** 2026-11-28

---

### R-030 · Ranking and search-quality evaluation: IR book ch. 8, clicks as feedback, model-written relevance labels

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Download into agents/researcher/findings/web-sources/ir-eval/
(untrusted: own directory, pdftotext, python -I): Manning, Raghavan & Schütze,
"Introduction to Information Retrieval" ch. 8 (nlp.stanford.edu chapter PDF);
Joachims et al. on clickthrough data as implicit feedback (Cornell PDF);
Thomas et al., "Large language models can accurately predict searcher
preferences" (arXiv 2309.10621). Card only decisions not already on a card,
cited by page, [doc ir-*]; save copies to the skill's sources/; verify exact
page; audit.

**Blockers:** none

**Artifacts:**

- IR book: user's local copy ~/code/books/Information Retrieval/ (nlp.stanford.edu unreachable on 2026-11-28); lookup.py BOOKS "ir" offset 37
- agents/researcher/findings/web-sources/ir-eval/ (two papers, text, fetched-on.txt)
- agents/researcher/findings/cards/ir.md; skill cards/ir.md and sources/ir-joachims-2005.pdf, ir-thomas-2024.pdf; lookup.py WEB entries; SKILL.md updated; skill reinstalled at 315 cards
- cite-audit/audit.py now reads [doc] from the source line only and checks it before the id prefix; audit-run14.txt
- agents/shared/findings.md → [R-030]

**Closed:** 2026-11-28

---

### R-031 · Enumerate free sources on GPU serving and its effect on AI application design

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Web searches to confirm candidate sources exist, are
free, and what they cover: serving-system papers, production write-ups from
companies running chat products, provider documentation, open books. For each:
type, free or not, citable by page or section, which bridge-table rows it
covers, vendor bias. Output: the list to the user and [R-031] in findings,
with a recommended set for the next card.

**Blockers:** none

**Artifacts:**

- agents/shared/findings.md → [R-031] (source list, rows covered, recommended order)

**Closed:** 2026-11-28

---

### R-032 · GPU serving, production write-ups: Mooncake (Kimi), DeepSeek V3/R1 inference overview

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Download primary copies into
agents/researcher/findings/web-sources/gpu-serving/ (untrusted: own
directory; pdftotext; html2text with python -I): arXiv 2407.00079 PDF;
DeepSeek open-infra-index day 6 markdown. (Scope narrowed 2026-11-28 at the
user's request: a third source dropped.) Read the decision passages; card decisions an application team makes,
neutral words, cited by page or section, [doc gpu-*]; save copies to the
skill's sources/; verify; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/gpu-serving/ (Mooncake PDF and text, DeepSeek markdown, fetched-on.txt)
- agents/researcher/findings/cards/gpu.md; skill cards/gpu.md and sources/gpu-mooncake.pdf, gpu-deepseek.txt (headings set to ## for lookup); lookup.py WEB entries; SKILL.md updated; skill reinstalled at 321 cards; audit-run15.txt
- agents/shared/findings.md → [R-032]

**Closed:** 2026-11-28

---

### R-033 · App side of GPU serving: provider docs on rate limits, prompt caching, batch processing; AWS lens inference sections

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Download into
agents/researcher/findings/web-sources/provider-docs/ (untrusted: own
directory; python -I): rate limits, prompt caching and batch processing pages
from two model providers' public documentation. Read the AWS lens pages for
GENCOST02-BP01, GENCOST03-BP01..03, GENPERF02-BP01, GENREL01-BP01 from the
saved copy. Card decisions an application team makes, neutral words, cited
by section (docs) or page (lens); note where providers differ; save copies;
verify; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/provider-docs/ (six pages, HTML/markdown and text, fetched-on.txt)
- 4 cards appended to agents/researcher/findings/cards/gpu.md and skill cards/gpu.md; two branches on gpu.conversation-state-reuse and gpu.memory-per-conversation updated to point at gpu.prompt-caching
- skill sources/prov-*.txt; lookup.py WEB entries; SKILL.md updated; skill reinstalled at 325 cards; audit-run16.txt
- agents/shared/findings.md → [R-033]

**Closed:** 2026-11-28

---

### R-034 · How batching works: Orca (OSDI 2022) and vLLM (SOSP 2023)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Download into
agents/researcher/findings/web-sources/batching/ (untrusted: own directory;
pdftotext): Yu et al., "Orca" (usenix.org osdi22-yu.pdf); Kwon et al.,
"Efficient Memory Management for Large Language Model Serving with
PagedAttention" (arXiv 2309.06180). Card decisions above kernel level, page-
cited, [doc gpu-orca] / [doc gpu-vllm]; save copies; verify; audit.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/web-sources/batching/ (two PDFs, text, fetched-on.txt)
- gpu.continuous-batching and gpu.memory-reservation appended to agents/researcher/findings/cards/gpu.md and skill cards/gpu.md; sources/gpu-orca.pdf, gpu-vllm.pdf; lookup.py WEB entries; SKILL.md updated; skill reinstalled at 327; audit-run17.txt
- agents/shared/findings.md → [R-034]

**Closed:** 2026-11-28

---

### R-036 · Coding-styles brain, first batch: six decision cards from SICP, Clean Code, Refactoring

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. New skill folder coding-styles-brain/ (cards/, lookup
adapted from system-design-brain, SKILL.md). Card format: dial, ask, schools
(one line per book with location), tune (one line per direction), choose
when (if -> then), niche (points not in experiments/coding-recall/memory.md),
evidence (one verbatim quote of at most 20 words per school, with location).
Sources: SICP 2nd ed. (local free copy, by section), Clean Code (printed page
= pdf page - 31), Refactoring 1st ed. (printed page = pdf page). A verifier
checks every quote at its section or page and writes verified.tsv.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/ (SKILL.md, lookup.py, cards/core.md with 6 cards, verified.tsv); local SICP copy in coding-styles-brain/sources/ (gitignored); skill installed at ~/.claude/skills/coding-styles-brain
- agents/researcher/findings/cite-audit/style_audit.py (18/18 quotes at their place; negative controls rejected)
- README section "A second brain: coding styles"
- agents/shared/findings.md → [R-036]

**Closed:** 2026-11-28

---

### R-037 · Coding-styles brain, batch 2: functional voices

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. experiments/coding-recall/memory-fp.md (claims from
memory, frozen by hash). Fetch into agents/researcher/findings/web-sources/fp/
(untrusted; local only): Hughes, "Why Functional Programming Matters";
Moseley & Marks, "Out of the Tar Pit"; King, "Parse, don't validate"; Minsky,
"Effective ML Revisited"; Wlaschin, "Against Railway-Oriented Programming";
Seemann, "Impureim sandwich". Card decisions, extend style_audit.py and
lookup.py to these sources, verify, install, commit and push.

**Blockers:** none

**Artifacts:**

- experiments/coding-recall/memory-fp.md and frozen-fp.sha256 (16 claims, frozen before fetching)
- six sources in agents/researcher/findings/web-sources/fp/ and coding-styles-brain/sources/ (local, gitignored)
- coding-styles-brain/cards/functional.md (4 cards); style_audit.py and lookup.py extended; verified.tsv (29 quotes); SKILL.md, README and experiments index updated; skill reinstalled
- agents/shared/findings.md → [R-037]

**Closed:** 2026-11-28

---

### R-038 · Coding-styles brain, batch 3: the simplicity dial

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. experiments/coding-recall/memory-simple.md (frozen
claims). Fetch into agents/researcher/findings/web-sources/simple/ (local only):
Hickey "Simple Made Easy" transcript; Metz "The Wrong Abstraction"; Fowler
"Yagni"; Carmack on inlined code; tef "Write code that is easy to delete, not
easy to extend". Card, extend style_audit.py and lookup.py, verify, install,
commit and push.

**Blockers:** none

**Artifacts:**

- experiments/coding-recall/memory-simple.md and frozen-simple.sha256 (15 claims, frozen before fetching)
- five sources in agents/researcher/findings/web-sources/simple/ and coding-styles-brain/sources/ (local, gitignored)
- coding-styles-brain/cards/simplicity.md (3 cards); style.function-size gains Carmack; style_audit.py and lookup.py extended; verified.tsv (39 quotes); SKILL.md, README, experiments index updated; skill reinstalled
- agents/shared/findings.md → [R-038]

**Closed:** 2026-11-28

---

### R-039 · Company & product brain, batch 1: classic books against companies funded in 2026

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-03
**Updated:** 2026-12-03

**Description:**
Live card in CARD.md. (1) experiments/company-recall/memory.md: claims from
memory about The Lean Startup, Sprint, Zero to One, Crossing the Chasm and The
Innovator's Dilemma, frozen by hash before reading. (2) Web research: companies
that announced funding in 2026 with public detail on how they started; each case
with date, round, amount and a source URL; saved copies local only. (3) Read
the books' decision passages (local PDFs). (4) company-brain/cards/: cards per
founder decision with the books' advice, 2026 cases that fit or break it, and
checked quotes. State on every card that funding is not evidence of success.

**Blockers:** none

**Artifacts:**

- experiments/company-recall/memory.md, frozen.sha256 (19 claims; 17 supported, 2 partly)
- agents/researcher/findings/web-sources/company/ (case sources, local only)
- company-brain/ (SKILL.md, lookup.py, cards/core.md, verified.tsv); sources/ gitignored; skill installed
- agents/researcher/findings/cite-audit/company_audit.py (11 of 11 quotes)
- BRANCHES.md (brain map)
- agents/shared/findings.md → [R-039]

**Closed:** 2026-12-03

---

### R-040 · Company brain, batch 2: first customers (beachhead) and distribution

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-03
**Updated:** 2026-12-03

**Description:**
Live card in CARD.md. Read Crossing the Chasm (beachhead, whole product,
bowling pin), Zero to One (distribution, small market), The Lean Startup
(engines of growth). Find 2025–2026 funded companies with public, sourced
accounts of their first customers and how they spread; save copies locally.
Write two cards; extend company_audit.py and lookup.py sources; verify; install.
Recall claims already frozen in experiments/company-recall/memory.md.

**Blockers:** none

**Artifacts:**

- company-brain/cards/market.md (company.first-customers, company.distribution); sources added to company_audit.py and lookup.py; verified.tsv (17 quotes); SKILL.md updated; skill reinstalled
- agents/shared/findings.md → [R-040]

**Closed:** 2026-12-03

---

### R-041 · Company brain, batch 3: pricing, pivot or persevere, first hires

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 45). Freeze recall claims first
(experiments/company-recall/memory-3.md). Read The Personal MBA (pricing,
value, revenue), The Lean Startup ch. 8 (pivot or persevere), The Hard Thing
About Hard Things (hiring executives, people first, the Loudcloud/Opsware
turn) and Zero to One ch. 10 (equity, one job each). Find 2025–2026 cases with
public, dated sources on AI pricing, pivots and early hiring; save copies
locally (gitignored). Write cards/people.md with three cards; add sources to
company_audit.py and lookup.py; verify every quote; update SKILL.md; reinstall.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.pricing, company.pivot-or-persevere, company.first-hires); file named for its contents instead of cards/people.md, since pricing is not about people
- experiments/company-recall/memory-3.md (frozen, sha256 in frozen.sha256): 21/21 found
- sources added to company_audit.py and lookup.py (pmba, hard, fin-facts, cursor-pricing-2025, tc-melius, tc-fde-2026); verified.tsv (35 quotes); SKILL.md, BRANCHES.md, README updated; skill reinstalled
- agents/shared/findings.md → [R-041]

**Closed:** 2026-12-04

---

### R-042 · Company brain, batch 4: what not to build, raise or bootstrap

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 46). Recall frozen in
experiments/company-recall/memory-4.md. Read Theory of Constraints (focusing
steps, policy constraints), The 80/20 Principle (unprofitable tail,
simplicity), The Personal MBA (bootstrapping, financing, sufficiency), Zero to
One (power law) and The Hard Thing About Hard Things (raising at Loudcloud).
Find 2025–2026 cases with dated public sources: startups whose product a model
provider or platform absorbed, or that chose not to build a part; record
seed rounds and bootstrapped companies. Save copies locally (gitignored).
Write cards/focus-and-money.md with two cards; add sources to
company_audit.py and lookup.py; verify every quote; update SKILL.md; reinstall.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.what-not-to-build, company.raise-or-bootstrap)
- experiments/company-recall/memory-4.md (frozen): 16/17 supported, 1 partly
- sources added to company_audit.py and lookup.py (goal, koch, tc-ai-graveyard, tc-base44, wix-base44, wiki-thinking-machines); verified.tsv (49 quotes); SKILL.md, BRANCHES.md, README updated; skill reinstalled
- agents/shared/findings.md → [R-042]

**Closed:** 2026-12-04

---

### R-043 · Company brain: deciding under uncertainty

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 47). Recall frozen in
experiments/company-recall/memory-5.md. Read Thinking, Fast and Slow (planning
fallacy and outside view, premortem, entrepreneurs' optimism, conditions for
valid intuition), Thinking in Systems (delays, system traps, leverage points)
and The Great Mental Models (inversion, second-order thinking, map and
territory). Find 2025–2026 measured evidence on building with AI (controlled
studies, large surveys) with dated public sources; save copies locally
(gitignored). Write cards/deciding.md with two or three decide.* cards; add
sources to company_audit.py and lookup.py; verify every quote; update
SKILL.md; reinstall.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.trust-your-estimate, decide.feedback-and-delays, decide.circle-of-competence)
- experiments/company-recall/memory-5.md (frozen): 23/23 found, most by topic
- sources added to company_audit.py and lookup.py (tfs, tis, gmm, metr-2025, metr-2026, dora-2025, wiz-moltbook, nvd-lovable); verified.tsv (68 quotes); SKILL.md, BRANCHES.md, README updated; skill reinstalled
- agents/shared/findings.md → [R-043]

**Closed:** 2026-12-04

---

### R-044 · Coding-styles brain: testing branch

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 50). Read Clean Code ch. 9, GOOS (mocking chapters,
"listening to the tests"), Working Effectively with Legacy Code (seams,
characterization tests, sprout and wrap, what a unit test is), Extreme
Programming Explained (test-first), the QuickCheck paper (Claessen & Hughes,
ICFP 2000) and Fowler's "Mocks Aren't Stubs" (both fetched free, kept local).
Write coding-styles-brain/cards/testing.md with four style.* cards in the
existing format; add sources to style_audit.py and lookup.py; verify quotes;
update SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.test-first, style.mocks-or-real, style.changing-untested-code, style.examples-or-properties)
- experiments/coding-recall/memory-testing.md (frozen): 23/24 found, 1 correctly flagged as doubtful
- style_audit.py and lookup.py sources (goos, welc, quickcheck, fowlermocks); verified.tsv (55); SKILL.md updated; skill reinstalled
- agents/shared/findings.md → [R-044]

**Closed:** 2026-12-04

---

### R-045 · System-design brain: web-app security checklist (OWASP Cheat Sheets)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 51). Read the OWASP Cheat Sheets fetched to
agents/researcher/findings/web-sources/owasp-cs/ (Authorization, IDOR,
Secrets Management, Password Storage, Session Management, Authentication, SQL
Injection, XSS, File Upload, Logging). Write system-design-brain/cards/websec.md
in the brain's card format (phase security; ask, drives, branches with
section references, skip when, sourced story, source with [doc key] and
section, one evidence quote). Copy sources to the skill's sources/, add WEB
entries and source-urls.tsv rows, run audit.py, update SKILL.md, reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (6 cards); sources/owasp-cs-*.txt, sec-wiz-moltbook.txt, sec-nvd-lovable.txt (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (333 rows); SKILL.md; skill reinstalled
- experiments/security-recall/memory.md (frozen): 20/21, 1 partly
- agents/shared/findings.md → [R-045]

**Closed:** 2026-12-04

---

### R-046 · System-design brain: database depth

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 52). Read High Performance MySQL 3rd ed. (profiling,
indexing, InnoDB primary keys, schema types, ALTER TABLE, LIMIT/OFFSET, backups),
SQL Cookbook 2nd ed. and SQL Queries for Mere Mortals 3rd ed. (NULL behaviour).
Write system-design-brain/cards/db.md in the brain's format with page-cited
sources; register the books in lookup.py (BOOKS with page offsets); run
audit.py; update SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (hpm.measure-response-time, hpm.composite-index-order, hpm.random-primary-keys, hpm.blocking-schema-changes, hpm.deep-offset-pagination, sqlc.not-in-with-nulls); lookup.py BOOKS (hpm, sqlc); verified.tsv (339); SKILL.md; skill reinstalled
- experiments/db-recall/memory.md (frozen): 11/12 checked found, 1 partly, 4 unchecked
- agents/shared/findings.md → [R-046]

**Closed:** 2026-12-04

---

### R-047 · System-design brain: flow and delivery

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 53). Read Toyota Production System (overproduction,
autonomation, five whys, kanban rules), The Phoenix Project (four types of
work, the wait-time formula, the constraint, WIP) and The Art of Agile
Development 1st ed. ("done done", slack). Write system-design-brain/cards/flow.md
with page-cited cards; register the books in lookup.py; run audit.py; update
SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/flow.md (5 cards); lookup.py BOOKS (tps, phoenix, aad); verified.tsv (344); SKILL.md; skill reinstalled
- experiments/flow-recall/memory.md (frozen): 15/16
- agents/shared/findings.md → [R-047]

**Closed:** 2026-12-04

---

### R-048 · System-design brain: infrastructure for a small team

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 54). Read Terraform in Action (state, backends,
secrets in state, refactoring without destroying), Docker Deep Dive (image
layers, multi-stage builds) and Load Balancing with HAProxy (health checks,
timeouts). The local Terraform: Up & Running (1st ed., 2017) extracts as
font-shifted text and cannot be quote-checked, so it is not used. Write
system-design-brain/cards/infra.md; register the books; run audit.py; update
SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (4 cards); lookup.py BOOKS (tia, dd, ha); verified.tsv (348); SKILL.md; skill reinstalled
- experiments/infra-recall/memory.md (frozen): 6 of 8 checked found, 2 partly, 7 unchecked
- agents/shared/findings.md → [R-048]

**Closed:** 2026-12-04

---

### R-049 · Company brain: leading the first team

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 55). Read The Five Dysfunctions of a Team (the
model section) and Turn the Ship Around! (leader-leader, "I intend to",
competence and clarity). Trillion Dollar Coach is a 6-page excerpt locally;
use only if it holds a needed passage. Fetch Gallup's State of the Global
Workplace 2025 (public pages). Write company-brain/cards/team.md; add
sources to company_audit.py and lookup.py; verify quotes; update SKILL.md;
reinstall.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.team-trust-and-conflict, company.give-control); sources in company_audit.py and lookup.py (five, ship, gallup-2025, anthropic-agents); verified.tsv (74); SKILL.md; skill reinstalled
- experiments/company-recall/memory-6.md (frozen)
- agents/shared/findings.md → [R-049]

**Closed:** 2026-12-04

---

### R-050 · System-design brain: infrastructure part 2 (Kubernetes probes and resources; CI security)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Write cards on liveness versus readiness and on requests and limits from
Kubernetes: Up and Running (2nd ed.), and on pinning, token permissions,
script injection and self-hosted runners from GitHub Docs' secure-use page
for Actions; register sources; audit; update SKILL.md, BRANCHES.md, README.

**Process note:** this ticket and its card were opened after the work had
started (recall frozen and sources read first), which breaks the rule that
work begins only with a ticket open. Recorded here rather than back-dated.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (kur.liveness-vs-readiness, kur.requests-and-limits, gha.pin-and-least-privilege); sources/gh-secure-use.txt (gitignored); lookup.py; source-urls.tsv; verified.tsv (351); SKILL.md; skill reinstalled
- experiments/infra-recall/memory-2.md (frozen): KU1, KU2, GH1, GH2, GH3, GH6 found; GH4 (pull_request_target) on a separate page, unchecked; GH5 (OIDC) named on the page; KU3, KU4 not checked
- agents/shared/findings.md → [R-050]

**Closed:** 2026-12-04

---

### R-051 · System-design brain: ML project hygiene (Géron)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 57). Read Hands-On Machine Learning 2nd ed. on the
test set and data snooping, stratified sampling, skewed classes and accuracy,
data mismatch and the train-dev set, and monitoring for decay. Write
system-design-brain/cards/ml.md; register the book; run audit.py; update
SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/ml.md (geron.test-set-before-looking, geron.accuracy-on-skewed-classes, geron.models-rot); lookup.py BOOKS (geron); verified.tsv (354); SKILL.md; skill reinstalled
- experiments/ml-recall/memory.md (frozen): 6 checked claims found (snooping, stratified, skew, rot, mismatch, edition); 3 unchecked
- agents/shared/findings.md → [R-051]

**Closed:** 2026-12-04

---

### R-052 · System-design brain: networking for app builders (Kurose & Ross)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 58). Read Kurose & Ross 7th ed. on non-persistent
versus persistent HTTP round trips, DNS caching and TTL, and traffic intensity
and queueing delay. Write system-design-brain/cards/net.md; register the book;
audit; update SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/net.md (kurose.round-trips, kurose.dns-caching, kurose.traffic-intensity); lookup.py BOOKS (kurose); verified.tsv (357); SKILL.md; skill reinstalled
- experiments/net-recall/memory.md (frozen): 4 checked claims found; 3 unchecked
- agents/shared/findings.md → [R-052]

**Closed:** 2026-12-04

---

### R-053 · Company brain: structure the problem; three-point estimates

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 59). Read Cracked It! (TOSCA, issue trees, the
hypothesis-driven route and confirmation bias), Problem Solving 101 if it adds
a point, and The Clean Coder (PERT estimates, saying no). Append two decide.*
cards to company-brain/cards/deciding.md; register sources; verify; update
SKILL.md; reinstall.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.state-the-problem-first, decide.three-point-estimate); sources ci, coder in company_audit.py and lookup.py; verified.tsv (79); SKILL.md; skill reinstalled
- experiments/company-recall/memory-7.md (frozen): TOSCA, confirmation bias in hypothesis-driven solving, "try" as commitment, PERT formula and Delphi found; 4S, MECE, pyramid and Problem Solving 101 claims not checked
- agents/shared/findings.md → [R-053]

**Closed:** 2026-12-04

---

### R-054 · System-design brain: cloud account basics; rate limiting at the edge

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 60). Read Practical Cloud Security's sections on
multi-factor authentication and shared responsibility, and the NGINX books'
limit_req sections. Append cards to system-design-brain/cards/infra.md;
register the books; audit; update SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (pcs.mfa-for-privileged-access); lookup.py BOOKS (pcs); verified.tsv (358); SKILL.md; skill reinstalled
- Not carded: rate limiting; both local NGINX books (Apress From Beginner to Pro; Corona 2015) only list the limit_req module. Logged as a proposed branch needing a source.
- experiments/infra-recall/memory-3.md (frozen): PC1 (shared responsibility, topic found) and the MFA points found; PC2's "root account" wording not in the excerpt; NG1–NG4 not checkable from these books
- agents/shared/findings.md → [R-054]

**Closed:** 2026-12-04

---

### R-055 · System-design brain: requirements as specification (Podeswa)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 61). Read The Agile Guide to Business Analysis and
Planning on acceptance criteria (Given-When-Then), story splitting and MVP
planning. Write system-design-brain/cards/req.md; register the book; audit;
update SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/req.md (podeswa.acceptance-criteria-first); lookup.py BOOKS (podeswa); verified.tsv (359); SKILL.md; skill reinstalled
- Not carded: story splitting and story maps; the local copy has only the early chapters
- experiments/req-recall/memory.md (frozen): PO1 (INVEST, topic), PO2 (Gherkin, ATDD), PO4 (MVP, story map, topic), PO5 (Definition of Ready, topic) found; PO3, PO6, PO7 not checkable in the partial copy
- agents/shared/findings.md → [R-055]

**Closed:** 2026-12-04

---

### R-056 · System-design brain: payment webhooks, idempotency keys, email sender rules

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 62). Read Stripe's "Receive events in your webhook
endpoint" and "Idempotent requests" pages and Google's "Email sender
guidelines" (saved in agents/researcher/findings/web-sources/payments-email/).
Write system-design-brain/cards/pay.md; copy sources; add WEB entries and URL
rows; audit; update SKILL.md, BRANCHES.md, README; reinstall.

**Process note:** sources fetched before this ticket was opened; see Card 62.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.webhook-events, pay.idempotency-keys, mail.sender-requirements); sources/stripe-*.txt, google-senders.txt (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (362); SKILL.md; skill reinstalled
- experiments/payments-recall/memory.md (frozen with a contamination note): clean claims SW4, SI1, SI2, GS2 found; GS1 partly ("ideally below 0.1%" not on the page); SW1–SW3 not counted (seen before writing)
- agents/shared/findings.md → [R-056]

**Closed:** 2026-12-04

---

### R-057 · System-design brain: Core Web Vitals and WCAG 2.2

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 63). Fetch web.dev's "Web Vitals" page and W3C's
"What's new in WCAG 2.2" and WCAG 2.2 Understanding pages for contrast and
target size into agents/researcher/findings/web-sources/webq/. Write
system-design-brain/cards/webq.md; copy sources; WEB entries; URL rows; audit;
update SKILL.md, BRANCHES.md, README; reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/webq.md (webq.core-web-vitals, webq.accessibility-baseline); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (364); SKILL.md; skill reinstalled
- experiments/webq-recall/memory.md (frozen): CW1 thresholds, CW2, WC2, WC3, WC4 found; INP date partly (page says 2024, not March); CW3, WC1 unchecked
- agents/shared/findings.md → [R-057]

**Closed:** 2026-12-04

### R-058 · System-design brain: choosing and installing dependencies

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 64). Fetch arXiv 2406.10279 (HTML), Cox's
"Our Software Dependency Problem" (research.swtch.com/deps), npm's `npm ci`
page, pip's "Secure installs" page and NVD's CVE-2024-3094 record (API JSON)
into agents/researcher/findings/web-sources/deps/, one folder per source,
parsed with `python3 -I`. Write system-design-brain/cards/deps.md (2–3
cards); copy sources to system-design-brain/sources/; WEB entries; URL rows;
audit; update SKILL.md, BRANCHES.md, README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/deps.md (deps.invented-packages, deps.inspect-before-adopting, deps.install-what-you-reviewed); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (367); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/deps-recall/memory.md (frozen): 9 of 11 fully supported, 2 partly
- agents/shared/findings.md → [R-058]

**Closed:** 2026-12-04

### R-059 · System-design brain: HTTP caching of personal responses and static assets

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 65). Fetch RFC 9111 (plain text from
rfc-editor.org) and MDN's "HTTP caching" guide into
agents/researcher/findings/web-sources/http/, one folder per source, parsed
with `python3 -I`. Write system-design-brain/cards/http.md (two cards); copy
sources; WEB entries; URL rows; audit; update SKILL.md, BRANCHES.md, README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/http.md (http.personal-responses-not-shared, http.versioned-static-assets); sources (gitignored, incl. Valve's 2015 statement); lookup.py WEB; source-urls.tsv; verified.tsv (369); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/http-recall/memory.md (frozen): 9 of 9 supported
- agents/shared/findings.md → [R-059]

**Closed:** 2026-12-04

### R-060 · System-design brain: TLS certificate lifetimes and HTTPS-only

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 66). Fetch the CA/Browser Forum's ballot SC-081
page, Let's Encrypt's posts on 45-day certificates and on ending expiration
emails, MDN's Strict-Transport-Security reference and hstspreload.org into
agents/researcher/findings/web-sources/tls/, one folder per source, parsed
with `python3 -I`. Write system-design-brain/cards/tls.md (two cards); copy
sources; WEB entries; URL rows; audit; update SKILL.md, BRANCHES.md, README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/tls.md (tls.automate-certificate-renewal, tls.https-only); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (371); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/tls-recall/memory.md (frozen): 7 of 8 supported, 1 partly (intermediate 200/100-day steps not on the saved ballot page); missed the 64-day step and hstspreload.org's advice against preloading
- agents/shared/findings.md → [R-060]

**Closed:** 2026-12-04

### R-061 · System-design brain: cloud budgets alert, they do not stop spending

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 67). Fetch Google Cloud's "Create, edit, or delete
budgets and budget alerts" and "Disable billing usage with notifications"
pages and AWS's Budgets overview and budget actions pages into
agents/researcher/findings/web-sources/cost/, one folder per source, parsed
with `python3 -I`. Write system-design-brain/cards/cost.md (one or two
cards); copy sources; WEB entries; URL rows; audit; update SKILL.md,
BRANCHES.md (rate limiting at the edge: covered by sdi.rate-limit-distributed,
bl.quota-experience, sre.load-controls-interact, llm.unbounded-consumption),
README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/cost.md (cost.budget-is-not-a-cap); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (372); SKILL.md; BRANCHES.md (rate limiting at the edge marked covered); README; skill reinstalled
- experiments/cost-recall/memory.md (frozen): 4 of 5 supported, 1 partly; missed Google's spend cap budgets and AWS AI budgets that block Bedrock
- agents/shared/findings.md → [R-061]

**Closed:** 2026-12-04

### R-062 · System-design brain: GDPR duties (breach clock, processors, requests)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 68). Fetch the GDPR's English HTML from EUR-Lex
(CELEX 32016R0679) into agents/researcher/findings/web-sources/gdpr/eurlex/,
parsed with `python3 -I`. Write system-design-brain/cards/privacy.md (two
cards: breach clock; processors and data-subject requests); save the text as
sources/privacy-gdpr.txt with one "## Article N" heading per article so the
audit can check sections; WEB entry; URL row; audit; update SKILL.md,
BRANCHES.md, README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/privacy.md (privacy.breach-72-hours, privacy.processors-and-requests); sources/privacy-gdpr.txt (gitignored; "## Article N" sections; EUR-Lex returned an empty 202 bot check, so the text is legislation.gov.uk's "as adopted" copy); lookup.py WEB; source-urls.tsv; verified.tsv (374, both "in the cited section"); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/gdpr-recall/memory.md (frozen): 8 of 8 supported
- agents/shared/findings.md → [R-062]

**Closed:** 2026-12-04

### R-063 · System-design brain: EU AI Act transparency duties

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 69). Fetch the European Commission's AI Act policy
page and, since EUR-Lex refuses automated requests, the text of Articles 50,
99 and 113 from a public reproduction (artificialintelligenceact.eu), into
agents/researcher/findings/web-sources/aiact/, one folder per source, parsed
with `python3 -I`. Check the Commission page for the status of any amending
proposal. Write one card (cards/aiact.md); save sources with "## Article N"
sections; WEB entries; URL rows; audit; update SKILL.md, BRANCHES.md,
README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/aiact.md (aiact.tell-users-and-mark-outputs); sources/aiact-text.txt ("## Article N" sections) and aiact-ec.txt (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (375, "in the cited section"); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/aiact-recall/memory.md (frozen): 7 of 9 supported, 2 partly (the Omnibus was adopted, not only proposed; Annex I high-risk moved from 2027 to 2028)
- agents/shared/findings.md → [R-063]

**Closed:** 2026-12-04

### R-064 · System-design brain: password rules and passkeys (NIST SP 800-63B-4)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 70). Fetch NIST SP 800-63B-4 (HTML, pages.nist.gov)
into agents/researcher/findings/web-sources/nist/, parsed with `python3 -I`.
Write one card (websec.password-rules-and-passkeys) appended to
system-design-brain/cards/websec.md; save the source with "## " section
headings; WEB entry; URL row; audit; update SKILL.md, BRANCHES.md, README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.password-rules-and-passkeys, appended); sources/websec-nist-63b.txt (gitignored, "## " sections); lookup.py WEB; source-urls.tsv; verified.tsv (376, "in the cited section"); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/nist-recall/memory.md (frozen): 8 of 9 supported, 1 partly (passkeys at AAL2 not stated in the sections read)
- agents/shared/findings.md → [R-064]

**Closed:** 2026-12-04

### R-065 · System-design brain: card-payment scope (PCI DSS)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 71). Fetch Stripe's "Integration security guide"
(docs.stripe.com/security/guide) and the PCI SSC blog post on SAQ A updates
(January 2025) into agents/researcher/findings/web-sources/pci/, one folder
per source, parsed with `python3 -I`. Write one card (pay.card-data-scope)
appended to system-design-brain/cards/pay.md; copy sources; WEB entries; URL
rows; audit; update SKILL.md, BRANCHES.md, README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.card-data-scope, appended); sources (gitignored; the docs page named in the ticket no longer carries the SAQ table, so Stripe's "A guide to PCI compliance" was added); lookup.py WEB; source-urls.tsv; verified.tsv (377); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/pci-recall/memory.md (frozen): 5 of 5 checkable claims supported; PC4 (raw card API must be enabled) not covered by the saved pages
- agents/shared/findings.md → [R-065]

**Closed:** 2026-12-04

### R-066 · Company brain: search as a channel when AI summaries take the click

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 72). Fetch Pew Research Center's short read of
22 July 2025 on AI summaries and clicks, Google's August 2025 blog post on
clicks from AI in Search, and Google Search Central's "AI features and your
website" into agents/researcher/findings/web-sources/company/batch7/, one
folder per source, parsed with `python3 -I`; find the "Permission" pages in
The Personal MBA (key pmba). Write one card (company.search-and-ai-answers)
in company-brain/cards/channels.md; add TEXT keys to company-brain/lookup.py
and company_audit.py; audit; update SKILL.md, BRANCHES.md, README; reinstall;
commit and push.

**Blockers:** none

**Artifacts:**

- company-brain/cards/channels.md (company.search-and-ai-answers); sources batch7 and company-brain/sources (gitignored); company-brain/lookup.py TEXT and URL; company_audit.py TEXT; verified.tsv (82 quotes); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-8.md (frozen, hash appended to frozen.sha256): 5 supported, 2 partly (SE6: Search Console inclusion is now an extra requirement; SE8: the Godin credit is not on the page), 1 unchecked (SE7, Google-Extended)
- agents/shared/findings.md → [R-066]

**Closed:** 2026-12-04

### R-067 · Coding-styles brain: comments or self-explaining code

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 73). Read Clean Code ch. 4 (key cleancode,
printed pages) and Refactoring's "Comments" smell (key refactoring, PDF
pages) from the user's library; SICP's preface (existing sicp source); fetch
Knuth's "Literate Programming" (1984, literateprogramming.com PDF) into
agents/researcher/findings/web-sources/coding/knuth/. Write one card
(style.comments) in coding-styles-brain/cards/comments.md; register the
Knuth text key in lookup.py and style_audit.py; audit; update SKILL.md,
BRANCHES.md, README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/comments.md (style.comments); sources/knuth-literate.txt (gitignored; the first download was truncated, the second complete); lookup.py TEXT and URL; style_audit.py TEXT; verified.tsv (58 quotes); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-comments.md (frozen, frozen-comments.sha256): 10 of 10 supported
- agents/shared/findings.md → [R-067]

**Closed:** 2026-12-04

### R-068 · System-design brain: feature flags (kinds, lifetimes, removal)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 74). Fetch Hodgson's "Feature Toggles (aka Feature
Flags)" (martinfowler.com/articles/feature-toggles.html) and the SEC's order
In the Matter of Knight Capital Americas LLC (Release No. 34-70694, PDF) into
agents/researcher/findings/web-sources/flags/, one folder per source, with
plain curl (if sec.gov refuses plain requests, do not spoof a client; use
the article alone). Parse with `python3 -I`. Write one card (cards/flags.md);
copy sources; WEB entries; URL rows; audit; update SKILL.md, BRANCHES.md,
README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/flags.md (flags.kinds-and-removal); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (378); SKILL.md; BRANCHES.md; README; skill reinstalled
- sec.gov returned 403 to a plain request; no client was spoofed; Wikipedia's account (citing the SEC order) used instead, labelled as secondary
- experiments/flags-recall/memory.md (frozen): 5 supported, 1 partly (loss: Wikipedia $440 million pre-tax, Hodgson $460 million), 2 unchecked (dead code since 2003; no second review and the $12 million fine, both in the SEC order)
- agents/shared/findings.md → [R-068]

**Closed:** 2026-12-04

### R-069 · Coding-styles brain: naming, descriptive or concise

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 75). Read Clean Code ch. 2 (key cleancode,
printed pages) from the user's library; fetch Rob Pike's "Notes on
Programming in C" (doc.cat-v.org/bell_labs/pikestyle) into
agents/researcher/findings/web-sources/coding/pike/, parsed with
`python3 -I`. Write one card (style.naming) appended to
coding-styles-brain/cards/comments.md (retitle the file's heading to cover
names and comments); register the Pike text key in lookup.py and
style_audit.py; audit; update SKILL.md, BRANCHES.md, README; reinstall;
commit and push.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/comments.md (style.naming appended; file retitled "Names, comments and self-explaining code"); sources/pike-notes-c.txt (gitignored); lookup.py TEXT and URL; style_audit.py TEXT; verified.tsv (61 quotes); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-naming.md (frozen, frozen-naming.sha256): 9 of 9 supported
- agents/shared/findings.md → [R-069]

**Closed:** 2026-12-04

### R-070 · System-design brain: app store rules that shape a mobile product

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 76). Fetch Apple's App Store Review Guidelines
(developer.apple.com/app-store/review/guidelines/) and Google Play Console
Help's account-deletion requirements page into
agents/researcher/findings/web-sources/appstore/, one folder per source,
parsed with `python3 -I`. Write one card (cards/appstore.md); copy sources;
WEB entries; URL rows; audit; update SKILL.md, BRANCHES.md, README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/appstore.md (appstore.rules-that-shape-design); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (379); SKILL.md; BRANCHES.md; README; skill reinstalled
- experiments/appstore-recall/memory.md (frozen): 4 supported, 2 partly (AS1 date and AS3 commission not on the page), 1 unchecked (GP2, Play billing page not fetched); missed Apple 5.1.2(i) on third-party AI
- agents/shared/findings.md → [R-070]

**Closed:** 2026-12-04

### R-072 · System-design brain: expand, migrate, contract

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 78). Fetch Sato's "Parallel Change"
(martinfowler.com/bliki/ParallelChange.html) and Stripe's "Online migrations
at scale" (stripe.com/blog/online-migrations) into
agents/researcher/findings/web-sources/migrate/, one folder per source,
parsed with `python3 -I`. Append one card (migrate.expand-contract) to
system-design-brain/cards/db.md; copy sources; WEB entries; URL rows; audit;
add the sources to SKILL.md's "Sources covered" (not the description, per
E-037); BRANCHES.md; README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (migrate.expand-contract, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (380); SKILL.md body "Sources covered" (description unchanged, per E-037); BRANCHES.md; README; skill reinstalled
- experiments/migrate-recall/memory.md (frozen): 7 of 7 supported
- agents/shared/findings.md → [R-072]

**Closed:** 2026-12-04

### R-073 · Company brain: the first sales conversations

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 79). Read The Personal MBA's "Sales" chapter
(key pmba, PDF pages) and Carnegie's How to Win Friends and Influence People
(Entrepreunership folder; new key carnegie, PDF pages) from the user's
library; reuse tc-fde-2026 (batch3) for the 2026 case. Write one card
(company.first-sales) appended to company-brain/cards/channels.md; register
carnegie in company-brain/lookup.py and company_audit.py; audit; update
SKILL.md (description only if it stays within 1,400 characters, per E-037),
BRANCHES.md, README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- company-brain/cards/channels.md (company.first-sales appended; file retitled "channels and the first sales"); carnegie key in company-brain/lookup.py and company_audit.py (PDF pages equal printed pages); verified.tsv (85 quotes); SKILL.md description (within 1,400 characters); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-9.md (frozen, hash in frozen.sha256): 9 of 9 supported
- agents/shared/findings.md → [R-073]

**Closed:** 2026-12-04

### R-074 · System-design brain: scheduled jobs (overlapping, missed, delayed runs)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 80). Fetch kubernetes.io's "CronJob" concept page
and GitHub Docs' "Events that trigger workflows" (schedule section) into
agents/researcher/findings/web-sources/cron/, one folder per source, parsed
with `python3 -I`. Append one card (cron.scheduled-jobs) to
system-design-brain/cards/infra.md; copy sources; WEB entries; URL rows;
audit; add sources to SKILL.md's "Sources covered"; BRANCHES.md; README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (cron.scheduled-jobs, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (381); SKILL.md body (correction 2026-12-04, E-037 follow-up: the description edit did not apply, silently, because the length guard skipped it in R-074 and the target text was then absent in R-075; added in the R-076 follow-up commit with assertions); BRANCHES.md; README; skill reinstalled
- experiments/cron-recall/memory.md (frozen): 6 supported, 1 wrong in detail (CJ3: past 100 missed schedules Kubernetes still starts the most recent run, it does not stop)
- agents/shared/findings.md → [R-074]

**Closed:** 2026-12-04

### R-075 · System-design brain: storing times (instants, wall times, zones)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 81). Fetch W3C's "Working with Time and Time
Zones" (www.w3.org/TR/timezone/) and Jon Skeet's "Storing UTC is not a
silver bullet" (codeblog.jonskeet.uk, 2019) into
agents/researcher/findings/web-sources/time/, one folder per source, parsed
with `python3 -I`. Append one card (time.instants-and-zones) to
system-design-brain/cards/db.md; copy sources; WEB entries; URL rows; audit;
add sources to SKILL.md's "Sources covered"; BRANCHES.md; README; reinstall;
commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (time.instants-and-zones, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (382); SKILL.md body (correction 2026-12-04, E-037 follow-up: the description edit did not apply, silently, because the length guard skipped it in R-074 and the target text was then absent in R-075; added in the R-076 follow-up commit with assertions); BRANCHES.md; README; skill reinstalled
- experiments/time-recall/memory.md (frozen): 6 of 6 supported (TZ3 by Skeet rather than W3C)
- agents/shared/findings.md → [R-075]

**Closed:** 2026-12-04

### R-076 · System-design brain: sending webhooks to customers

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 82). Fetch the Standard Webhooks specification
(raw markdown from github.com/standard-webhooks/standard-webhooks, spec/
standard-webhooks.md) and OWASP's SSRF Prevention Cheat Sheet (raw markdown
from the OWASP CheatSheetSeries repository) into
agents/researcher/findings/web-sources/webhooks/, one folder per source.
Append one card (pay.sending-webhooks) to system-design-brain/cards/pay.md;
copy sources (markdown keeps "## " sections); WEB entries; URL rows; audit;
SKILL.md body; BRANCHES.md (also: incident communication covered by
sre.incident-*); README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.sending-webhooks, appended); sources (gitignored, markdown with "## " sections); lookup.py WEB; source-urls.tsv; verified.tsv (383, "in the cited section"); SKILL.md body and description (within 1,400); BRANCHES.md (incident communication marked covered); README; skill reinstalled
- experiments/webhooks-recall/memory.md (frozen): 7 of 7 supported
- agents/shared/findings.md → [R-076]

**Closed:** 2026-12-04

### R-077 · System-design brain: controlling what search engines index

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 83). Fetch Google Search Central's "Introduction
to robots.txt", "Block Search indexing with noindex" and "Google's common
crawlers" pages into agents/researcher/findings/web-sources/robots/, one
folder per source, parsed with `python3 -I`. Append one card
(webq.indexing-control) to system-design-brain/cards/webq.md; copy sources;
WEB entries; URL rows; audit; SKILL.md body (and description only with an
assertion that the edit applied and stays within 1,400); BRANCHES.md;
README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/webq.md (webq.indexing-control, appended); sources (gitignored; the common-crawlers page no longer describes Google-Extended, so its own page was fetched instead); lookup.py WEB; source-urls.tsv; verified.tsv (384); SKILL.md body and description (asserted, 1,400 or under); BRANCHES.md; README; skill reinstalled
- experiments/robots-recall/memory.md (frozen): 4 supported, 1 partly (RB4: "not supported" confirmed, the 2019 date is not on the page)
- agents/shared/findings.md → [R-077]

**Closed:** 2026-12-04

### R-078 · Coding-styles brain: concurrency, shared memory with locks or messages

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 84). Read SICP §3.4 from coding-styles-brain's
local sicp source; fetch Effective Go (go.dev/doc/effective_go) and
Armstrong's 2003 thesis (erlang.org PDF) into
agents/researcher/findings/web-sources/coding/{go,armstrong}/, parsed with
`python3 -I`. Append one card (style.concurrency) to
coding-styles-brain/cards/core.md; register text keys go and armstrong in
lookup.py and style_audit.py; audit; update SKILL.md (description with an
asserted edit within 1,400), BRANCHES.md, README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.concurrency appended; go and armstrong added to the file's sources); sources/effective-go.txt and armstrong-thesis.txt (gitignored; the first thesis download was truncated and was resumed); lookup.py TEXT and URL; style_audit.py TEXT; verified.tsv (64 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-concurrency.md (frozen, frozen-concurrency.sha256): 8 of 8 supported
- agents/shared/findings.md → [R-078]

**Closed:** 2026-12-04

### R-079 · System-design brain: cookie and tracker consent (EU and UK)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 85). Fetch the EDPB cookie banner taskforce
report (January 2023, PDF), EDPB Guidelines 2/2023 on the technical scope of
Art. 5(3) ePrivacy (final version, PDF) and the UK ICO's guidance on cookies
and the 2025 changes into agents/researcher/findings/web-sources/cookies/,
one folder per source, plain curl, parsed with `python3 -I`. Append one card
(privacy.cookie-consent) to system-design-brain/cards/privacy.md; copy
sources; WEB entries; URL rows; audit; SKILL.md (asserted description edit
within 1,400); BRANCHES.md; README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/privacy.md (privacy.cookie-consent, appended); sources (gitignored; ICO pages returned 403 to plain curl and were not used; the UK rule is cited from the Act itself); lookup.py WEB; source-urls.tsv; verified.tsv (385); SKILL.md body and description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/cookies-recall/memory.md (frozen): 4 supported, 1 partly (CK2: pre-ticked boxes confirmed via GDPR recital 32 in the report, Planet49 not checked), 1 unchecked (CK5, CNIL exemption)
- agents/shared/findings.md → [R-079]

**Closed:** 2026-12-04

### R-080 · System-design brain: application logging, what to record and what never to log

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 86). Fetch OWASP's Logging Cheat Sheet as
markdown from the OWASP CheatSheetSeries repository into
agents/researcher/findings/web-sources/logging/. Append one card
(websec.logging-what-and-what-not) to system-design-brain/cards/websec.md;
copy the source (keeps "## " sections); WEB entry; URL row; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.logging-what-and-what-not, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (386, "in the cited section"); SKILL.md body (description unchanged: "security" already covers it); BRANCHES.md; README; skill reinstalled
- experiments/logging-recall/memory.md (frozen): 4 supported, 1 partly (LG2: the sheet now prefers structured formats such as JSON to sanitising)
- agents/shared/findings.md → [R-080]

**Closed:** 2026-12-04

### R-081 · Coding-styles brain: static or dynamic types

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 87). Fetch Cardelli's "Type Systems" (PDF,
lucacardelli.name), Gao, Bird & Barr's ICSE 2017 paper (PDF, earlbarr.com)
and the "Effective Programs" transcript (raw markdown, matthiasn/
talk-transcripts on GitHub) into agents/researcher/findings/web-sources/
coding/{cardelli,gao,hickeyep}/, parsed with `python3 -I` or pdftotext.
Append one card (style.static-or-dynamic-types) to
coding-styles-brain/cards/functional.md; register text keys; audit; update
SKILL.md (asserted description edit within 1,400), BRANCHES.md, README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/functional.md (style.static-or-dynamic-types appended; sources added to the file header); sources (gitignored); lookup.py TEXT and URL; style_audit.py TEXT; verified.tsv (67 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-types.md (frozen, frozen-types.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-081]

**Closed:** 2026-12-04

### R-082 · System-design brain: keyword search inside the product

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 88). Fetch PostgreSQL's current documentation
pages textsearch-intro, textsearch-controls, textsearch-indexes,
textsearch-tables and pgtrgm into
agents/researcher/findings/web-sources/search/, one folder per page, parsed
with `python3 -I`. Append one card (search.keyword-search-in-product) to
system-design-brain/cards/db.md; copy sources; WEB entries; URL rows; audit;
SKILL.md body (asserted description edit if any); BRANCHES.md (also: backups
covered by bsrs.restore-from-loss and bsrs.disaster-readiness); README;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (search.keyword-search-in-product, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (387); SKILL.md body and description (asserted, within 1,400); BRANCHES.md (tested backups marked covered); README; skill reinstalled
- experiments/search-recall/memory.md (frozen): 6 of 6 supported
- agents/shared/findings.md → [R-082]
- note: the first close-out commit (c791621) went out without these closures because a failed length assertion stopped only the Python step, not the shell chain; completed in a follow-up commit

**Closed:** 2026-12-04

### R-083 · System-design brain: issuing API keys to customers

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 89). Fetch GitHub's blog post "Behind GitHub's new
authentication token formats", GitHub Docs' "Secret scanning partner
program" page and OWASP API Security Top 10 2023 API2 (markdown from the
OWASP/API-Security repository) into
agents/researcher/findings/web-sources/apikeys/, one folder per source,
parsed with `python3 -I`. Append one card (websec.issuing-api-keys) to
system-design-brain/cards/websec.md; copy sources; WEB entries; URL rows;
audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and push. Chain
close-out steps with && so a failed assertion stops the commit.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.issuing-api-keys, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (388); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/apikeys-recall/memory.md (frozen): 4 of 4 supported
- agents/shared/findings.md → [R-083]

**Closed:** 2026-12-04

### R-084 · System-design brain: SMS verification abuse (SMS pumping)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 90). Fetch Twilio's documentation on preventing
toll fraud / SMS pumping (Verify docs and the Messaging "SMS pumping" help
page) into agents/researcher/findings/web-sources/sms/, one folder per
source, plain curl, parsed with `python3 -I`. Append one card
(websec.sms-pumping) to system-design-brain/cards/websec.md; copy sources;
WEB entries; URL rows; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.sms-pumping, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (389); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/sms-recall/memory.md (frozen): 2 supported, 1 partly (SP1: the name "artificially inflated traffic" is not on the pages)
- agents/shared/findings.md → [R-084]

**Closed:** 2026-12-04

### R-085 · System-design brain: text for many languages (encoding, names, plurals)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 91). Fetch W3C's "Choosing & applying a character
encoding" and "Personal names around the world" and Unicode CLDR's plural
rules page into agents/researcher/findings/web-sources/i18n/, one folder per
source, parsed with `python3 -I`. Append one card (webq.text-for-many-languages)
to system-design-brain/cards/webq.md; copy sources; WEB entries; URL rows;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/webq.md (webq.text-for-many-languages, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (390); SKILL.md body and description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/i18n-recall/memory.md (frozen): 3 supported, 1 partly (IN4: six categories confirmed, per-language counts not on the page), 1 unchecked (IN5, MessageFormat not mentioned; the card marks that advice [inferred])
- agents/shared/findings.md → [R-085]

**Closed:** 2026-12-04

### R-086 · System-design brain: serving user-uploaded files safely

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 92). Fetch Google's "Content hosting for the
modern web" (security.googleblog.com, 2012), MDN's X-Content-Type-Options and
Content-Disposition reference pages and AWS's "Sharing objects with presigned
URLs" into agents/researcher/findings/web-sources/serving/, one folder per
source, parsed with `python3 -I`. Append one card (websec.serving-user-files)
to system-design-brain/cards/websec.md; copy sources; WEB entries; URL rows;
audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.serving-user-files, appended); sources (gitignored; the Google post's body was not in the generic text extraction and was taken from the raw HTML); lookup.py WEB; source-urls.tsv; verified.tsv (391); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/serving-recall/memory.md (frozen): 4 supported, 1 partly (UC5: anyone-with-the-link and temporary-credential expiry are not on the saved page)
- agents/shared/findings.md → [R-086]

**Closed:** 2026-12-04

### R-087 · Coding-styles brain: inheritance or composition

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 93). From Refactoring (key refactoring, PDF pages
equal printed: Refused Bequest p. 71, Replace Inheritance with Delegation
pp. 287–289, Replace Delegation with Inheritance p. 290) and Effective Go's
"Embedding" section (key go), append one card (style.inheritance-or-composition)
to coding-styles-brain/cards/core.md; audit; SKILL.md (asserted description
edit within 1,400); BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Process note:** opened after Refactoring pp. 287–290 and the Effective Go
embedding section had already been read; no ticket or card existed at that
point, and no recall file was frozen first, so this card has no recall
measurement. Recorded rather than back-dated (as with R-050 and R-056).

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.inheritance-or-composition appended); verified.tsv (70 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- no recall file (see process note)
- agents/shared/findings.md → [R-087]

**Closed:** 2026-12-04

### R-088 · Company brain: hearing the brutal facts (Good to Great)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 94). Read Good to Great's chapter 4 "Confront the
Brutal Facts (Yet Never Lose Faith)" (Philosoph folder; new key g2g, check
the PDF-to-printed page offset) after freezing recall. Reuse tc-ai-graveyard
(batch4) for 2026 cases. Append one card (decide.hear-the-brutal-facts) to
company-brain/cards/deciding.md; register g2g in company-brain/lookup.py and
company_audit.py; audit; SKILL.md (asserted description edit within 1,400);
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.hear-the-brutal-facts appended; g2g added to sources); g2g key (PDF pages, offset 0) in company-brain/lookup.py and company_audit.py; verified.tsv (88 quotes); SKILL.md description (asserted, within 1,400; two phrases shortened to fit); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-10.md (frozen, hash in frozen.sha256): 5 of 5 supported
- the excluded company named in the same TechCrunch paragraph is not quoted or mentioned
- agents/shared/findings.md → [R-088]

**Closed:** 2026-12-04

### R-089 · System-design brain: children's data and age checks

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 95). Fetch the Federal Register final rule
2025-05904 (raw text via the Federal Register API) and the relevant sections
of the UK Online Safety Act 2023 from legislation.gov.uk (Ofcom's pages
returned 403 to plain curl) into
agents/researcher/findings/web-sources/children/, parsed with `python3 -I`.
Append one card (privacy.children-and-age-checks) to
system-design-brain/cards/privacy.md; copy sources; WEB entries; URL rows;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/privacy.md (privacy.children-and-age-checks, appended); sources (gitignored; the Federal Register full text returned a bot check and Ofcom returned 403, neither worked around; text from govinfo.gov and legislation.gov.uk); lookup.py WEB; source-urls.tsv; verified.tsv (392); SKILL.md body and description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/children-recall/memory.md (frozen): 7 of 7 supported; Ofcom's July 2025 enforcement date not verified, so not on the card
- agents/shared/findings.md → [R-089]

**Closed:** 2026-12-04

### R-090 · Coding-styles brain: fail fast or program defensively

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 96). After freezing recall, read The Pragmatic
Programmer sections "Design by Contract", "Dead Programs Tell No Lies",
"Assertive Programming" and "When to Use Exceptions" (Software Engineering
folder; add key pragprog with printed-page offset 25 to coding-styles-brain/
lookup.py and style_audit.py) and Armstrong §4.3–4.4 (saved). Append one card
(style.fail-fast) to coding-styles-brain/cards/core.md; audit; SKILL.md
(asserted description edit within 1,400); BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.fail-fast appended; pragprog added to sources); pragprog key (offset 25) in coding-styles-brain/lookup.py and style_audit.py; verified.tsv (73 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-failfast.md (frozen, frozen-failfast.sha256): 5 of 5 supported
- agents/shared/findings.md → [R-090]

**Closed:** 2026-12-04

### R-091 · Company brain: paying and motivating the first people (Drive)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 98). After freezing recall, read Drive (Philosoph
folder; new key drive, PDF pages) on if-then rewards, the seven deadly flaws,
baseline rewards and autonomy; fetch Kuvaas & Ding's 2025 preprint from
selfdeterminationtheory.org into agents/researcher/findings/web-sources/
company/batch8/ (plain curl, pdftotext). Append one card
(company.pay-and-motivation) to company-brain/cards/team.md; register keys;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.pay-and-motivation appended); drive key (PDF pages) and kuvaas-2025 text key in company-brain/lookup.py and company_audit.py; sources batch8 and company-brain/sources (gitignored); verified.tsv (91 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-11.md (frozen, hash in frozen.sha256): 5 supported, 1 partly (DR5: Atlassian's FedEx Days and 20 percent time confirmed; the "four Ts" and Google's 20 percent not checked)
- one WebSearch (standard) used to find 2025 evidence; the preprint's search snippet was seen before recall was frozen and is excluded from the test
- agents/shared/findings.md → [R-091]

**Closed:** 2026-12-04

### R-092 · System-design brain: normalise or denormalise the schema

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 99). After freezing recall, read Fundamentals of
Database Systems 7E chapter 14 (Databases folder; new BOOKS key fds with the
PDF-to-printed offset found from the pages) on the informal design
guidelines, anomalies, normal forms and denormalisation. Append one card
(fds.normalise-or-denormalise) to system-design-brain/cards/db.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained with
&&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (fds.normalise-or-denormalise, appended); BOOKS key fds (offset 31) in lookup.py; verified.tsv (393; the first evidence quote failed the audit on a footnote marker and was shortened); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/db-recall/memory-4.md (frozen, hash appended to frozen.sha256): 4 supported, 1 unchecked (NF3, normal-form definitions not read)
- agents/shared/findings.md → [R-092]

**Closed:** 2026-12-04

### R-093 · Company brain: one-on-ones with the first team (Managing Humans)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 100). After freezing recall, read Managing Humans'
one-on-one chapter (Software Project Management folder; new key lopp, PDF
pages) and reuse gallup-2025 (batch6). Append one card (company.one-on-ones)
to company-brain/cards/team.md; register lopp; audit; SKILL.md (asserted
description edit within 1,400); BRANCHES.md; README; reinstall; commit and
push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.one-on-ones appended); lopp key (PDF pages) in company-brain/lookup.py and company_audit.py; verified.tsv (94 quotes); SKILL.md description (asserted, within 1,400; three phrases shortened to fit); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-12.md (frozen, hash in frozen.sha256): 5 of 5 supported
- agents/shared/findings.md → [R-093]

**Closed:** 2026-12-04

### R-094 · System-design brain: turning text into index terms (IIR ch. 2)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 101). After freezing recall, read Introduction to
Information Retrieval chapter 2 (key ir; check its page offset in lookup.py)
on tokenisation, stop words, normalisation, case folding, stemming and
lemmatisation. Append one card (ir.index-terms) to the file holding the ir.*
cards; audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/ir.md (ir.index-terms, appended); verified.tsv (394); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/search-recall/memory-2.md (frozen, hash in frozen.sha256): 4 supported, 1 partly (IR4: morphologically rich languages not checked)
- agents/shared/findings.md → [R-094]

**Closed:** 2026-12-04

### R-095 · System-design brain: AI agents optimise the measure, not the intent

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 102). After freezing recall, read AIMA 3E chapter
2 on performance measures (Artificial Intelligence folder; new BOOKS key aima
with its offset) and fetch METR's "Recent Frontier Models Are Reward Hacking"
(metr.org, June 2025) into agents/researcher/findings/web-sources/agents/,
parsed with `python3 -I`. Write one card (aima.measure-not-intent) in a new
cards/agents.md; register keys; audit; SKILL.md (asserted description edit
within 1,400); BRANCHES.md; README; reinstall; commit and push, chained with
&&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/agents.md (new; aima.measure-not-intent); BOOKS key aima (offset 19) and WEB key agents-metr-reward-hacking in lookup.py; source (gitignored); source-urls.tsv; verified.tsv (395); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/agents-recall/memory.md (frozen): 5 supported, 1 unchecked (AA3, PEAS)
- agents/shared/findings.md → [R-095]

**Closed:** 2026-12-04

### R-096 · Company brain: interviewing engineers when candidates have AI

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 103). After freezing recall, read Cracking the
Coding Interview's "Behind the Scenes" and "The Flawed Process" sections
(Interviews folder; new key ctci, PDF pages) and fetch the Lex Fridman
podcast transcript with Sundar Pichai (lexfridman.com; Axios returned 403)
into agents/researcher/findings/web-sources/company/batch8/. Append one card
(company.interviewing-with-ai) to company-brain/cards/money-and-people.md;
register keys; audit; SKILL.md (move or trim text to stay within 1,400,
asserted); BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.interviewing-with-ai appended); ctci key (PDF pages) and lex-pichai-2025 text key in company-brain/lookup.py and company_audit.py; sources (gitignored); verified.tsv (96 quotes); SKILL.md description (asserted, within 1,400; one phrase shortened, book title not added to the list to fit); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-13.md (frozen, hash in frozen.sha256): 2 supported, 1 partly (CC3), 1 unchecked (CC4)
- one WebSearch (standard) used; Axios returned 403 and was not used; the podcast transcript is the primary source
- agents/shared/findings.md → [R-096]

**Closed:** 2026-12-04

### R-097 · Coding-styles brain: pass dependencies in or reach for them

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 105). After freezing recall, read Clean Code
ch. 11 pp. 154–157 (key cleancode), GOOS on context independence and
object peer stereotypes (key goos) and WELC on singletons and global
dependencies (key welc). Append one card (style.dependencies-in) to
coding-styles-brain/cards/testing.md; audit; SKILL.md (asserted description
edit within 1,400); BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.dependencies-in appended); verified.tsv (76 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-di.md (frozen, frozen-di.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-097]

**Closed:** 2026-12-04

### R-098 · Coding-styles brain: code review (when to approve, how big, how fast)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 106). Fetch Google's eng-practices pages
reviewer/standard.html, developer/small-cls.html, reviewer/speed.html and
reviewer/looking-for.html into agents/researcher/findings/web-sources/coding/
review/, parsed with `python3 -I`; combine into one text file with "## "
sections; register text key review in coding-styles-brain/lookup.py and
style_audit.py. Append one card (style.code-review) to
coding-styles-brain/cards/testing.md; audit; SKILL.md (asserted description
edit within 1,400); BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.code-review appended; source added to the file's header); sources/google-code-review.txt (gitignored, "## " sections); lookup.py TEXT and URL; style_audit.py TEXT; verified.tsv (79 quotes, all "in the cited section"); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-review.md (frozen, frozen-review.sha256): 5 of 5 supported
- agents/shared/findings.md → [R-098]

**Closed:** 2026-12-04

### R-099 · System-design brain: dev/prod parity and disposable processes (Twelve-Factor App)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 107). Fetch 12factor.net pages config,
backing-services, dev-prod-parity, disposability and logs into
agents/researcher/findings/web-sources/twelve/, parsed with `python3 -I`, and
combine into one text with "## " sections. Append one card
(twelve.parity-and-disposability) to system-design-brain/cards/infra.md;
WEB entry; URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (twelve.parity-and-disposability, appended); sources/twelve-factor.txt (gitignored, "## " sections); lookup.py WEB; source-urls.tsv; verified.tsv (396, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/infra-recall/memory-4.md (frozen, hash in frozen.sha256): 5 of 5 supported
- agents/shared/findings.md → [R-099]

**Closed:** 2026-12-04

### R-100 · System-design brain: CORS (which other sites may call your API from a browser)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 108). Fetch MDN's "Cross-Origin Resource Sharing
(CORS)" guide and OWASP's HTML5 Security Cheat Sheet (markdown, OWASP
CheatSheetSeries) into agents/researcher/findings/web-sources/cors/, parsed
with `python3 -I`. Append one card (websec.cors-allow-list) to
system-design-brain/cards/websec.md; WEB entries; URL rows; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.cors-allow-list, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (397, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-4.md (frozen, hash in frozen.sha256): 4 supported, 1 partly (CO4: Vary: Origin appears in MDN's examples, not as a stated rule; the card marks it [inferred])
- agents/shared/findings.md → [R-100]

**Closed:** 2026-12-04

### R-101 · System-design brain: CSRF (requests your users did not mean to send)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 109). Fetch OWASP's CSRF Prevention Cheat Sheet
as markdown from the CheatSheetSeries repository into
agents/researcher/findings/web-sources/csrf/. Append one card
(websec.csrf-defences) to system-design-brain/cards/websec.md; WEB entry;
URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and
push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.csrf-defences, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (398, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-5.md (frozen, hash in frozen.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-101]

**Closed:** 2026-12-04

### R-102 · System-design brain: Content Security Policy

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 110). Fetch OWASP's Content Security Policy Cheat
Sheet as markdown from the CheatSheetSeries repository into
agents/researcher/findings/web-sources/csp/. Append one card
(websec.content-security-policy) to system-design-brain/cards/websec.md;
WEB entry; URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.content-security-policy, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (399, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-6.md (frozen, hash in frozen.sha256): 4 supported, 2 partly (CP4 unsafe-inline and CP5 rollout order not stated as such in the sections read; the rollout step is marked [inferred] on the card)
- agents/shared/findings.md → [R-102]

**Closed:** 2026-12-04

### R-103 · System-design brain: mass assignment (which fields a request may set)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 111). Fetch OWASP's Mass Assignment Cheat Sheet
(markdown, CheatSheetSeries) and API3:2023 (markdown, OWASP/API-Security)
into agents/researcher/findings/web-sources/massassign/. Append one card
(websec.which-fields-a-request-may-set) to system-design-brain/cards/websec.md;
WEB entries; URL rows; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.which-fields-a-request-may-set, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (400, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-7.md (frozen, hash in frozen.sha256): 4 of 4 supported
- agents/shared/findings.md → [R-103]

**Closed:** 2026-12-04

### R-104 · System-design brain: session lifetime (timeouts, renewal, logout)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 112). After freezing recall, re-read the saved
OWASP Session Management Cheat Sheet (system-design-brain/sources/
owasp-cs-session.txt) sections on session ID renewal and expiration. Append
one card (websec.session-lifetime) to system-design-brain/cards/websec.md;
audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.session-lifetime, appended; source already registered as owasp-cs-session); verified.tsv (401, "in the cited section"); SKILL.md body count; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-8.md (frozen, hash in frozen.sha256): 5 of 5 supported, possibly helped by reading the sheet's other sections this morning
- agents/shared/findings.md → [R-104]

**Closed:** 2026-12-04

### R-105 · System-design brain: open redirects (where ?next= may send users)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 113). Fetch OWASP's Unvalidated Redirects and
Forwards Cheat Sheet as markdown into
agents/researcher/findings/web-sources/redirect/. Append one card
(websec.open-redirects) to system-design-brain/cards/websec.md; WEB entry;
URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and
push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.open-redirects, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (402, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-9.md (frozen, hash in frozen.sha256): 3 supported, 1 partly (OR4: the sheet prescribes parser-based validation and rejecting userinfo, not the specific tricks recalled)
- agents/shared/findings.md → [R-105]

**Closed:** 2026-12-04

### R-106 · System-design brain: error responses that leak internals

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 114). Fetch OWASP's Error Handling Cheat Sheet
as markdown into agents/researcher/findings/web-sources/errors/. Append one
card (websec.error-responses) to system-design-brain/cards/websec.md; WEB
entry; URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.error-responses, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (403, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-10.md (frozen, hash in frozen.sha256): 2 supported, 2 partly (reference IDs and disabling debug pages not stated as rules; marked [inferred] on the card)
- agents/shared/findings.md → [R-106]

**Closed:** 2026-12-04

### R-107 · System-design brain: running containers with least privilege

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 115). Fetch OWASP's Docker Security Cheat Sheet
as markdown into agents/researcher/findings/web-sources/docker/. Append one
card (dd.run-least-privilege) to system-design-brain/cards/infra.md (doc
key, so the dd prefix is allowed); WEB entry; URL row; audit; SKILL.md body;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (dd.run-least-privilege, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (404, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/infra-recall/memory-5.md (frozen, hash in frozen.sha256): 6 of 6 supported; not recalled: Docker's iptables rules bypass UFW (rule 5a)
- agents/shared/findings.md → [R-107]

**Closed:** 2026-12-04

### R-108 · System-design brain: third-party scripts on your pages

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 116). Fetch OWASP's Third Party JavaScript
Management Cheat Sheet as markdown into
agents/researcher/findings/web-sources/thirdjs/. Append one card
(websec.third-party-scripts) to system-design-brain/cards/websec.md; WEB
entry; URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.third-party-scripts, appended); sources (gitignored); lookup.py WEB; source-urls.tsv; verified.tsv (405, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-11.md (frozen, hash in frozen.sha256): 2 supported, 1 unchecked (TJ3, SRI limits for changing scripts)
- agents/shared/findings.md → [R-108]

**Closed:** 2026-12-04

### R-109 · System-design brain: JSON Web Tokens, what a verifier must check (RFC 8725)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 117). Fetch RFC 8725 (plain text from
rfc-editor.org) into agents/researcher/findings/web-sources/jwt/. Append one
card (websec.jwt-verification) to system-design-brain/cards/websec.md; WEB
entry; URL row; audit; SKILL.md body; BRANCHES.md; README; reinstall; commit
and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.jwt-verification, appended); sources/jwt-rfc8725.txt (gitignored; section numbers made "## " headings); lookup.py WEB; source-urls.tsv; verified.tsv (406, "in the cited section"); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-12.md (frozen, hash in frozen.sha256): 6 of 6 supported; not recalled: kid injection and jku/x5u SSRF (3.10)
- agents/shared/findings.md → [R-109]

**Closed:** 2026-12-04

### R-110 · Coding-styles brain: optimise up front or measure first

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 118). Read The Pragmatic Programmer "Algorithm
Speed" (key pragprog, printed pp. ~177–182) after freezing recall; use Pike's
rules from the saved notes (key pike). Append one card (style.measure-first)
to coding-styles-brain/cards/simplicity.md; audit; SKILL.md (asserted
description edit within 1,400); BRANCHES.md; README; reinstall; commit and
push, chained with &&.

**Process note:** Pike's five rules were displayed while checking that the
saved text contained them, before this ticket and card existed; the recall
test therefore covers only The Pragmatic Programmer's section.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/simplicity.md (style.measure-first appended; sources noted in the file header); verified.tsv (81 quotes); SKILL.md description (asserted, within 1,400; the writers list shortened as in E-039, with a full "## Sources covered" section added to the body); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-speed.md (frozen, frozen-speed.sha256): 4 of 4 supported for The Pragmatic Programmer; Pike's rules not tested (see process note)
- agents/shared/findings.md → [R-110]

**Closed:** 2026-12-04

### R-111 · System-design brain: GraphQL APIs, query cost and field-level access

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 119). Freeze recall in
experiments/security-recall/memory-13.md (sha256 appended to frozen.sha256)
before fetching. Fetch OWASP "GraphQL Cheat Sheet" (cheatsheetseries,
markdown from the OWASP/CheatSheetSeries repository) into
system-design-brain/sources/ (gitignored), register WEB key graphql-owasp
in lookup.py and a row in source-urls.tsv. Append one card
(websec.graphql-limits) to cards/websec.md; audit; SKILL.md (asserted edit
within 1,400; body "Sources covered"); BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.graphql-limits appended; sources in the file header); lookup.py WEB keys graphql-owasp, graphql-org, graphql-detectify; source-urls.tsv rows; sources/ (gitignored); verified.tsv (407 rows); SKILL.md description (asserted, within 1,400), index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-13.md (frozen, frozen.sha256): 9 of 10 supported across the two sources
- agents/shared/findings.md → [R-111]

**Closed:** 2026-12-04

### R-112 · Coding-styles brain: debugging, patch the symptom or find the cause

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 120). Freeze recall in
experiments/coding-recall/memory-debug.md (frozen-debug.sha256) before
opening any page. Then find and read The Pragmatic Programmer "Debugging"
(key pragprog, offset 25) and Pressman and Maxim, Software Engineering: A
Practitioner's Approach (8th ed., 2014), debugging section (new PDF key
pressman in coding lookup.py and style_audit.py; offset measured from a
printed page). Append style.debugging to coding-styles-brain/cards/testing.md;
audit; SKILL.md (asserted description edit within 1,400; body "Sources
covered"); BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.debugging appended; sources in the file header); lookup.py and style_audit.py PDF key pressman (offset 31); verified.tsv (84 quotes); SKILL.md description (asserted, within 1,400), stale card count corrected, "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-debug.md (frozen, frozen-debug.sha256): 13 of 13 supported
- agents/shared/findings.md → [R-112]

**Closed:** 2026-12-04

### R-113 · System-design brain: OWASP ASVS, which verification level

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 121). Freeze recall in
experiments/security-recall/memory-14.md (sha256 appended to frozen.sha256)
before fetching. Fetch the ASVS 5.0 front matter (preface, "What's new",
"Using the ASVS" with the level definitions) as markdown from the
OWASP/ASVS repository into system-design-brain/sources/ (gitignored);
register WEB key(s) asvs-*; source-urls.tsv rows. Append one card
(websec.asvs-level) to cards/websec.md; audit; SKILL.md (asserted edit
within 1,400; body "Sources covered"); BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.asvs-level appended; sources in the file header); lookup.py WEB keys asvs-front, asvs-what, asvs-cert, asvs-v4; source-urls.tsv rows; sources/ (gitignored); verified.tsv (408 rows); SKILL.md index count and "Sources covered" (no description change: at 1,395 characters it has no room, and "OWASP" is already named); BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-14.md (frozen, frozen.sha256): 8 of 8 supported in substance
- agents/shared/findings.md → [R-113]

**Closed:** 2026-12-04

### R-114 · System-design brain: story maps and splitting work into thin slices

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 122). Freeze recall in
experiments/req-recall/memory-2.md (frozen sha256 file alongside) before
reading. Read Podeswa's story-map pages (key podeswa, cited by PDF page);
fetch with plain curl, if served: Jeff Patton, "The New User Story Backlog
is a Map" (2008); Bill Wake, "INVEST in Good Stories, and SMART Tasks"
(2003); Richard Lawrence / Humanizing Work, story splitting patterns. Save
fetched texts to system-design-brain/sources/ (gitignored), WEB keys
stories-*, source-urls.tsv rows. Append one card to cards/req.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&. If the sources are too thin, close with that finding instead.

**Blockers:** none

**Scope note:** two cards instead of one, because the sources answer two separate questions (what goes in the first release; how to split a story that is too big).

**Artifacts:**

- system-design-brain/cards/req.md (stories.map-the-first-release and stories.split-thin-vertical appended; web sources in the file header); lookup.py WEB keys stories-patton, stories-wake, stories-lawrence; source-urls.tsv rows; sources/ (gitignored); verified.tsv (410 rows); SKILL.md index count and "Sources covered" (no description change, no room at 1,395 characters); BRANCHES.md; README; skill reinstalled
- experiments/req-recall/memory-2.md (frozen, frozen.sha256): 11 of 11 supported
- agents/shared/findings.md → [R-114]

**Closed:** 2026-12-04

### R-115 · System-design brain: what the internet can reach (network layout, exposed databases)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 123). Freeze recall in
experiments/infra-recall/memory-6.md (sha256 appended to frozen.sha256)
before fetching. Fetch with plain curl (no workarounds if refused): NSA/CISA
advisory AA23-278A (PDF or HTML); AWS VPC User Guide "Security best
practices for your VPC"; AWS RDS guidance on public accessibility / a DB
instance in a VPC. Save texts to system-design-brain/sources/ (gitignored),
WEB keys net-*, source-urls.tsv rows. Append one card (net.what-the-internet-can-reach)
to cards/infra.md; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (net.what-the-internet-can-reach appended; sources in the file header); lookup.py WEB keys net-cisa-aa23-278a, net-aws-vpc-practices, net-aws-private-nat, net-aws-rds-scenarios, net-aws-rds-vpc; source-urls.tsv rows; sources/ (gitignored); verified.tsv (411 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/infra-recall/memory-6.md (frozen, frozen.sha256): 6 of 8 fully supported, 1 partly, 1 not in the sources
- agents/shared/findings.md → [R-115]

**Closed:** 2026-12-04

### R-116 · Coding-styles brain: pair with a person, pair with an AI, or work alone and review

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 124). Freeze recall in
experiments/coding-recall/memory-pairing.md (frozen-pairing.sha256) before
reading. Read the pairing pages of Extreme Programming Explained (2nd ed.;
local PDF is a 47-page excerpt; new PDF key xp, offset measured) and The
Clean Coder (key coder, offset 33, as in the company brain). Fetch with
plain curl, if served: Cockburn & Williams, "The Costs and Benefits of Pair
Programming" (2000); Peng et al., arXiv 2302.06590 (2023). Reuse METR's
2025 text. Register keys in coding lookup.py and style_audit.py. Append
style.pairing; audit; SKILL.md (asserted description edit within 1,400);
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Scope note:** Extreme Programming Explained dropped as a source: the local PDF is an excerpt without the Pair Programming section.

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.pairing appended; sources in the file header); lookup.py PDF key coder (offset 33) and TEXT keys cockburn, peng, metr, metrupdate; style_audit.py the same; texts in coding-styles-brain/sources/ and agents/researcher/findings/web-sources/coding/ (both gitignored); verified.tsv (89 quotes); SKILL.md description (asserted, within 1,400), card count, "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-pairing.md (frozen, frozen-pairing.sha256): 5 of 8 checkable claims fully supported, 3 partly, 4 (Beck) not checkable
- agents/shared/findings.md → [R-116]

**Closed:** 2026-12-04

### R-117 · System-design brain: load-balancing algorithm and sticky sessions

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 125). Freeze recall in
experiments/infra-recall/memory-7.md (sha256 appended to frozen.sha256)
before reading. Read Ramirez, Load Balancing with HAProxy (key ha, cited by
PDF page) on balancing algorithms (pdf pp. ~47–52) and session persistence
(pdf pp. ~80–88). Append ha.algorithm-and-stickiness to cards/infra.md;
audit; SKILL.md body; BRANCHES.md; README; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (ha.algorithm-and-stickiness appended); verified.tsv (412 rows); SKILL.md index count; BRANCHES.md; README; skill reinstalled
- experiments/infra-recall/memory-7.md (frozen, frozen.sha256): 6 of 8 fully supported, 2 partly
- agents/shared/findings.md → [R-117]

**Closed:** 2026-12-04

### R-118 · Company brain: is it working (retention cohorts, vanity metrics, product-market fit test)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 126). Freeze recall in
experiments/company-recall/memory-14.md (frozen sha256 alongside) before
reading. Read The Lean Startup's measurement chapter (key lean, PDF pages)
on vanity versus actionable metrics and cohort analysis. Fetch with plain
curl, if served: Andreessen, "The only thing that matters" (pmarchive,
2007); Vohra, "How Superhuman Built an Engine to Find Product/Market Fit"
(First Round Review, 2018); one dated 2025–2026 source on retention or
product-market fit for AI-era products. Save texts in
agents/researcher/findings/web-sources/company/batch9 and
company-brain/sources (both gitignored); keys in lookup.py and
company_audit.py. Append company.is-it-working; audit; SKILL.md (asserted
description edit within 1,400); BRANCHES.md; README; reinstall; commit and
push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.is-it-working appended; sources in the file header); lookup.py and company_audit.py TEXT keys pmarca-pmf-2007, vohra-superhuman-2018, revenuecat-ai-retention-2026; texts in web-sources/company/batch9 and company-brain/sources (both gitignored); verified.tsv (101 quotes); SKILL.md description (asserted, within 1,400) and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-14.md (frozen, frozen.sha256): 9 of 10 fully supported, 1 partly
- agents/shared/findings.md → [R-118]

**Closed:** 2026-12-04

### R-119 · Company brain: founder foundations (ownership, possession, control; vesting; 83(b))

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 127). Freeze recall in
experiments/company-recall/memory-15.md (sha256 appended to frozen.sha256)
before reading. Read Zero to One "Foundations" (key zero, PDF pages ~86–92).
Fetch with plain curl, if served: 26 U.S.C. 83 (uscode.house.gov or Cornell
LII); IRS "About Form 15620, Section 83(b) Election". Save texts in
web-sources/company/batch9 and company-brain/sources (gitignored); keys in
lookup.py and company_audit.py. Append company.foundations; audit;
SKILL.md (asserted description edit within 1,400); BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.foundations appended; sources in the file header); lookup.py and company_audit.py TEXT keys usc-83, irs-f15620-2025; texts in web-sources/company/batch9 and company-brain/sources (gitignored); verified.tsv (105 quotes); SKILL.md description (asserted, within 1,400) and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-15.md (frozen, frozen.sha256): 7 of 11 fully supported, 2 partly, 2 unsupported
- agents/shared/findings.md → [R-119]

**Closed:** 2026-12-04

### R-120 · System-design brain: receiving webhooks (Stripe, GitHub)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 128). Freeze recall in
experiments/security-recall/memory-15.md (sha256 appended to frozen.sha256)
before fetching. Fetch with plain curl: Stripe Docs, "Receive Stripe events
in your webhook endpoint" (and its signature-verification section); GitHub
Docs, "Best practices for using webhooks" and "Validating webhook
deliveries". Save to system-design-brain/sources/ (gitignored), WEB keys
webhooks-stripe-*, webhooks-github-*, source-urls.tsv rows. Append
webhooks.receiving to cards/pay.md; audit; SKILL.md body; BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Scope note:** no new card. pay.webhook-events (R-056) already covers the Stripe receiver; it was widened instead of duplicated. The gap check missed it because pay.md was not opened before the card was.

**Artifacts:**

- system-design-brain/cards/pay.md (pay.webhook-events: ask, drives and four branches widened; GitHub sources in the file header); lookup.py WEB keys webhooks-github-bp, webhooks-github-validate, webhooks-github-failed; source-urls.tsv rows; sources/ (gitignored); verified.tsv (412 rows, unchanged quote); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-15.md (frozen, frozen.sha256): 11 of 12 fully supported, 1 partly
- agents/shared/findings.md → [R-120]

**Closed:** 2026-12-04

### R-121 · System-design brain: sign-in with an outside provider (OAuth 2.0 security, RFC 9700)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 129). Freeze recall in
experiments/security-recall/memory-16.md (sha256 appended to frozen.sha256)
before fetching. Fetch RFC 9700 as plain text from rfc-editor.org; turn its
section numbers into "## N." headings for the audit, as for RFC 8725 (R-109).
Save to system-design-brain/sources/ (gitignored), WEB key oauth-rfc9700,
source-urls.tsv row. Append websec.oauth-sign-in to cards/websec.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.oauth-sign-in appended; source in the file header); sources/oauth-rfc9700.txt (gitignored; section numbers made "## " headings); lookup.py WEB; source-urls.tsv; verified.tsv (413 rows); SKILL.md index count, "Sources covered" and description if it fit within 1,400; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-16.md (frozen, frozen.sha256): 9 of 10 fully supported, 1 partly
- agents/shared/findings.md → [R-121]

**Closed:** 2026-12-04

### R-122 · Company brain: do things that don't scale (first users by hand)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 130). Freeze recall in
experiments/company-recall/memory-16.md (sha256 appended to frozen.sha256)
before reading. Fetch Paul Graham, "Do Things that Don't Scale" (July 2013,
paulgraham.com/ds.html) with plain curl; read The Lean Startup's concierge
MVP pages (key lean); reuse tc-fde-2026. Save the essay in
web-sources/company/batch9 and company-brain/sources (gitignored); keys in
lookup.py and company_audit.py. Append company.do-things-that-dont-scale;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/market.md (company.do-things-that-dont-scale appended; sources in the file header); lookup.py and company_audit.py TEXT key pg-dont-scale-2013; texts in web-sources/company/batch9 and company-brain/sources (gitignored); verified.tsv (108 quotes); SKILL.md description (asserted, within 1,400) and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-16.md (frozen, frozen.sha256): 8 of 9 fully supported, 1 partly
- agents/shared/findings.md → [R-122]

**Closed:** 2026-12-04

### R-123 · System-design brain: password reset and email sign-in links

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 131). Freeze recall in
experiments/security-recall/memory-17.md (sha256 appended to frozen.sha256)
before fetching. Fetch OWASP Forgot Password Cheat Sheet (markdown from the
OWASP/CheatSheetSeries repository) into system-design-brain/sources/
(gitignored), WEB key reset-owasp, source-urls.tsv row. Append
websec.reset-and-sign-in-links to cards/websec.md; audit; SKILL.md body;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.reset-and-sign-in-links appended; source in the file header); lookup.py WEB key reset-owasp; source-urls.tsv; sources/ (gitignored); verified.tsv (414 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-17.md (frozen, frozen.sha256): 9 of 9 supported
- agents/shared/findings.md → [R-123]

**Closed:** 2026-12-04

### R-124 · Coding-styles brain: formatting, argue about it or let a tool decide

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 132). Freeze recall in
experiments/coding-recall/memory-formatting.md (frozen-formatting.sha256)
before reading. Read Effective Go "Formatting" (key go), Google's code review
guide on style (key review), and Clean Code ch. 5 (key cleancode, printed
pages). Append style.formatting to coding-styles-brain/cards/comments.md;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/comments.md (style.formatting appended; sources noted in the file header); verified.tsv (92 quotes); SKILL.md description (asserted, within 1,400; "Gao et al." now body-only) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-formatting.md (frozen, frozen-formatting.sha256): 7 of 8 fully supported, 1 partly
- agents/shared/findings.md → [R-124]

**Closed:** 2026-12-04

### R-125 · System-design brain: money amounts (minor units, decimals, currencies)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 133). Freeze recall in
experiments/db-recall/memory-5.md (sha256 appended to the frozen file)
before fetching. Fetch with plain curl: Stripe Docs, "Supported currencies"
(zero-decimal and special-case currencies); PostgreSQL documentation,
"Numeric Types" and "Monetary Types"; Python documentation, "decimal".
Save to system-design-brain/sources/ (gitignored), WEB keys money-*,
source-urls.tsv rows. Append pay.money-amounts to cards/pay.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.money-amounts appended; sources in the file header); lookup.py WEB keys money-stripe-currencies, money-pg-numeric, money-pg-money, money-py-decimal; source-urls.tsv rows; sources/ (gitignored); verified.tsv (415 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/db-recall/memory-5.md (frozen, frozen.sha256): 4 of 8 fully supported, 3 partly, 1 unsupported
- agents/shared/findings.md → [R-125]

**Closed:** 2026-12-04

### R-126 · System-design brain: adding two-factor sign-in for users

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 134). Freeze recall in
experiments/security-recall/memory-18.md (sha256 appended to frozen.sha256)
before fetching. Fetch OWASP Multifactor Authentication Cheat Sheet
(markdown from the OWASP/CheatSheetSeries repository) into
system-design-brain/sources/ (gitignored), WEB key mfa-owasp,
source-urls.tsv row. Append websec.adding-mfa to cards/websec.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.adding-mfa appended; source in the file header); lookup.py WEB key mfa-owasp; source-urls.tsv; sources/ (gitignored); verified.tsv (416 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-18.md (frozen, frozen.sha256): 5 of 8 fully supported, 3 partly
- agents/shared/findings.md → [R-126]

**Closed:** 2026-12-04

### R-127 · Company brain: raising a first round with SAFEs

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 135). Freeze recall in
experiments/company-recall/memory-17.md (sha256 appended to frozen.sha256)
before reading. Fetch with plain curl: Y Combinator, "SAFE User Guide" (PDF
linked from ycombinator.com/safe); one dated 2025–2026 source on SAFE use
(e.g. Carta data), found with at most one standard web search. Save texts in
web-sources/company/batch9 and company-brain/sources (gitignored); keys in
lookup.py and company_audit.py. Append company.raising-with-safes to
cards/focus-and-money.md; audit; SKILL.md (asserted description edit within
1,400); BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.raising-with-safes appended; source in the file header); lookup.py and company_audit.py TEXT key yc-safe-guide; texts in web-sources/company/batch9 and company-brain/sources (gitignored); verified.tsv (110 quotes); SKILL.md description (asserted, within 1,400) and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-17.md (frozen, frozen.sha256): 5 of 8 fully supported, 3 partly
- 2025–2026 source not available: carta.com refused plain curl (403); not worked around
- agents/shared/findings.md → [R-127]

**Closed:** 2026-12-04

### R-128 · System-design brain: push notification device tokens

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 136). Freeze recall in
experiments/infra-recall/memory-8.md (sha256 appended to frozen.sha256)
before reading. Use Firebase docs, "Best practices for FCM registration
token management" (fetched with plain curl). Save to
system-design-brain/sources/ (gitignored), WEB key push-fcm-tokens,
source-urls.tsv row. Append push.device-tokens to cards/infra.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (push.device-tokens appended; source in the file header); lookup.py WEB key push-fcm-tokens; source-urls.tsv; sources/ (gitignored); verified.tsv (417 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/infra-recall/memory-8.md (frozen, frozen.sha256): 4 of 6 fully supported, 2 partly
- agents/shared/findings.md → [R-128]

**Closed:** 2026-12-04

### R-129 · Company brain: letting people go (layoffs, firing an executive)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 137). Freeze recall in
experiments/company-recall/memory-18.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard,
PDF pages): "The Right Way to Lay People Off" and "Preparing to Fire an
Executive" (and "Demoting a Loyal Friend" if short). Append
company.letting-people-go to company-brain/cards/team.md; audit; SKILL.md
(asserted description edit within 1,400); BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.letting-people-go appended; source in the file header); verified.tsv (113 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-18.md (frozen, frozen.sha256): 10 of 10 supported
- agents/shared/findings.md → [R-129]

**Closed:** 2026-12-04

### R-130 · Company brain: management debt and politics

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 138). Freeze recall in
experiments/company-recall/memory-19.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard,
PDF pages): "Management Debt" and "How to Minimize Politics in Your
Company". Append company.management-debt to company-brain/cards/team.md;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.management-debt appended); verified.tsv (115 quotes); SKILL.md description (asserted, within 1,400); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-19.md (frozen, frozen.sha256): 7 of 9 fully supported, 2 partly
- agents/shared/findings.md → [R-130]

**Closed:** 2026-12-05

### R-131 · Company brain: positioning (elevator test, whole product)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 139). Freeze recall in
experiments/company-recall/memory-20.md (sha256 appended to frozen.sha256)
before reading. Read Moore, Crossing the Chasm (key chasm, PDF pages): the
elevator test and claim template (~pp. 130–131) and the whole product
chapter (~pp. 89–93). Append company.positioning to
company-brain/cards/market.md; audit; SKILL.md body; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/market.md (company.positioning appended); verified.tsv (117 quotes); no description change (positioning already in the "Use when" clause; description at 1,396 characters); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-20.md (frozen, frozen.sha256): 5 of 6 fully supported, 1 partly
- agents/shared/findings.md → [R-131]

**Closed:** 2026-12-05

### R-132 · Company brain: lead bullets (when the competitor's product is better)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 140). Freeze recall in
experiments/company-recall/memory-21.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard),
"Lead Bullets" (pdf pp. ~78–79). Append decide.lead-bullets to
company-brain/cards/deciding.md; audit; SKILL.md body; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.lead-bullets appended; source noted in the file header); verified.tsv (119 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-21.md (frozen, frozen.sha256): 2 of 5 fully supported, 3 partly
- agents/shared/findings.md → [R-132]

**Closed:** 2026-12-05

### R-133 · System-design brain: rate limiting at the edge with NGINX (limit_req)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 141). Freeze recall in
experiments/infra-recall/memory-9.md (sha256 appended to frozen.sha256)
before fetching. Fetch nginx.org, "Module ngx_http_limit_req_module" (and
the NGINX blog post "Rate Limiting with NGINX" if served) with plain curl.
Save to system-design-brain/sources/ (gitignored), WEB key(s) edge-nginx-*,
source-urls.tsv rows. Append edge.nginx-limit-req to cards/infra.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/infra.md (edge.nginx-limit-req appended; sources in the file header); lookup.py WEB keys edge-nginx-limit-req, edge-nginx-blog-2017; source-urls.tsv rows; sources/ (gitignored); verified.tsv (418 rows); SKILL.md index count and "Sources covered"; BRANCHES.md (row built); README (count and row); skill reinstalled
- experiments/infra-recall/memory-9.md (frozen, frozen.sha256): 7 of 9 fully supported, 2 partly
- agents/shared/findings.md → [R-133]

**Closed:** 2026-12-05

### R-134 · Company brain: negotiating the first deals

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 142). Freeze recall in
experiments/company-recall/memory-22.md (sha256 appended to frozen.sha256)
before reading. Read Kaufman, The Personal MBA (key pmba, PDF pages),
negotiation section (~pp. 133–141). Append company.negotiating to
company-brain/cards/channels.md; audit; SKILL.md body; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/channels.md (company.negotiating appended); verified.tsv (121 quotes); BRANCHES.md; README; skill reinstalled (no description change: "first sales" already in the description)
- experiments/company-recall/memory-22.md (frozen, frozen.sha256): 4 of 7 fully supported, 2 partly, 1 unsupported
- agents/shared/findings.md → [R-134]

**Closed:** 2026-12-05

### R-135 · Coding-styles brain: rewrite from scratch or refactor in place

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 143). Freeze recall in
experiments/coding-recall/memory-rewrite.md (frozen-rewrite.sha256) before
reading. Read Spolsky, "Things You Should Never Do, Part I" (fetched; new
TEXT key spolsky in coding lookup.py and style_audit.py) and Fowler,
Refactoring (key refactoring, PDF pages) on when to refactor and when not
to. Append style.rewrite-or-refactor to coding-styles-brain/cards/testing.md;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.rewrite-or-refactor appended; sources in the file header); lookup.py and style_audit.py TEXT key spolsky; texts in coding-styles-brain/sources and web-sources/coding/spolsky (gitignored); verified.tsv (95 quotes); SKILL.md description (asserted, within 1,400), card count, "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-rewrite.md (frozen, frozen-rewrite.sha256): 7 of 9 fully supported, 2 partly
- agents/shared/findings.md → [R-135]

**Closed:** 2026-12-05

### R-136 · Company brain: the struggle (when the founder wants to quit)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 144). Freeze recall in
experiments/company-recall/memory-23.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard),
"The Struggle" (pdf pp. ~54–57), plus "Nobody Cares" (pdf p. ~80). Append
decide.the-struggle to company-brain/cards/deciding.md; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.the-struggle appended); verified.tsv (123 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-23.md (frozen, frozen.sha256): 3 of 5 fully supported, 2 partly
- agents/shared/findings.md → [R-136]

**Closed:** 2026-12-05

### R-137 · Company brain: peacetime or wartime

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 145). Freeze recall in
experiments/company-recall/memory-24.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard),
"Peacetime CEO/Wartime CEO" (pdf pp. ~185–188). Append
decide.peacetime-or-wartime to company-brain/cards/deciding.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.peacetime-or-wartime appended); verified.tsv (125 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-24.md (frozen, frozen.sha256): 3 of 5 fully supported, 2 partly
- agents/shared/findings.md → [R-137]

**Closed:** 2026-12-05

### R-138 · Company brain: programming the culture of a small company

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 146). Freeze recall in
experiments/company-recall/memory-25.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard),
"Programming Your Culture" (pdf p. ~152 onward). Append
company.programming-culture to company-brain/cards/team.md; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.programming-culture appended); verified.tsv (127 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-25.md (frozen, frozen.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-138]

**Closed:** 2026-12-05

### R-139 · Company brain: should you sell the company

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 147). Freeze recall in
experiments/company-recall/memory-26.md (sha256 appended to frozen.sha256)
before reading. Read Horowitz, The Hard Thing About Hard Things (key hard),
"Should You Sell Your Company?" (pdf pp. ~212–216). Append
company.sell-or-keep-going to company-brain/cards/focus-and-money.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.sell-or-keep-going appended); verified.tsv (130 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-26.md (frozen, frozen.sha256): 1 of 5 fully supported, 1 partly, 3 unsupported
- agents/shared/findings.md → [R-139]

**Closed:** 2026-12-05

### R-140 · Company brain: performance oversupply (when good enough and cheaper wins)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 148). Freeze recall in
experiments/company-recall/memory-27.md (sha256 appended to frozen.sha256)
before reading. Read Christensen, The Innovator's Dilemma (key innov, PDF
pages), the performance oversupply chapter (~pp. 144–155). Append
company.good-enough-and-cheaper to company-brain/cards/core.md; audit;
SKILL.md body; BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/core.md (company.good-enough-and-cheaper appended); verified.tsv (132 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-27.md (frozen, frozen.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-140]

**Closed:** 2026-12-05

### R-141 · Company brain: running a customer interview with a prototype

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 149). Freeze recall in
experiments/company-recall/memory-28.md (sha256 appended to frozen.sha256)
before reading. Read Knapp, Zeratsky and Kowitz, Sprint (key sprint, PDF
pages): why five customers (~p. 202), the five-act interview (~pp. 205–210)
and interview tips (~pp. 217–219). Append company.customer-interviews to
company-brain/cards/core.md; audit; SKILL.md body; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/core.md (company.customer-interviews appended); verified.tsv (134 quotes); BRANCHES.md; README; skill reinstalled (no description change: testing demand already in the description)
- experiments/company-recall/memory-28.md (frozen, frozen.sha256): 4 of 7 fully supported, 2 partly, 1 unsupported
- agents/shared/findings.md → [R-141]

**Closed:** 2026-12-05

### R-142 · Company brain: sunk costs

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 150). Freeze recall in
experiments/company-recall/memory-29.md (sha256 appended to frozen.sha256)
before reading. Read Kahneman, Thinking, Fast and Slow (key tfs, PDF pages)
~246–247 (irrational perseverance) and ~337 (the sunk-cost fallacy and
escalation of commitment). Append decide.sunk-costs to
company-brain/cards/deciding.md; audit; SKILL.md body; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.sunk-costs appended); money-and-people.md (pivot card's inferred branch now points to it); verified.tsv (136 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-29.md (frozen, frozen.sha256): 4 of 5 fully supported, 1 partly
- agents/shared/findings.md → [R-142]

**Closed:** 2026-12-05

### R-143 · Company brain: first principles

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 151). Freeze recall in
experiments/company-recall/memory-30.md (sha256 appended to frozen.sha256)
before reading. Read Parrish, The Great Mental Models vol. 1 (key gmm, PDF
pages), "First Principles Thinking" (~pp. 92–100). Append
decide.first-principles to company-brain/cards/deciding.md; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.first-principles appended); verified.tsv (138 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-30.md (frozen, frozen.sha256): 3 of 6 fully supported, 2 partly, 1 unsupported
- agents/shared/findings.md → [R-143]

**Closed:** 2026-12-05

### R-144 · Company brain: leverage points

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 152). Freeze recall in
experiments/company-recall/memory-31.md (sha256 appended to frozen.sha256)
before reading. Read Meadows, Thinking in Systems (key tis, PDF pages),
"Leverage Points—Places to Intervene in a System" (~pp. 162–182). Append
decide.leverage-points to company-brain/cards/deciding.md; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.leverage-points appended); verified.tsv (140 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-31.md (frozen, frozen.sha256): 7 of 8 fully supported, 1 partly
- agents/shared/findings.md → [R-144]

**Closed:** 2026-12-05

### R-145 · Company brain: the hedgehog concept

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 153). Freeze recall in
experiments/company-recall/memory-32.md (sha256 appended to frozen.sha256)
before reading. Read Collins, Good to Great (key g2g, PDF pages), ch. 5 "The
Hedgehog Concept" (~pp. 105–126). Append company.hedgehog-concept to
company-brain/cards/focus-and-money.md; audit; SKILL.md body; BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.hedgehog-concept appended; g2g noted in the file header); verified.tsv (142 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-32.md (frozen, frozen.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-145]

**Closed:** 2026-12-05

### R-146 · Company brain: first who, then what

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 154). Freeze recall in
experiments/company-recall/memory-33.md (sha256 appended to frozen.sha256)
before reading. Read Collins, Good to Great (key g2g, PDF pages), ch. 3
"First Who . . . Then What" (~pp. 52–77). Append company.first-who-then-what
to company-brain/cards/money-and-people.md; audit; SKILL.md body;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.first-who-then-what appended; g2g noted in the file header); verified.tsv (144 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-33.md (frozen, frozen.sha256): 5 of 7 fully supported, 2 partly
- agents/shared/findings.md → [R-146]

**Closed:** 2026-12-05

### R-147 · Company brain: the flywheel and the doom loop

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 155). Freeze recall in
experiments/company-recall/memory-34.md (sha256 appended to frozen.sha256)
before reading. Read Collins, Good to Great (key g2g, PDF pages), ch. 8
"The Flywheel and the Doom Loop" (~pp. 183–211). Append
decide.flywheel-or-doom-loop to company-brain/cards/money-and-people.md
(after company.pivot-or-persevere's file); audit; SKILL.md body;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (decide.flywheel-or-doom-loop appended with a "books differ" field; the pivot card points to it); verified.tsv (146 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-34.md (frozen, frozen.sha256): 5 of 6 fully supported, 1 partly
- agents/shared/findings.md → [R-147]

**Closed:** 2026-12-05

### R-148 · Company brain: bored people quit

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 156). Freeze recall in
experiments/company-recall/memory-35.md (sha256 appended to frozen.sha256)
before reading. Read Lopp, Managing Humans (key lopp, PDF pages), "Bored
People Quit" (~pp. 154–160). Append company.bored-people-quit to
company-brain/cards/team.md; audit; SKILL.md body; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/team.md (company.bored-people-quit appended); verified.tsv (148 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/company-recall/memory-35.md (frozen, frozen.sha256): 3 of 6 fully supported, 2 partly, 1 unsupported
- agents/shared/findings.md → [R-148]

**Closed:** 2026-12-05

### R-149 · Coding-styles brain: third-party code at the boundary

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 157). Freeze recall in
experiments/coding-recall/memory-boundaries.md (frozen-boundaries.sha256)
before reading. Read Martin, Clean Code (key cleancode, printed pages via
offset 31), ch. 8 "Boundaries" (pdf ~pp. 145–151). Append
style.third-party-boundaries to coding-styles-brain/cards/core.md; audit;
SKILL.md (asserted description edit within 1,400); BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.third-party-boundaries appended); verified.tsv (97 quotes); SKILL.md description (asserted, within 1,400) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-boundaries.md (frozen, frozen-boundaries.sha256): 5 of 6 fully supported, 1 partly
- agents/shared/findings.md → [R-149]

**Closed:** 2026-12-05

### R-150 · Coding-styles brain: code smells

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 158). Freeze recall in
experiments/coding-recall/memory-smells.md (frozen-smells.sha256) before
reading. Read Fowler, Refactoring (key refactoring, PDF pages), ch. 3 "Bad
Smells in Code" (~pp. 63–72). Append style.code-smells to
coding-styles-brain/cards/testing.md; audit; SKILL.md (asserted description
edit within 1,400); BRANCHES.md; README; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.code-smells appended); verified.tsv (100 quotes); SKILL.md description (asserted, within 1,400; Knuth now body-only) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-smells.md (frozen, frozen-smells.sha256): 6 of 7 fully supported, 1 partly
- agents/shared/findings.md → [R-150]

**Closed:** 2026-12-05

### R-151 · Coding-styles brain: function arguments

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 159). Freeze recall in
experiments/coding-recall/memory-arguments.md (frozen-arguments.sha256)
before reading. Read Martin, Clean Code (key cleancode, printed pages via
offset 31), ch. 3 sections "Function Arguments" through "Command Query
Separation" (pdf ~pp. 71–76). Append style.function-arguments to
coding-styles-brain/cards/core.md; audit; SKILL.md (asserted description
edit within 1,400); BRANCHES.md; README; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.function-arguments appended); verified.tsv (102 quotes); SKILL.md description (asserted, within 1,400; writers' names body-only) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-arguments.md (frozen, frozen-arguments.sha256): 8 of 8 supported
- agents/shared/findings.md → [R-151]

**Closed:** 2026-12-05

### R-152 · Coding-styles brain: programming by coincidence

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 160). Freeze recall in
experiments/coding-recall/memory-coincidence.md (frozen-coincidence.sha256)
before reading. Read Hunt and Thomas, The Pragmatic Programmer (key
pragprog, offset 25), "Programming by Coincidence" (pdf ~pp. 196–201).
Append style.know-why-it-works to coding-styles-brain/cards/testing.md;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.know-why-it-works appended); verified.tsv (104 quotes); SKILL.md description (asserted, within 1,400) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-coincidence.md (frozen, frozen-coincidence.sha256): 7 of 7 supported
- agents/shared/findings.md → [R-152]

**Closed:** 2026-12-05

### R-153 · Coding-styles brain: broken windows

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 161). Freeze recall in
experiments/coding-recall/memory-windows.md (frozen-windows.sha256) before
reading. Read Hunt and Thomas, The Pragmatic Programmer (key pragprog,
offset 25), "Software Entropy" (pdf ~pp. 30–31). Append style.broken-windows
to coding-styles-brain/cards/testing.md; audit; SKILL.md; BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.broken-windows appended); verified.tsv (106 quotes); SKILL.md description (asserted, within 1,400) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-windows.md (frozen, frozen-windows.sha256): 3 of 5 fully supported, 2 partly
- agents/shared/findings.md → [R-153]

**Closed:** 2026-12-05

### R-154 · Coding-styles brain: testing the tests (saboteurs, state coverage)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 162). Freeze recall in
experiments/coding-recall/memory-ruthless.md (frozen-ruthless.sha256)
before reading. Read Hunt and Thomas, The Pragmatic Programmer (key
pragprog, offset 25), "Ruthless Testing" (pdf ~pp. 262–272). Append
style.test-the-tests to coding-styles-brain/cards/testing.md; audit;
SKILL.md (asserted description edit within 1,400); BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.test-the-tests appended); verified.tsv (108 quotes); SKILL.md description (asserted, within 1,400) and card count; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-ruthless.md (frozen, frozen-ruthless.sha256): 5 of 7 fully supported, 2 partly
- agents/shared/findings.md → [R-154]

**Closed:** 2026-12-05

### R-155 · Coding-styles brain: DRY (The Pragmatic Programmer) on the duplication card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 163). Freeze recall in
experiments/coding-recall/memory-dry.md (frozen-dry.sha256) before reading.
Read Hunt and Thomas, The Pragmatic Programmer (key pragprog, offset 25),
"The Evils of Duplication" (pdf ~pp. 50–57). Edit
style.duplication-or-abstraction in coding-styles-brain/cards/simplicity.md:
add a school line, replace the [inferred] "copies must change together"
branch with the sourced rule if supported, add an evidence quote; audit;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/simplicity.md (style.duplication-or-abstraction: school, sourced branch, books-differ sentence and evidence quote added; source noted in the file header); verified.tsv (109 quotes); BRANCHES.md; README; skill reinstalled (no description change)
- experiments/coding-recall/memory-dry.md (frozen, frozen-dry.sha256): 5 of 5 supported
- agents/shared/findings.md → [R-155]

**Closed:** 2026-12-05

### R-156 · Coding-styles brain: reviewing generated code (Pearce et al. 2022; Perry et al. 2023)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 164). Freeze recall in
experiments/coding-recall/memory-aicode.md (frozen-aicode.sha256) before
fetching. Fetch with plain curl from arXiv: 2108.09293 (Pearce et al.) and
2211.03622 (Perry et al.); extract text with pdftotext into
agents/researcher/findings/web-sources/coding/ and coding-styles-brain/sources
(gitignored); TEXT keys pearce and perry in lookup.py and style_audit.py.
Append style.reviewing-generated-code to coding-styles-brain/cards/testing.md;
audit; SKILL.md (asserted description edit within 1,400); BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.reviewing-generated-code appended; sources in the file header); lookup.py and style_audit.py TEXT keys pearce, perry; texts in coding-styles-brain/sources and web-sources/coding (gitignored); verified.tsv (111 quotes); SKILL.md description (asserted, within 1,400), card count, "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-aicode.md (frozen, frozen-aicode.sha256): 7 of 8 fully supported, 1 partly
- agents/shared/findings.md → [R-156]

**Closed:** 2026-12-05

### R-157 · System-design brain: non-functional requirements stated so they can be tested

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 165). Freeze recall in
experiments/req-recall/memory-3.md (sha256 appended to frozen.sha256)
before reading. Read Sommerville, Software Engineering, 9th ed., ch. 4,
section on functional and non-functional requirements (pdf ~pp. 101–108).
Register BOOKS key sommerville in system-design-brain/lookup.py with the
printed-page offset measured from a page. Append
sommerville.nonfunctional-requirements to cards/req.md; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/req.md (sommerville.nonfunctional-requirements appended; source in the file header); lookup.py BOOKS key sommerville (offset 17); verified.tsv (419 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/req-recall/memory-3.md (frozen, frozen.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-157]

**Closed:** 2026-12-05

### R-158 · System-design brain: checking requirements before building them

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 166). Freeze recall in
experiments/req-recall/memory-4.md (sha256 appended to frozen.sha256)
before reading. Read Sommerville, Software Engineering 9E (key sommerville,
offset 17), section 4.6 "Requirements validation" (pdf ~pp. 127–129).
Append sommerville.requirements-validation to cards/req.md; audit; SKILL.md
body; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/req.md (sommerville.requirements-validation appended); verified.tsv (420 rows); SKILL.md index count and "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/req-recall/memory-4.md (frozen, frozen.sha256): 3 of 5 fully supported, 1 partly, 1 unsupported
- agents/shared/findings.md → [R-158]

**Closed:** 2026-12-05

### R-159 · Company brain: the top risks (Sommerville, risk management)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 167). Freeze recall in
experiments/company-recall/memory-36.md (sha256 appended to frozen.sha256)
before reading. Read Sommerville, Software Engineering 9E, section 22.1
"Risk management" (pdf ~pp. 612–619). Register PDF key sommerville (offset
17) in company-brain/lookup.py and company_audit.py. Append decide.top-risks
to company-brain/cards/deciding.md; audit; SKILL.md (description has no
room: body only); BRANCHES.md; README; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.top-risks appended; source noted in the file header); lookup.py and company_audit.py PDF key sommerville (offset 17); verified.tsv (150 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-36.md (frozen, frozen.sha256): 5 of 6 fully supported, 1 partly
- agents/shared/findings.md → [R-159]

**Closed:** 2026-12-05

### R-160 · Coding-styles brain: Lehman's laws on the broken-windows card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 168). Freeze recall in
experiments/coding-recall/memory-lehman.md (frozen-lehman.sha256) before
reading. Read Sommerville, Software Engineering 9E, section 9.2 "Program
evolution dynamics" (pdf ~pp. 257–259). Register PDF key sommerville in
coding-styles-brain/lookup.py and style_audit.py (offset 17). Edit
style.broken-windows: add a school and an evidence quote; audit;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.broken-windows: Lehman school, books differ, a tune line, a choose-when line, a niche line, caution widened, 3 evidence quotes); lookup.py and style_audit.py PDF key sommerville (offset 17); verified.tsv (114 quotes); SKILL.md "Books and papers cited"; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-lehman.md (frozen, frozen-lehman.sha256): 6 of 7 supported, 2 of them in part
- agents/shared/findings.md → [R-160]

**Closed:** 2026-12-05

### R-161 · Company brain: default alive or default dead

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 169). Freeze recall in
experiments/company-recall/memory-37.md (frozen-37.sha256) before reading.
Fetch with plain curl into its own folder under
agents/researcher/findings/web-sources/company/batch9/: paulgraham.com/aa.html
and paulgraham.com/pinch.html; look for a fetchable 2025–2026 primary
source on startup shutdowns. Register TEXT keys in company_audit.py and
company-brain/lookup.py. Append company.default-alive to
cards/focus-and-money.md; audit; SKILL.md; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.default-alive appended; sources noted in the file header); lookup.py and company_audit.py TEXT keys pg-aord-2015, pg-pinch-2014, a16z-charts-2026-09 (batch9); verified.tsv (154 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-37.md (frozen, frozen-37.sha256): 6 of 8 fully supported, 2 partly
- agents/shared/findings.md → [R-161]

**Closed:** 2026-12-05

### R-162 · Company brain: running a raise

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 170). Freeze recall in
experiments/company-recall/memory-38.md (frozen-38.sha256) before reading.
Fetch paulgraham.com/fr.html with plain curl into its own folder under
agents/researcher/findings/web-sources/company/batch9/, convert to
pg-fr-2013.txt with python -I. Register the TEXT key in company_audit.py and
company-brain/lookup.py. Append company.running-a-raise to
cards/focus-and-money.md; audit; SKILL.md; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.running-a-raise appended; sources noted in the file header); lookup.py and company_audit.py TEXT keys pg-fr-2013, wsgr-q1-2026 (batch9); verified.tsv (160 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-38.md (frozen, frozen-38.sha256): 8 of 11 fully supported, 3 partly
- agents/shared/findings.md → [R-162]

**Closed:** 2026-12-05

### R-163 · Company brain: 2026 SAFE figures on the SAFEs card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 171). Edit company.raising-with-safes in
company-brain/cards/focus-and-money.md: replace "2025–2026 evidence: none
checked" with Wilson Sonsini's Q1 2026 SAFE figures (key wsgr-q1-2026,
registered in R-162) and add one evidence quote; audit; BRANCHES.md;
reinstall; commit and push, chained with &&. No recall test, because the
source was read for R-162 before this ticket opened.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.raising-with-safes: 2025–2026 evidence filled, one choose-when line, caution widened, one evidence quote); verified.tsv; BRANCHES.md; skill reinstalled
- agents/shared/findings.md → [R-163]

**Closed:** 2026-12-05

### R-164 · Company brain: when the date is fixed and the work does not fit

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 172). Freeze recall in
experiments/company-recall/memory-39.md (frozen-39.sha256) before reading.
Read Clean Agile (Martin), ch. 1 sections on the Iron Cross, data and hope
(pdf pp. ~37–58), and The Mythical Man-Month ch. 2 (printed pp. 13–26,
offset 14 as in the system-design lookup). Register PDF keys cleanagile and
mmm in company_audit.py and company-brain/lookup.py. Append
decide.date-scope-or-people to cards/deciding.md; audit; SKILL.md;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.date-scope-or-people appended; sources noted in the file header); lookup.py and company_audit.py PDF keys cleanagile (offset 0) and mmm (offset 14); verified.tsv (166 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-39.md (frozen, frozen-39.sha256): 11 of 11 supported
- agents/shared/findings.md → [R-164]

**Closed:** 2026-12-05

### R-165 · Company brain: signal or noise, variation in the numbers

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 173). Freeze recall in
experiments/company-recall/memory-40.md (frozen-40.sha256) before reading.
Read Scholtes, The Leader's Handbook (1998), the pages on variation, common
and special causes, control charts and tampering (pdf pp. ~26–28, 44–45,
55, 70, 134, 139–142, 181, 331). Register PDF key scholtes in
company_audit.py and company-brain/lookup.py. Append decide.signal-or-noise
to cards/deciding.md; audit; SKILL.md; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/deciding.md (decide.signal-or-noise appended; source noted in the file header); lookup.py and company_audit.py PDF key scholtes (offset 17); verified.tsv (170 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-40.md (frozen, frozen-40.sha256): 4 of 8 fully supported, 3 partly, 1 not in the book
- agents/shared/findings.md → [R-165]

**Closed:** 2026-12-05

### R-166 · System-design brain: many small queries or one

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 174). Freeze recall in
experiments/db-recall/memory-6.md (hash appended to frozen.sha256) before
reading. Read High Performance MySQL 3rd ed. (key hpm, offset 30), "Complex
Queries Versus Many Queries", "Chopping Up a Query", "Join Decomposition"
(pdf pp. ~238–239) and the N+1 passage (pdf p. ~447). Append
hpm.many-queries-or-one to system-design-brain/cards/db.md; run audit.py;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (hpm.many-queries-or-one, before sqlc.not-in-with-nulls); verified.tsv (421 rows, quote on page); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/db-recall/memory-6.md (hash appended to frozen.sha256): 5 of 6 fully supported, 1 partly
- agents/shared/findings.md → [R-166]

**Closed:** 2026-12-05

### R-167 · System-design brain: loading related rows in an ORM

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 175). Freeze recall in
experiments/db-recall/memory-7.md (hash appended to frozen.sha256) before
reading. Fetch with plain curl (each into its own folder in the scratchpad,
converted to text with python -I into system-design-brain/sources/):
Django "Database access optimization"
(https://docs.djangoproject.com/en/stable/topics/db/optimization/), Rails
Guides "Active Record Query Interface"
(https://guides.rubyonrails.org/active_record_querying.html), SQLAlchemy
"Relationship Loading Techniques"
(https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html).
Register WEB keys orm-django-optimization, orm-rails-querying,
orm-sqlalchemy-loading in lookup.py and source-urls.tsv. Add
orm.related-loading to cards/db.md after hpm.many-queries-or-one; audit;
BRANCHES.md; README; SKILL.md count; reinstall; commit and push, chained
with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/db.md (orm.related-loading, after hpm.many-queries-or-one; sources noted in the file header); lookup.py WEB keys orm-django-fetch-modes, orm-django-optimization, orm-rails-querying, orm-sqlalchemy-loading; source-urls.tsv; verified.tsv (422 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/db-recall/memory-7.md (hash appended to frozen.sha256): 8 of 8 supported; Django 6.1 fetch modes not recalled
- agents/shared/findings.md → [R-167]

**Closed:** 2026-12-05

### R-168 · Company brain: a weekly growth rate on the is-it-working card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 177). Freeze recall in
experiments/company-recall/memory-41.md (frozen-41.sha256) before reading.
Fetch paulgraham.com/growth.html with plain curl into its own folder under
agents/researcher/findings/web-sources/company/batch9/, convert to
pg-growth-2012.txt with python -I; register the TEXT key in company_audit.py
and company-brain/lookup.py. Edit company.is-it-working in
cards/money-and-people.md (school, choose-when line, evidence); audit;
SKILL.md; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.is-it-working: Graham school, a choose-when line, a niche line, caution widened, one evidence quote; source noted in the file header); lookup.py and company_audit.py TEXT key pg-growth-2012; verified.tsv (171 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-41.md (frozen, frozen-41.sha256): 6 of 8 fully supported, 2 partly
- agents/shared/findings.md → [R-168]

**Closed:** 2026-12-05

### R-169 · System-design brain: what a dependency's licence obliges

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 178). Freeze recall in
experiments/deps-recall/memory-2.md (hash appended to frozen.sha256) before
reading. Fetch with plain curl (each into its own scratchpad folder, text
into system-design-brain/sources/): GNU AGPL v3 text, GNU GPL v3 text, GNU
"Frequently Asked Questions about the GNU Licenses", Apache License 2.0
text, and the MIT licence text from the Open Source Initiative. Register
WEB keys (lic-agpl3, lic-gpl3, lic-gpl-faq, lic-apache2, lic-mit) in
lookup.py and source-urls.tsv. Add deps.licence-obligations to
cards/deps.md; audit; BRANCHES.md; README; SKILL.md count; reinstall;
commit and push, chained with &&. Not legal advice; the card says so.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/deps.md (deps.licence-obligations; licence texts noted in the file header); lookup.py WEB keys lic-agpl3, lic-gpl3, lic-apache2, lic-mit; source-urls.tsv (SPDX copies for the GNU texts, noted); verified.tsv (423 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/deps-recall/memory-2.md (hash appended to frozen.sha256): 4 of 5 checkable items fully supported, 1 partly, 2 not checkable
- agents/shared/findings.md → [R-169]

**Closed:** 2026-12-05

### R-170 · Company brain: which entity and where

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 179). Process note: YC's FAQ and Delaware's
"Annual Report and Tax Information" page were read while checking that
primary sources were reachable, before recall was frozen; the recall file
covers only what had not been read (experiments/company-recall/memory-42.md,
frozen-42.sha256). Fetch with plain curl into
agents/researcher/findings/web-sources/company/batch9/ (raw files in their
own folders, text via python -I): YC FAQ, IRS "Business structures",
"Corporations", "Limited liability company (LLC)", Form 5472 guidance for
foreign-owned disregarded entities if reachable, Delaware franchise tax
page and its calculation-methods page. Register TEXT keys in
company_audit.py and company-brain/lookup.py. Append company.which-entity to
cards/focus-and-money.md; audit; SKILL.md; BRANCHES.md; README; reinstall;
commit and push, chained with &&. US-specific; not legal or tax advice.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.which-entity appended; sources noted in the file header); lookup.py and company_audit.py TEXT keys yc-faq, irs-corporations, irs-llc, irs-i5472-2024, de-annual-report, de-franchise-methods (batch9; raw files in batch9/raw-entity/); verified.tsv (175 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-42.md (frozen, frozen-42.sha256): unread parts only; 4 fully supported, 1 partly, 1 not checkable
- agents/shared/findings.md → [R-170]

**Closed:** 2026-12-05

### R-171 · System-design brain: recurring charges and cancelling

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 180). Freeze recall in
experiments/payments-recall/memory-2.md (hash appended to frozen.sha256)
before reading. Fetch with plain curl (each into its own scratchpad folder,
text into system-design-brain/sources/): 15 U.S.C. 8403 (Cornell LII);
California Business and Professions Code 17602 (leginfo) if reachable; the
Eighth Circuit opinion in Custom Communications v. FTC (2025); one primary
source for the rule's status in 2026. Register WEB keys in lookup.py and
source-urls.tsv. Add pay.recurring-consent-and-cancel to cards/pay.md;
audit; BRANCHES.md; README; SKILL.md count; reinstall; commit and push,
chained with &&. Not legal advice.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.recurring-consent-and-cancel; sources noted in the file header); lookup.py WEB keys sub-rosca, sub-ca8-negopt, sub-ftc-recodify-2026, sub-ftc-anprm-2026, sub-bgb-312k; source-urls.tsv; verified.tsv (424 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/payments-recall/memory-2.md (hash appended to frozen.sha256): 3 fully supported, 1 partly, 2 not checkable
- agents/shared/findings.md → [R-171]

**Closed:** 2026-12-05

### R-172 · System-design brain: personal data leaving the EU

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 181). Freeze recall in
experiments/gdpr-recall/memory-2.md (hash appended to frozen.sha256) before
reading. Fetch with plain curl: GDPR Articles 44, 45, 46 and 49 (EUR-Lex or
legislation.gov.uk, as the existing privacy-gdpr source), the European
Commission's "Adequacy decisions" page, and a primary source for the EU–US
Data Privacy Framework's status in 2025–2026. Register WEB keys in
lookup.py and source-urls.tsv. Add privacy.transfers-outside-eu to
cards/privacy.md; audit; BRANCHES.md; README; SKILL.md count; reinstall;
commit and push, chained with &&. Not legal advice.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/privacy.md (privacy.transfers-outside-eu; sources noted in the file header); lookup.py WEB keys privacy-gdpr-transfers, privacy-ec-adequacy; source-urls.tsv; verified.tsv (425 rows, quote in the cited section); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/gdpr-recall/memory-2.md (hash appended to frozen.sha256): 3 of 7 fully supported, 2 partly, 2 not checkable
- agents/shared/findings.md → [R-172]

**Closed:** 2026-12-05

### R-173 · System-design brain: tax on digital sales to consumers abroad

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 182). Freeze recall in
experiments/payments-recall/memory-3.md (hash appended to frozen.sha256)
before reading. Fetch with plain curl (each into its own scratchpad folder,
text into system-design-brain/sources/): the European Commission's VAT One
Stop Shop guidance (non-Union scheme for non-EU sellers of services) and
HMRC's guidance on VAT for digital services sold to UK consumers. Register
WEB keys in lookup.py and source-urls.tsv. Add pay.tax-on-digital-sales to
cards/pay.md; audit; BRANCHES.md; README; SKILL.md count; reinstall; commit
and push, chained with &&. Not tax advice.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.tax-on-digital-sales; sources noted in the file header); lookup.py WEB keys vat-oss-register, vat-oss-declare, vat-hmrc-digital; source-urls.tsv; verified.tsv (426 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/payments-recall/memory-3.md (hash appended to frozen.sha256): 1 fully supported, 5 partly, 1 not checkable
- agents/shared/findings.md → [R-173]

**Closed:** 2026-12-05

### R-174 · System-design brain: accepting uploaded files safely

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 183). Freeze recall in
experiments/security-recall/memory-19.md (hash appended to frozen.sha256)
before reading. Fetch the OWASP File Upload Cheat Sheet
(https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
with plain curl into its own scratchpad folder; text into
system-design-brain/sources/websec-file-upload.txt. Register the WEB key in
lookup.py and source-urls.tsv. Add websec.file-uploads to cards/websec.md;
audit; BRANCHES.md; README; SKILL.md count; reinstall; commit and push,
chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (existing websec.file-uploads widened: six branches and a sourced story, citing sections of the saved copy owasp-cs-upload; no new card, no new source key); verified.tsv (426 rows, quote in the cited section); BRANCHES.md; README; skill reinstalled
- experiments/security-recall/memory-19.md (hash appended to frozen.sha256): 7 of 8 fully supported, 1 partly
- agents/shared/findings.md → [R-174]

**RCA (scope corrected 2026-12-05):**

> The ticket described a new card. A card with the same ID already existed
> (R-045), but the coverage check ran `grep -i upload ... | head -8`, and the
> cut-off hid it; the index lookup also collapses duplicate IDs, so the new
> card replaced the old one in the index without an error. A duplicate-ID
> count caught it before commit. The fix widened the existing card instead.
> Lesson: before writing a card, count "### <id>" across all card files and
> read every index line matching the topic, without truncating.

**Closed:** 2026-12-05

### R-175 · System-design brain: the European Accessibility Act

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 185). Freeze recall in
experiments/webq-recall/memory-2.md (hash appended to frozen.sha256) before
reading. Fetch with plain curl Directive (EU) 2019/882 from EUR-Lex; if it
refuses (it returned an empty 202 to a plain fetch on 2026-12-05 for
another document), use the European Commission's page on the Act. Register
the WEB key in lookup.py and source-urls.tsv. Before writing, confirm
`grep -c "^### webq.eu-accessibility-act"` is 0 (R-174 lesson). Add the
card next to webq.accessibility-baseline; audit; BRANCHES.md; README;
SKILL.md count; reinstall; commit and push, chained with &&. Not legal
advice.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/webq.md (webq.eu-accessibility-act, before webq.indexing-control; webq.accessibility-baseline's ask now points to it; sources noted in the file header); lookup.py WEB keys eaa-ie-si636, eaa-ec; source-urls.tsv; verified.tsv (427 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/webq-recall/memory-2.md (hash appended to frozen.sha256): 5 fully supported, 2 partly
- agents/shared/findings.md → [R-175]

**Closed:** 2026-12-05

### R-176 · Coding-styles brain: how much one class should do

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 186). Freeze recall in
experiments/coding-recall/memory-classes.md (frozen-classes.sha256) before
reading. Read Clean Code ch. 10 "Classes" (key cleancode, offset 31),
Clean Architecture ch. 7 "SRP" (new coding key cleanarch, path and offset as
in the system-design lookup), and Refactoring ch. 3 smells "Large Class",
"Divergent Change", "Shotgun Surgery" (key refactoring). Confirm
`grep -c "^### style.class-responsibility"` is 0. Add the card to
cards/core.md; audit; SKILL.md body; BRANCHES.md; README; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.class-responsibility appended; cleanarch noted in the file header); lookup.py and style_audit.py PDF key cleanarch (offset 0); verified.tsv (117 quotes); SKILL.md description (1,390 characters: "function and class size", GOOS moved to the body list) and body list; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-classes.md (frozen, frozen-classes.sha256): 7 of 7 checked items supported, 1 not checked
- agents/shared/findings.md → [R-176]

**Closed:** 2026-12-05

### R-177 · Coding-styles brain: Liskov substitution on the inheritance card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 187). Freeze recall in
experiments/coding-recall/memory-lsp.md (frozen-lsp.sha256) before reading.
Read Clean Architecture ch. 9 "LSP: The Liskov Substitution Principle" (pdf
pp. ~89–92, key cleanarch). Edit style.inheritance-or-composition in
cards/core.md: a school, a choose-when line and an evidence quote; audit;
BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/core.md (style.inheritance-or-composition: Clean Architecture school, a choose-when line, one evidence quote); verified.tsv (118 quotes); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-lsp.md (frozen, frozen-lsp.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-177]

**Closed:** 2026-12-05

### R-178 · Coding-styles brain: dependency inversion on the dependencies card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 188). Freeze recall in
experiments/coding-recall/memory-dip.md (frozen-dip.sha256) before reading.
Read Clean Architecture ch. 11 "DIP: The Dependency Inversion Principle"
(key cleanarch). Edit style.dependencies-in: a school, a tune or
choose-when line and an evidence quote; audit; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.dependencies-in: Clean Architecture school, a tune line, a books-differ line, one evidence quote); verified.tsv (119 quotes); BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-dip.md (frozen, frozen-dip.sha256): 6 of 6 supported
- agents/shared/findings.md → [R-178]

**Closed:** 2026-12-05

### R-179 · Company brain: ramen profitability on the default-alive card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 189). Freeze recall in
experiments/company-recall/memory-43.md (frozen-43.sha256) before reading.
Fetch paulgraham.com/ramenprofitable.html with plain curl into its own
folder under agents/researcher/findings/web-sources/company/batch9/; text
via python -I to pg-ramen-2009.txt; register the TEXT key in
company_audit.py and company-brain/lookup.py. Edit company.default-alive:
school, choose-when line, evidence; audit; SKILL.md; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/focus-and-money.md (company.default-alive: Graham 2009 school, a choose-when line, one evidence quote; source noted in the file header); lookup.py and company_audit.py TEXT key pg-ramen-2009; verified.tsv (176 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-43.md (frozen, frozen-43.sha256): 4 of 6 fully supported, 2 partly
- agents/shared/findings.md → [R-179]

**Closed:** 2026-12-05

### R-180 · System-design brain: connecting tools through MCP servers

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 190). Freeze recall in
experiments/agents-recall/memory-2.md (hash appended to frozen.sha256)
before reading. Fetch with plain curl: OWASP MCP Security Cheat Sheet and
the MCP specification's "Security Best Practices" page (current version).
Register WEB keys in lookup.py and source-urls.tsv. Confirm
`grep -c "^### llm.mcp-servers"` is 0. Add the card next to
llm.tool-permissions; audit; BRANCHES.md; README; SKILL.md count;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/llm.md (llm.mcp-servers, before llm.output-untrusted; sources noted in the file header); lookup.py WEB keys mcp-owasp, mcp-spec-security; source-urls.tsv; verified.tsv (428 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/agents-recall/memory-2.md (hash appended to frozen.sha256): 7 of 8 supported, 1 partly
- agents/shared/findings.md → [R-180]

**Closed:** 2026-12-05

### R-181 · Coding-styles brain: OWASP's Secure Coding with AI on the generated-code card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 191). Freeze recall in
experiments/coding-recall/memory-owasp-ai.md (frozen-owasp-ai.sha256)
before reading. Fetch the OWASP "Secure Coding with AI" cheat sheet with
plain curl into agents/researcher/findings/web-sources/coding/owasp-ai/;
register TEXT key owaspai in coding-styles-brain/lookup.py and
style_audit.py. Edit style.reviewing-generated-code: school, a tune or
choose-when line, an evidence quote; audit; SKILL.md body; BRANCHES.md;
README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/cards/testing.md (style.reviewing-generated-code: OWASP school, a choose-when line, one evidence quote; source noted in the file header); lookup.py and style_audit.py TEXT key owaspai; coding-styles-brain/sources/owasp-secure-coding-ai.txt (gitignored); verified.tsv (120 quotes); SKILL.md body; BRANCHES.md; README; skill reinstalled
- experiments/coding-recall/memory-owasp-ai.md (frozen, frozen-owasp-ai.sha256): 5 of 7 fully supported, 1 partly, 1 not in the sheet
- agents/shared/findings.md → [R-181]

**Closed:** 2026-12-05

### R-182 · System-design brain: OWASP AI Agent Security on the tool-permissions card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 192). Freeze recall in
experiments/agents-recall/memory-3.md (hash appended to frozen.sha256)
before reading. Fetch OWASP's AI Agent Security Cheat Sheet with plain
curl; text into system-design-brain/sources/agent-owasp.txt; register the
WEB key in lookup.py and source-urls.tsv. Add branches to
llm.tool-permissions; audit; BRANCHES.md; README; reinstall; commit and
push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/llm.md (llm.tool-permissions: two branches citing agent-owasp sections; source noted in the file header); lookup.py WEB key agent-owasp; source-urls.tsv; verified.tsv unchanged in count (428 rows; the card's evidence quote is unchanged); BRANCHES.md; README; skill reinstalled
- experiments/agents-recall/memory-3.md (hash appended to frozen.sha256): 5 of 7 fully supported, 2 partly
- agents/shared/findings.md → [R-182]

**Closed:** 2026-12-05

### R-183 · System-design brain: OWASP RAG Security on the retrieval-permissions card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 193). Freeze recall in
experiments/agents-recall/memory-4.md (hash appended to frozen.sha256)
before reading. Fetch OWASP's RAG Security Cheat Sheet with plain curl;
text into system-design-brain/sources/rag-owasp.txt; register the WEB key
in lookup.py and source-urls.tsv. Add branches to llm.retrieval-permissions;
audit; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/llm.md (llm.retrieval-permissions: five branches citing rag-owasp sections; source noted in the file header); lookup.py WEB key rag-owasp; source-urls.tsv; verified.tsv (428 rows; evidence unchanged); BRANCHES.md; README; skill reinstalled
- experiments/agents-recall/memory-4.md (hash appended to frozen.sha256): 7 of 7 supported at heading level
- agents/shared/findings.md → [R-183]

**Closed:** 2026-12-05

### R-184 · Company brain: a free plan, a free trial or paid from the start

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 194). No recall test (passages read before a
recall file could be frozen; recorded on the card). Sources already
registered: lean (The Lean Startup, pdf pp. 98, 163–164), pg-ramen-2009,
revenuecat-ai-retention-2026. Confirm `grep -c "^### company.free-or-paid"`
is 0. Add the card after company.pricing in cards/money-and-people.md;
audit; BRANCHES.md; README; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/money-and-people.md (company.free-or-paid, before company.pivot-or-persevere); verified.tsv (178 quotes); BRANCHES.md; README; skill reinstalled
- no recall file: the passages were read before one could be frozen (stated on the card and in findings)
- agents/shared/findings.md → [R-184]

**Closed:** 2026-12-05

### R-185 · Company brain: the engines of growth on the distribution card

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 195). Freeze recall in
experiments/company-recall/memory-44.md (frozen-44.sha256) before reading.
Read The Lean Startup's chapter on engines of growth (key lean, PDF pages).
Replace the unsourced line on company.distribution with a cited school, a
choose-when line and an evidence quote; audit; BRANCHES.md; README;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/market.md (company.distribution: the unsourced engines line replaced with a cited school, three choose-when lines, one evidence quote); verified.tsv (179 quotes); BRANCHES.md; README; skill reinstalled
- experiments/company-recall/memory-44.md (frozen, frozen-44.sha256): 5 of 5 checked items supported, 1 not checked
- agents/shared/findings.md → [R-185]

**Closed:** 2026-12-05

### R-186 · System-design brain: what a model provider does with your data

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 196). Freeze recall in
experiments/agents-recall/memory-5.md (hash appended to frozen.sha256)
before reading. Fetch with plain curl, each into its own scratchpad
folder: Google's Gemini API Additional Terms of Service; OpenAI's API data
documentation; Anthropic's published terms or privacy-centre pages on API
data. Do not work around refusals. Register WEB keys in lookup.py and
source-urls.tsv. Confirm `grep -c "^### llm.provider-data-use"` is 0. Add
the card to cards/llm.md; audit; BRANCHES.md; README; SKILL.md count;
reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/llm.md (llm.provider-data-use, before llm.output-untrusted; sources noted in the file header); lookup.py WEB keys pd-gemini, pd-openai, pd-anthropic, pd-anthropic-terms; source-urls.tsv (with redirects noted); verified.tsv (429 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/agents-recall/memory-5.md (hash appended to frozen.sha256): 3 of 5 fully supported, 2 partly
- agents/shared/findings.md → [R-186]

**Closed:** 2026-12-05

### R-187 · System-design brain: consent and opt-out for marketing email

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 197). Freeze recall in
experiments/payments-recall/memory-4.md (hash appended to frozen.sha256)
before reading. Fetch with plain curl: FTC, "CAN-SPAM Act: A Compliance
Guide for Business"; UK Privacy and Electronic Communications (EC
Directive) Regulations 2003, regulation 22, on legislation.gov.uk. Do not
work around refusals. Register WEB keys in lookup.py and source-urls.tsv.
Confirm `grep -c "^### mail.marketing-consent"` is 0. Add the card after
mail.sender-requirements in cards/pay.md; audit; BRANCHES.md; README;
SKILL.md count; reinstall; commit and push, chained with &&. Not legal
advice.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (mail.marketing-consent, after mail.sender-requirements; sources noted in the file header); lookup.py WEB keys mail-canspam, mail-cfr316, mail-pecr22; source-urls.tsv; verified.tsv (430 rows); README and SKILL.md counts; BRANCHES.md; skill reinstalled
- experiments/payments-recall/memory-4.md (hash appended to frozen.sha256): 4 fully supported, 1 partly, 1 not checkable
- agents/shared/findings.md → [R-187]

**Closed:** 2026-12-05

### R-188 · Company brain: who owns what the AI generated

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 198). Freeze recall in
experiments/company-recall/memory-45.md (frozen-45.sha256) before reading.
Fetch with plain curl: US Copyright Office, "Copyright and Artificial
Intelligence, Part 2: Copyrightability" (PDF, copyright.gov), and the D.C.
Circuit opinion in Thaler v. Perlmutter (2025). Do not work around
refusals or TLS errors. Register TEXT keys in company_audit.py and
company-brain/lookup.py. Confirm the card ID is unused. Add the card;
audit; SKILL.md; BRANCHES.md; README; reinstall; commit and push, chained
with &&. US-specific; not legal advice.

**Blockers:** none

**Artifacts:**

- company-brain/cards/core.md (company.owning-ai-output appended; sources noted in the file header); lookup.py and company_audit.py TEXT keys uscop-ai-part2-2025, thaler-2025 (batch9; PDFs in batch9/raw-ai-copyright/); verified.tsv (181 quotes); SKILL.md "Sources covered"; BRANCHES.md; README; crafter count; skills reinstalled
- experiments/company-recall/memory-45.md (frozen, frozen-45.sha256): 6 of 7 fully supported, 1 partly
- agents/shared/findings.md → [R-188]

**Closed:** 2026-12-05

### R-189 · System-design brain: session cookie flags and token storage

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 199). Add two branches to websec.session-lifetime
from the saved OWASP Session Management Cheat Sheet (owasp-cs-session),
sections "Cookies" and "The localStorage API": the Secure, HttpOnly and
SameSite flags, and no credentials in web storage. No recall test (the
sections were read while checking coverage). Audit; BRANCHES.md; reinstall;
commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/websec.md (websec.session-lifetime: two branches citing owasp-cs-session sections); verified.tsv unchanged (evidence unchanged); BRANCHES.md; skill reinstalled
- agents/shared/findings.md → [R-189]

**Closed:** 2026-12-05

### R-190 · Four cards for the round trip's gaps: Connect liability, TCPA consent, funding customers, off-platform leakage (T-037)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 214); the user asked for it ("continue with
these"). Freeze recall before reading anything: payments-recall
memory-5.md (Connect), sms-recall memory-N.md (TCPA), company-recall
memory-46.md (the two company cards), each hashed. Then, with plain curl
and no workarounds: Stripe Connect docs (account types and liability,
destination and direct charges, application fees and refunds); eCFR 47 CFR
64.1200 and the FCC's 2024 ruling on AI-generated voices; for the company
cards, local books first (The Personal MBA on the cash flow cycle) and a
free academic source on disintermediation (Gu and Zhu, "Trust and
Disintermediation"). Register doc keys (system-design lookup.py WEB and
source-urls.tsv; company_audit.py and company-brain lookup.py). Read the
ask lines of every card in the target files and confirm each new ID is
unused. Write pay.connect-platform-liability, a privacy card on US calls
and texts, and two company cards; audit; SKILL.md bodies; BRANCHES.md;
README counts; reinstall; commit and push, chained with &&. US law cards
are not legal advice.

**Blockers:** none

**Artifacts:**

- system-design-brain/cards/pay.md (pay.connect-platform-liability), cards/privacy.md (privacy.us-calls-and-texts); lookup.py WEB, source-urls.tsv, verified.tsv (two rows, both found in the saved copy)
- company-brain/cards/focus-and-money.md (company.funding-customers), cards/market.md (company.off-platform-leakage); lookup.py TEXT and URL; company_audit.py TEXT; verified.tsv (all seven quotes found)
- experiments/payments-recall/memory-5.md (5 fully, 2 partly), sms-recall/memory-2.md (5 fully, 2 partly, 3 not checkable), company-recall/memory-46.md (5 fully, 1 partly, 3 not checkable); all hashed before reading
- SKILL.md counts (system design 432, company 55), crafter limits, README, BRANCHES.md; skills reinstalled without deleting sources
- agents/shared/findings.md → [R-190]; T-037 answered

**Closed:** 2026-12-05

### R-191 · Keep acquired companies' cases current: Cursor, Fin (T-019)

**Status:** closed
**Type:** research
**Priority:** low
**Created:** 2026-12-06
**Updated:** 2026-12-06

**Description:**
Live card in CARD.md (Card 218); the user asked to work on the free
checks, T-019 among them. No recall test: the events are after the
model's training cutoff. Fetch with plain curl, no workarounds: cursor.com
(home page and any announcement it links), the acquirer's announcement if
one is linked, fin.ai and Salesforce's newsroom for the Fin acquisition.
Update the Cursor line in company.compete-or-avoid and the Fin line in
company.pricing only where a primary, dated source confirms; register new
keys in company_audit.py and company-brain/lookup.py; add evidence only if
a quote is checked. Write a re-check rule in company-brain/SKILL.md
Limits. Audit; reinstall; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- company-brain/cards/core.md (company.compete-or-avoid: Cursor update, two quotes), cards/money-and-people.md (company.pricing: Fin update, two quotes); headers list the new sources
- company-brain/lookup.py TEXT and URL, company_audit.py TEXT, verified.tsv (all four new quotes found); SKILL.md Limits (re-check rule); skill reinstalled
- Sources saved locally (batch11): cursor.com home, Cursor blog "joining SpaceX", Salesforce press release, fin.ai and its pricing page
- agents/shared/findings.md → [R-191]; T-019 answered

**Closed:** 2026-12-06

### R-192 · Diagrams brain, batch 1: clear qualitative diagrams (T-040)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06

**Description:**
Live card in CARD.md (Card 220); the user asked for "exceptional
expertise at developing better qualitative diagrams". Recall frozen in
experiments/diagrams-recall/memory.md (DG1–DG13) before reading. Fetch
with plain curl, no workarounds: c4model.com (the model, notation, review
checklist, supplementary diagrams), Google's Technical Writing course
page on illustrations, Mermaid's flowchart syntax page. Create
diagrams-brain/ (cards/, lookup.py adapted from company-brain, SKILL.md,
sources/ gitignored, verified.tsv) and an audit script; write cards on
choosing the diagram and its level, one point per diagram, labelling
elements and arrows, a key and a title, leading the eye, and Mermaid's
limits; audit; register in crafter; BRANCHES.md; README; install; commit
and push, chained with &&.

**Blockers:** none

**Artifacts:**

- diagrams-brain/ (cards/diagrams.md: six cards; lookup.py; SKILL.md; verified.tsv, 15 quotes found; sources/ gitignored); installed
- agents/researcher/findings/cite-audit/diagrams_audit.py
- experiments/diagrams-recall/memory.md (frozen): 10 of 13 fully supported, 2 partly (DG11 Mermaid layout, now ELK and a grid layout; DG13 one entry point, inference), 1 not checkable (DG12 Tufte)
- crafter: lookup.py BRAINS, SKILL.md description, limits and round-trip step 4 (untested); README section; BRANCHES.md row
- agents/shared/findings.md → [R-192]

**Closed:** 2026-12-06

### R-193 · Canarying a path that acts on the outside world (payments, email) (T-007)

**Status:** closed
**Type:** research
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1.5h

**Description:**
Live card Card 228; the user chose to address the older threads. The
brain's sre.test-with-copies card states the problem (SRE Workbook p. 351:
synthetic load on billing can charge real cards) but no card answers what
to do instead. Recall frozen first (experiments/canary-recall/memory.md,
CR1–CR9). Then search the SRE Workbook, Building Secure and Reliable
Systems and Release It! for dark launches, shadow traffic, canaries of
stateful or side-effecting paths, and rollback of irreversible actions;
write one or two system-design cards with checked page quotes; score the
recall against what the books say.

**Blockers:** none

**Artifacts:**
- system-design-brain/cards/sre.md → sre.canary-side-effects; lookup.py WEB keys and source-urls.tsv rows for fowler-feature-toggles, github-scientist, stripe-online-migrations (saved copies local); verified.tsv (433 of 433)
- experiments/canary-recall/ (memory.md, frozen.sha256 pushed in bcdcadd before reading; results.md)
- findings [R-193]; T-007 answered; crafter and SKILL.md counts (433)
- Result: the three books give the danger and flags, not a recipe; recall 4 of 9 supported, 1 partly, 4 in no source.

**Closed:** 2026-12-06

### R-194 · Memory brain, batch 1: RAM and CPU in large data jobs, stale data, low-level layout (T-045)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 236). The user (2026-12-29) asked for material on
memory for large-scale processing, choosing RAM in large data jobs, GPU memory
and agent memory, plus "RAM usage, CPU usage, stale data in memory, Assembly or
niche language memory improvements that are often missed". This ticket is the
first part only; GPU (T-046), agent memory (T-047) and SIMD/assembly (T-048)
follow as their own cards.
1. Freeze recall in experiments/memory-recall/memory.md (M1–M17) and commit it
   before any source is fetched.
2. Fetch with plain curl, no workarounds, into
   agents/researcher/findings/web-sources/memory/ (gitignored); convert with
   `python3 -I` or pdftotext; never print a source while checking it exists.
   Candidate sources: Brendan Gregg (USE method; "CPU Utilization is Wrong";
   memory flame graphs); McSherry, Isard and Murray, "Scalability! But at what
   COST?" (HotOS 2015); Drepper, "What Every Programmer Should Know About
   Memory" (2007); Slotin, Algorithms for Modern Hardware (cache chapters);
   Raymond, "The Lost Art of Structure Packing"; Linux kernel docs on false
   sharing and cgroup v2 memory; the Go GC guide; DuckDB's memory-management
   post; Spark's tuning guide; PostgreSQL's resource settings; Nishtala et
   al., "Scaling Memcache at Facebook" (NSDI 2013).
3. Before each card, check overlap against every brain's index (cards that
   already touch this: ddia.in-memory-data, ddia.stale-reads, sdi.how-stale,
   bl.cache-modes, releaseit.what-piles-up, releaseit.per-visitor-server-state,
   kur.requests-and-limits, style.measure-first); write only what they lack,
   and point to them.
4. Create memory-brain/ (cards/, lookup.py from diagrams-brain, SKILL.md,
   sources/ gitignored, verified.tsv) and
   agents/researcher/findings/cite-audit/memory_audit.py; about eight cards;
   score the recall file against the sources; register in crafter; BRANCHES.md;
   README; install; findings; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- memory-brain/ (cards/ram-and-cpu.md: nine cards; lookup.py; SKILL.md; verified.tsv, 58 quotes found; sources/ gitignored); installed
- agents/researcher/findings/cite-audit/memory_audit.py
- experiments/memory-recall/memory.md (frozen in f9302c0, scored): 12 of 17 supported, 4 partly, 1 not checkable, 0 wrong
- crafter: lookup.py BRAINS, SKILL.md description and limits; README section; BRANCHES.md rows (built, and T-046 to T-048 planned)
- agents/shared/findings.md → [R-194]

**Closed:** 2026-12-29

### R-195 · Memory brain, batch 2: GPU memory in training and serving (T-046)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 237); the user chose T-046 (2026-12-29).
1. Freeze recall in experiments/memory-recall/gpu.md (G1–G16) and commit it
   before any source is fetched.
2. Fetch with plain curl, a few seconds apart, into
   agents/researcher/findings/web-sources/memory/ (gitignored): arXiv PDFs of
   ZeRO (1910.02054), ZeRO-Offload (2101.06840), Chen et al. sublinear memory
   (1604.06174), Korthikanti et al. (2205.05198), FlashAttention (2205.14135),
   Mixed Precision Training (1710.03740), LLM.int8() (2208.07339), QLoRA
   (2305.14314), GQA (2305.13245), PyTorch FSDP (2304.11277); PyTorch docs
   (CUDA semantics, CUDA memory snapshots, AMP, checkpoint); Hugging Face
   "Model training anatomy" and "Efficient training on a single GPU"; NVIDIA's
   "GPU Performance Background"; Horace He, "Making Deep Learning Go Brrrr".
3. Overlap: system-design cards gpu.memory-per-conversation,
   gpu.memory-reservation, gpu.continuous-batching,
   gpu.conversation-state-reuse already cover serving-side KV cache memory;
   point to them, do not repeat them. Card IDs use the prefix gpumem. so they
   cannot collide with the system-design brain's gpu.* IDs in crafter.
4. Cards in memory-brain/cards/gpu.md; extend memory_audit.py's source map;
   copy sources to memory-brain/sources/; score the recall file; update
   SKILL.md, crafter's count, BRANCHES.md, README; findings; install; commit
   and push, chained with &&.

**Blockers:** none

**Artifacts:**

- memory-brain/cards/gpu.md: eight gpumem.* cards; SKILL.md description, workflow and limits; lookup.py URLs; verified.tsv (111 quotes, all found); sources/ gitignored; installed
- agents/researcher/findings/cite-audit/memory_audit.py: batch 2 sources added
- experiments/memory-recall/gpu.md (frozen in a12e9fa, scored): 13 of 16 supported, 3 partly, 0 wrong
- crafter SKILL.md count; README; BRANCHES.md row
- agents/shared/findings.md → [R-195]
- Note: the Hugging Face "single GPU" address now serves an inference overview that includes instructions addressed to AI assistants; treated as page text, cited once for one sentence.

**Closed:** 2026-12-29

### R-196 · Memory brain, batch 3: agent memory (T-047)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 238); the user chose T-047 (2026-12-29).
1. Freeze recall in experiments/memory-recall/agent.md (A1–A16) and commit
   it before any source is fetched.
2. Fetch with plain curl, a few seconds apart, into
   agents/researcher/findings/web-sources/memory/ (gitignored): arXiv PDFs of
   Lost in the Middle (2307.03172), CoALA (2309.02427), MemGPT (2310.08560),
   Generative Agents (2304.03442), Mem0 (2504.19413), LongMemEval
   (2410.10813), LoCoMo (2402.17753), Reflexion (2303.11366), Voyager
   (2305.16291); Chroma, "Context Rot"; Anthropic, "Effective context
   engineering for AI agents" and "How we built our multi-agent research
   system"; Claude docs on the memory tool and context editing; Claude Code's
   memory page. If a page is rendered by script and has no text, drop it.
3. Overlap: awsai.memory-contamination, awsai.chunk-and-embed,
   applied.retrieval-baseline, llm.retrieval-permissions,
   llm.tool-permissions, azai.chat-state-and-recovery, gpu.prompt-caching
   (system design) already cover parts; point to them. IDs use agentmem.
4. Cards in memory-brain/cards/agent.md; extend the audit map and lookup
   URLs; copy sources; score recall; SKILL.md, crafter count, BRANCHES.md,
   README; findings; install; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- memory-brain/cards/agent.md: eight agentmem.* cards; SKILL.md description, workflow and limits; lookup.py URLs; verified.tsv (157 quotes, all found); sources/ gitignored; installed
- agents/researcher/findings/cite-audit/memory_audit.py: batch 3 sources added
- experiments/memory-recall/agent.md (frozen in 51045c7, scored): 13 supported, 2 partly (one with an error), 1 not checkable
- crafter SKILL.md count; README; BRANCHES.md row
- agents/shared/findings.md → [R-196]

**Closed:** 2026-12-29

### R-197 · Memory brain, batch 4: SIMD, branches, compiler output (T-048)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 239); the user chose T-048 (2026-12-29).
1. Freeze recall in experiments/memory-recall/lowlevel.md (L1–L16) and
   commit it before any source is fetched.
2. Fetch with plain curl, a few seconds apart, into
   agents/researcher/findings/web-sources/memory/ (gitignored): Slotin's
   chapters at en.algorithmica.org/hpc/ (simd: index, auto-vectorization,
   intrinsics, masking, reduction; pipelining: branching, branchless,
   throughput, hazards; compilation: flags, contracts, situational, precalc;
   profiling: benchmarking, noise; architecture: assembly; arithmetic:
   division); LLVM, "Auto-Vectorization in LLVM"; GCC's vectorization and
   optimisation-options pages; Agner Fog, "Optimizing software in C++".
3. Overlap: mem.access-pattern (cache lines, Drepper's SIMD step),
   mem.struct-layout, mem.false-sharing, style.measure-first (coding);
   point to them. IDs use lowlevel.
4. Cards in memory-brain/cards/lowlevel.md; extend the audit map and lookup
   URLs; copy sources; score recall; SKILL.md, crafter count, BRANCHES.md,
   README; findings; install; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**

- memory-brain/cards/lowlevel.md: seven lowlevel.* cards; SKILL.md description, workflow and limits; lookup.py URLs; verified.tsv (198 quotes, all found); sources/ gitignored; installed
- agents/researcher/findings/cite-audit/memory_audit.py: batch 4 sources added
- experiments/memory-recall/lowlevel.md (frozen in a7e10f1, scored): 14 of 16 supported, 2 partly, 0 wrong
- crafter SKILL.md count; README; BRANCHES.md row
- agents/shared/findings.md → [R-197]

**Process note:** the SKILL.md update failed its length check (1,457 characters) in a step that was not chained to the rest, so 8c0b9cc committed everything else without it; fixed in the next commit. Same lapse as the E-050 close-out: chain every step after a heredoc with &&.

**Closed:** 2026-12-29

### R-198 · Writing brain, batch 1: open sources on writing for a reader (T-050)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 243); the user chose T-050 (2026-12-31).
1. Freeze recall in experiments/writing-recall/batch1.md (W1-W20) and commit
   it before any source is fetched.
2. Fetch with plain curl, a few seconds apart, into
   agents/researcher/findings/web-sources/writing/ (gitignored): Gopen and
   Swan, "The Science of Scientific Writing" (American Scientist); Olah and
   Carter, "Research Debt" (distill.pub); the US Federal Plain Language
   Guidelines; Google's Technical Writing One and Two pages; Diátaxis
   (diataxis.fr); Orwell, "Politics and the English Language" (Orwell
   Foundation); Mensh and Kording, "Ten simple rules for structuring papers"
   (PLOS Computational Biology).
3. Left out of this batch: Williams's Style and Pinker's The Sense of Style
   (no copies in ~/code/books to check quotes against); the user's dated
   faults in ~/.claude/CLAUDE.md (a private file; this repo is public, so
   that is the user's call).
4. Overlap: plain-story (terms explained where first used, one example,
   numbers compared, why first, limits) and research-legibility (vocabulary
   census); cards point to them rather than repeat them. IDs use write.
5. writing-brain/ with cards, lookup.py (from memory-brain), SKILL.md
   (description at most 1,400 characters), verified.tsv from an audit
   script; for each card note whether its rule can be checked by code
   (input to a later check, under the user's 2026-12-30 rule that a lesson
   becomes code). Score recall; crafter list and counts; README;
   BRANCHES.md; findings; install; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**
- writing-brain/ (SKILL.md, lookup.py, cards/writing.md: 14 cards, verified.tsv: 83 quotes, all found)
- experiments/writing-recall/batch1.md (W1-W20 frozen before fetching, then scored: 19 supported, 1 partly, 0 wrong)
- agents/researcher/findings/cite-audit/writing_audit.py (exits non-zero when a quote is not found), page2text.py
- crafter/lookup.py, crafter/SKILL.md, README.md, BRANCHES.md
- agents/shared/findings.md → [R-198]

**Notes:** American Scientist's page refused automated requests (a "Just a moment" check); not worked around; the copy checked is the one at cseweb.ucsd.edu. plainlanguage.gov now redirects to digital.gov's shorter guide; the 2011 guidelines are cited from the GSA's archive on GitHub.

**RCA (Re-open: 2026-12-31):**

> The user asked whether the passages were captured well. The audit had only checked quotes after stripping punctuation and case, so it could not see lost emphasis, and the extractor had dropped italics and bold, skipped every <aside> (real notes on the Diátaxis pages and in Mensh and Kording, 40 to 200 words a page) and kept Google's "Page Summary" panel, which the page marks "Generated with AI". Seven of 83 quotes had lost emphasis that is in the original (Orwell's italicised stock phrases among them); none came from the AI panel. Fixed: page2text.py keeps *italic*, **bold** and `code`, keeps asides and drops the AI panel; writing_audit.py adds a strict pass (character for character, only line breaks ignored), and all 83 quotes now pass it. Not fixable here: the Gopen and Swan copy is a retyped Word file (2011), not the printed article, so its wording is checked only against that copy.

**Closed:** 2026-12-31 (re-closed after the RCA)

### R-199 · Writing brain, batch 2: exemplar papers and math books that describe hard problems simply (T-050)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 244); the user asked (2026-12-31) for specific
scientific papers and math books, "because they truly are good at simply
describing harder problems".
1. Freeze recall in experiments/writing-recall/batch2.md (X1-X16) and commit
   it before any source is fetched; word-for-word recollections are scored
   exact / words differ / wrong.
2. Fetch with plain curl into agents/researcher/findings/web-sources/writing/
   (gitignored), preferring the publisher's copy or a scan over a retyped
   one, and recording which: Darwin, Origin (1859, Project Gutenberg, 1st
   edition); Einstein 1905 (1923 English translation, fourmilab.ch);
   Shannon 1948; Turing 1950 (Mind); Watson and Crick 1953 (Nature);
   Feynman 1959 (Caltech Engineering and Science, 1960 scan); Knuth,
   Larrabee and Roberts, Mathematical Writing (1987); Axler, Linear Algebra
   Done Right, 4th ed. (open access); Olah et al., "Zoom In" (Distill 2020).
3. For scanned PDFs, check each quote against the page image, not only the
   OCR text.
4. Cards in writing-brain/cards/explaining.md (IDs explain.*), the passage as
   each card's story; overlap with write.* cards noted rather than repeated.
   Audit (strict pass), score recall, SKILL.md, counts, findings, install,
   commit and push, chained with &&.

**Blockers:** none

**Artifacts:**
- writing-brain/cards/explaining.md (8 explain.* cards); writing-brain/verified.tsv (118 quotes across the brain, all exact)
- writing-brain/sources/feynman.txt: passages transcribed from the page images (not shipped)
- experiments/writing-recall/batch2.md (X1-X16 frozen, then scored: 11 supported, 1 partly, 0 wrong, 4 not checkable)
- agents/researcher/findings/cite-audit/writing_audit.py: PDF line-end hyphens handled in both passes
- writing-brain/SKILL.md, crafter/SKILL.md, README.md, BRANCHES.md
- agents/shared/findings.md → [R-199]

**Notes:** Turing (OUP, 403) and Watson and Crick (Nature, landing page only) not fetched; an archive.org mirror of Turing was blocked by the session's permission check and not tried another way. The user can supply both papers. The SKILL.md description first came out at 1,586 characters; the chained length check stopped the run before any commit.

**Closed:** 2026-12-31

### R-200 · Writing brain: Turing (1950) and Watson and Crick (1953) from the user's copies (T-050)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 247). The user put both papers in
~/code/books/papers/ (2026-12-31): Turing's is a retyped Word file
(TuringTest.doc), Watson and Crick's a two-page scan with an OCR layer.
1. Extract text with pdftotext into the writing sources (rebuilt by
   writing_sources.py); for the scan, transcribe the quoted passages from
   the page images.
2. Score X8-X11 in experiments/writing-recall/batch2.md.
3. Add quotes to the explain cards (a new card only if no existing card
   holds the move), passages to passages.tsv, URLs to lookup.py; the
   papers are under copyright, so their text stays local.
4. Audit (strict), passages check, tests; SKILL.md Limits; commit and
   push, chained with &&.

**Blockers:** none

**Artifacts:**
- writing-brain/transcriptions/watson-crick.txt (local): three passages read off the page images
- writing-brain/cards/explaining.md: explain.replace-a-vague-question (new); Watson and Crick and Turing added to explain.claims-that-could-be-wrong
- writing-brain/passages.tsv: 4 passages (turing-replace-the-question, turing-conjectures, watson-crick-suggest, watson-crick-unproved), local only
- experiments/writing-recall/batch2.md: X8-X11 scored (all supported)
- writing_sources.py, passages.py, lookup.py: both sources added; SKILL.md, crafter, README, BRANCHES counts (23 cards, 28 passages)
- agents/shared/findings.md → [R-200]

**Closed:** 2026-12-31

### R-201 · Quick scoop check: is a source-graded belief atlas of the engineering canon already published? (T-055)

**Status:** closed
**Type:** research
**Priority:** high
**Created:** 2027-01-02
**Updated:** 2027-01-02
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 251). Run the scoop-check skill in quick mode
(only the user reads the result) under slug belief-atlas:
1. `scope check new belief-atlas`; write claim.md as four slots (object,
   ground truth, access, measurement) with both outcomes, before searching.
2. 12-20 logged queries over arXiv, OpenAlex and the ACL Anthology, each
   with a screen built from the slot terms; forward citations of the
   nearest one or two papers.
3. Methods reads (`scope grep`) for the nearest few, one quote per slot,
   recorded with `scope verdict`; light reads for the rest.
4. Boundary calls go to the user as plain questions; a match restates the
   claim rather than shelving it.
5. Close with "Of N candidates, K meet all four slots of claim vN", what
   was not reached, and `scope report belief-atlas`.

**Blockers:** none

**Artifacts:**
- ~/code/scooping/checks/belief-atlas/ (claim.md with the S1 boundary against OTKnow, verdicts.md, search-log.md, generated tables); committed in the scooping repository
- agents/shared/findings.md → [R-201]

**Closed:** 2027-01-02
