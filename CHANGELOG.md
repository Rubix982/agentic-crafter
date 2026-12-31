# Changelog

## 2026-11-27 · Session 1

- [O-001] Initialized project structure; opened E-001..E-004, R-001..R-003
- [E-001] 6 product-language briefs and 78-item rubrics, hash-frozen before runs — agents/engineer/workspace/greenfield-cue-test/{briefs,rubrics}
- [R-001] 132 greenfield question cards from 12 books — agents/researcher/findings/cards/
- [R-003] All 132 card citations verified against the PDFs — agents/researcher/findings/verify_citations.py
- [R-002] Merged into a 35-question list and 35-card deck — greenfield-cue-test/conditions/
- [E-002] 36 design answers across 3 conditions — greenfield-cue-test/runs/
- [E-003] Blind grading, one grader per brief — greenfield-cue-test/grades/
- [E-004] Result: recall 0.816 / 0.824 / 0.848 vs noise 0.069; card closed on its third branch — agents/shared/findings.md

## 2026-11-27 · Session 2

- [O-002] Opened phase 2 (T-001 framed chat test). Closed early on token cost; T-005 opened.
- [E-005] Design and measures for the framed chat test — agents/shared/decisions.md
- [E-006] Spike: run agents see the global CLAUDE.md and memory index — findings [E-006]; also corrected [E-004] on build-or-buy
- [E-007] User side of the chats, written blind — engineer/workspace/framed-chat-test/scripts/
- [E-008] Pre-registered item/turn grading key — framed-chat-test/prereg/
- [E-009] Ledger condition, wrapper, freeze — framed-chat-test/conditions/, frozen-before-runs.sha256
- [E-010] Runs stopped after turn 1–2 (18 chats) on cost — framed-chat-test/runs/
- [E-011] Replaced by inline pilot grading — framed-chat-test/pilot/
- [E-012] Pilot result: build-or-buy drops out of framed openings — findings [E-012]
- [E-013] T-002: the list did not crowd out build-or-buy; framing did — findings [E-013], workspace/crowdout/
- [E-014] T-003 book version (Xu ch. 10): no hidden weak spot; plain coverage 0.75 — findings [E-014], workspace/xu-rubric/
- [E-015] T-004 first half: 120/120 ledger citations faithful; handout built — findings [E-015], workspace/handout/
- [E-016] Brainstorm with the books attached: 35/41 points sourced, 22 sharpened, 1 changed, 11 added — findings [E-016], workspace/brainstorm/
- [E-017] System-design brain shipped as a skill — ~/.claude/skills/system-design-brain/ (source: engineer/workspace/system-design-brain/); project closed
- [R-004] SRE ch. 16 canarying: 7 cards added, 7/7 quotes verified; skill reinstalled (139 cards) — findings [R-004]
- [R-005] SRE ch. 14 configuration design: 6 cards, 6/6 verified; skill now 145 cards — findings [R-005]
- [R-006] SRE ch. 9 incident response: 6 cards, 6/6 verified; skill now 151 cards — findings [R-006]
- [R-007] SRE ch. 10 postmortems: 6 cards, 6/6 verified; skill now 157 cards — findings [R-007]
- [R-008] SRE ch. 8 on-call: 7 cards, 7/7 verified; skill now 164 cards — findings [R-008]
- [R-009, R-010] SRE ch. 4 monitoring + ch. 17 team overload: 7 cards, 7/7 verified; skill now 171 cards — findings [R-009, R-010]
- [R-011, R-012] SRE ch. 6 toil, ch. 5 burn-rate alerting, ch. 1 incentives: 7 cards, 7/7 verified; skill now 178 cards — findings [R-011, R-012]
- [R-013 b1–2] SDI ch. 4–8: 8 cards, 8/8 verified; skill now 186 cards — findings [R-013]
- [R-013] SDI ch. 4–15 complete: 18 cards, 18/18 verified; skill now 196 cards — findings [R-013]
- [R-014 part 1] DDIA ch. 3, 4, 10: 9 cards, 9/9 verified; skill now 205 cards — findings [R-014]
- [R-014 complete, R-015] DDIA gap-fill ch. 6–9, 11: 10 cards, 10/10 verified; skill now 215 cards — findings [R-015]
- [R-016] BSRS ch. 7, 14–16, 18: 7 cards, 7/7 verified; skill now 222 cards — findings [R-016]
- [R-017] DDD ch. 3, 5, 6, 9, 16: 12 cards, 12/12 verified; ch. 10 deferred to T-006; skill now 234 cards — findings [R-017]
- [E-018] Retrieval test at 234 cards: match-count search fell 48%→30% top-15 recall on E-016's links; BM25 holds 41%; search switched to BM25, index stays primary — findings [E-018]
- [R-018] Accelerate (5) + Advanced Microservices (7): 12 cards, 12/12 verified on the exact page; lookup.py page takes stepped offsets; skill now 246 cards — findings [R-018]
- [R-019] T-009 exact-page audit: 245/246 evidence quotes on the cited page (1 by eye), 1 off-by-one fixed (ddd.rule-as-object); verify.py made exact — findings [R-019]
- [R-020] Multi-tenant SaaS (AWS whitepapers + Azure guide): 7 cards, 7/7 verified; first web sources, saved in the skill; skill now 253 cards — findings [R-020]
- [R-021] Local-first software (Onward! 2019): 6 cards, 6/6 verified; web PDFs read as plain text; skill now 259 cards — findings [R-021]
- [R-022] AWS Builders' Library, 8 articles: 8 cards, 8/8 verified; fallback disagreement recorded on both sides; skill now 267 cards — findings [R-022]
- [R-023] LLM features (OWASP LLM Top 10 2025, Anthropic agents): 7 cards, 7/7 verified; SKILL.md coverage paragraph updated; skill now 274 cards — findings [R-023]
- [R-024] DORA 2024 report: 3 cards, 3/3 verified; accelerate.delivery-metrics revised (books differ); skill now 277 cards — findings [R-024]
- [R-025] Google API Improvement Proposals: 5 cards, 5/5 verified; skill now 282 cards — findings [R-025]
- [E-019] Search test at 282 cards: no crowding (39% → 39%); whole design points 43% vs 3 keywords 24%; web cards 59%; SKILL.md and lookup.py updated — findings [E-019]
- [E-020] Brain on three AI-service designs: 57 points, 41 sharpened, 2 changed, 9 added; recurring gap = evaluation/hallucination — findings [E-020]
- [R-026] applied-llms.org: 8 cards (evals, hallucination guardrails, pinning, retrieval, HITL, buy vs build, hosting), 8/8 verified; skill now 290 cards — findings [R-026]
- [R-027] Chip Huyen genAI platform: 5 cards (gateway, router, PII masking, guardrails vs streaming, cache layers), 5/5 verified; fallback disagreement recorded; skill now 295 cards — findings [R-027]
- [R-028] Azure AI architecture guidance: 7 vendor-neutral cards (gateway risks, chargeback, conversation ownership, chat state, agents as code, agent boundaries, private traffic), 7/7 verified; T-008 answered; skill now 302 cards — findings [R-028]
- [R-029] AWS Generative AI Lens: 8 vendor-neutral cards (handoff, agent run limits, derived data, platform split, guardrail scope, combined access, memory contamination, chunk and embed), 8/8 verified; two disagreements recorded; skill now 310 cards — findings [R-029]
- [E-021] Glean-style design rerun against 28 new AI cards: 13 new points, 9 sharpen, 0 change; hallucination gap closed, privacy-eval gap partly, ranking still open — workspace/ai-rerun/, findings [E-021]
- [R-030] Search ranking evaluation: 5 cards from IR book ch. 8, Joachims 2005, Thomas 2024 (test sets, metric, A/B, clicks, model labels), 5/5 verified; ranking-quality gap closed; skill now 315 cards — findings [R-030]
- [R-031] Enumerated free GPU-serving sources against six bridge rows; production write-ups (Mooncake, DeepSeek) recommended first — findings [R-031]
- [R-032] GPU serving: 6 cards from Mooncake and DeepSeek (two latency targets, overload admission, tokens not requests, state reuse, memory per conversation, capacity over the day), all verified; one source dropped at the user's request; skill now 321 cards — findings [R-032]
- [R-033] App side of GPU limits: 4 cards from provider docs and the AWS lens (provider limits, prompt caching, defer to batch, cap reply length), all verified; skill now 325 cards — findings [R-033]
- [E-023] ChatGPT answer rerun against 10 GPU cards: 1 change, 4 sharpen, 4 new, 1 skip; not-covered item partly closed — workspace/ai-rerun/chatgpt-delta.md, findings [E-023]
- [R-034] Batching: 2 cards from Orca and vLLM (per-step batching, memory reservation), verified; skill now 327 cards — findings [R-034]
- [E-024] Search check at 327 cards: new cards 65% reachable; older cards crowded 39% -> 31%; SKILL.md updated — retrieval-test/run_e024.txt, findings [E-024]
- [E-025] Search now returns top 20 (recall on the original links back to 39%, new-card set 69%, ~175 tokens per search) — decisions [E-025]
- [E-026] Skill moved to system-design-brain/ at the repo top level; README added; audit and search test reproduce exactly — decisions [E-026]
- [E-027] Experiments moved to experiments/ with an index and README links; data-only scripts reproduce exactly — decisions [E-027]
- [E-028] Skill works without books: verified.tsv and source-urls.tsv shipped, page falls back to recorded checks; show no longer drops 18% of branch lines — decisions/findings [E-028]

## 2026-11-28 · Session close

- Session closed at the user's request. Resume points in plan.md; threads T-011 to T-013 opened; E-022 blocked on the user's design points.
- [E-029] Coding-styles recall check: 34 of 36 claims about SICP, Clean Code, Refactoring accurate (94%), 0 invented; build a small disagreement-centred brain — experiments/coding-recall/, findings [E-029]
- [R-036] Coding-styles brain started: 6 decision cards (SICP, Clean Code, Refactoring), 18/18 quotes checked, niche points on every card; skill at coding-styles-brain/ — findings [R-036]
- [R-037] Coding-styles brain batch 2: 4 functional-voice cards (errors, parse at the boundary, effects at the edges, modularity glue), 29/29 quotes checked; recall of six FP sources 14/16 — findings [R-037]
- [R-038] Coding-styles brain batch 3: simplicity dial, 3 cards (duplication or abstraction, simple not easy, build for now) plus Carmack on function size, 39/39 quotes; recall of the five essays 15/15; threads T-014 to T-016 opened — findings [R-038]
- [E-030] Change-cost benchmark designed and built: pilot task, held-out tests validated against references and mutants, dry run produces every measure; billed pilot awaits approval — experiments/change-cost/, decisions [E-030]
- [E-031] Change-cost pilot: 4 runs, $3.50, all pass every held-out test; harness works and the brain condition uses the cards; the pricing task has a ceiling, so the full run needs harder, multi-change tasks — findings [E-031]
- [E-032] Mock-heavy sync task (3 steps, 20 seeded bugs) and tests-as-specification measure built and validated by dry run — experiments/change-cost/, findings [E-032]
- [E-033] Mock-heavy pilot (6 runs, $11.19): every run correct and every run's tests catch all 20 seeded bugs; variation is in beyond-spec behaviour and brittle whole-dict assertions — findings [E-033]

## 2026-11-28 · Session close (second)

- Coding-styles brain built (13 cards) and the change-cost benchmark with two pilots; resume points in plan.md.

## 2026-12-03 · Session

- [R-039] Company brain started: 3 cards setting Lean Startup, Sprint, Zero to One and Innovator's Dilemma against 2025–2026 cases (Lovable, Cursor, YC W26, Polsia); 11/11 quotes; recall 17/19 — findings [R-039]
- [R-040] Company brain batch 2: first customers (Harvey) and distribution (Lovable, Harvey, Polsia), classic advice held; 17/17 quotes — findings [R-040]
- [E-034] crafter/: one entry point across the three brains; small brains found every expected card, the system-design brain needs its own vocabulary (T-018) — findings [E-034]

## 2026-12-04 · Session

- [R-041] Company brain batch 3: pricing (Fin, Cursor), pivot or persevere (Melius; Loudcloud/Opsware), first hires (forward-deployed engineers); classic advice held with changed units; 35/35 quotes; recall 21/21 — findings [R-041]
- [R-042] Company brain batch 4: what not to build (The Goal vs The 80/20 Principle; Relay, Huxe absorbed by platforms) and raise or bootstrap (Base44, Thinking Machines Lab); both held; 49/49 quotes; recall 16/17 — findings [R-042]
- [R-043] Company brain, deciding under uncertainty: trust your estimate (Kahneman; METR trial), feedback and delays (Meadows; DORA 2025), circle of competence (Great Mental Models; Moltbook, CVE-2025-48757); 68/68 quotes; recall 23/23 — findings [R-043]
- [E-035] Company brain test: retrieval 6/6 briefs with a gold card in the top 3; consulting the brain raised card-only points per brief from 1.67 (plain) and 1.33 (placebo) to 3.17, basics level, $1.96 — experiments/company-test/results.md, findings [E-035]
- [E-036] Company brain, second sample and blind judging: delivery replicated (3.33 against 0.83), but a blind judge rated brain answers 5.71 against 8.58 plain, below plain in 24/24; citations crowded out specific advice; README and SKILL.md corrected; T-020 to T-022 opened — experiments/company-test/results.md, findings [E-036]

## 2026-12-04 · Session (continued, independent run)

- [R-044] Coding-styles brain, testing branch: 4 cards (test first, mocks or real, changing untested code, examples or properties); 55/55 quotes; recall 23/24 — findings [R-044]
- [R-045] System-design brain, web-app security checklist: 6 websec.* cards from the OWASP Cheat Sheets, Moltbook and CVE-2025-48757 as stories; 333 cards; recall 20/21 — findings [R-045]
- [R-046] System-design brain, database depth: 6 cards from High Performance MySQL and SQL Cookbook (measure first, index order, random keys, blocking ALTERs, deep OFFSET, NOT IN with NULLs); 339 cards; recall 11/12 checked — findings [R-046]
- [R-047] System-design brain, flow and delivery: 5 cards from Toyota Production System, The Phoenix Project, The Art of Agile Development; 344 cards; recall 15/16 — findings [R-047]
- [R-048] System-design brain, infrastructure for a small team: 4 cards from Terraform in Action, Docker Deep Dive, Load Balancing with HAProxy; 348 cards — findings [R-048]
- [R-049] Company brain, leading the first team: 2 cards (trust and conflict; giving control to people and AI agents) from Lencioni and Marquet, with Gallup 2025; 74/74 quotes — findings [R-049]
- [R-050] System-design brain, infrastructure part 2: Kubernetes liveness vs readiness, requests and limits, CI pinning and least privilege; 351 cards (card opened late, noted) — findings [R-050]
- [R-051] System-design brain, ML project hygiene: 3 cards from Géron's Hands-On Machine Learning (2nd ed.); 354 cards — findings [R-051]
- [R-052] System-design brain, networking for app builders: 3 cards from Kurose & Ross 7th ed.; 357 cards — findings [R-052]
- [R-053] Company brain, decide branch: state the problem first (Cracked It!), three-point estimates (The Clean Coder); 79/79 quotes; 17 cards — findings [R-053]
- [R-054] System-design brain: two-factor authentication on privileged accounts (Practical Cloud Security); NGINX rate limiting not carded (no source depth); 358 cards — findings [R-054]
- [R-055] System-design brain: acceptance criteria first (Podeswa); story splitting not carded (partial copy); 359 cards — findings [R-055]
- [R-056] System-design brain: payment webhooks, idempotency keys, email sender requirements (Stripe, Google docs); 362 cards (process lapse noted) — findings [R-056]
- [R-057] System-design brain, web product quality: Core Web Vitals, WCAG 2.2 accessibility baseline; 364 cards — findings [R-057]
- [R-058] System-design brain: dependencies (packages models invent, inspect before adopting, install what you reviewed); 367 cards — findings [R-058]
- [R-059] System-design brain: HTTP caching (personal responses never in shared caches, versioned static assets); 369 cards — findings [R-059]
- [R-060] System-design brain: TLS (automated certificate renewal under shrinking lifetimes, HTTPS-only with HSTS); 371 cards — findings [R-060]
- [R-061] System-design brain: cloud spend (budgets alert, they do not cap; spend caps, budget actions); rate limiting at the edge marked covered; 372 cards — findings [R-061]
- [R-062] System-design brain: GDPR duties (72-hour breach notice; processors and one-month requests; EU representative); 374 cards — findings [R-062]
- [R-063] System-design brain: EU AI Act transparency duties (Article 50 as amended by the AI Omnibus); 375 cards — findings [R-063]
- [R-064] System-design brain: password rules and passkeys (NIST SP 800-63B-4); 376 cards — findings [R-064]
- [R-065] System-design brain: card-payment scope (PCI DSS SAQ by integration; 2025 SAQ A change); 377 cards — findings [R-065]
- [R-066] Company brain: search as a channel when AI summaries answer first (Pew 2025 vs Google; The Personal MBA on permission); 18 cards — findings [R-066]
- [R-067] Coding-styles brain: comments or self-explaining code (Clean Code, Refactoring, Knuth, SICP); 18 cards — findings [R-067]
- [R-068] System-design brain: feature flags (kinds, lifetimes, removal; Knight Capital 2012); 378 cards — findings [R-068]
- [R-069] Coding-styles brain: naming, descriptive or concise (Clean Code ch. 2, Pike 1989); 19 cards — findings [R-069]
- [R-070] System-design brain: app store rules that shape a mobile product (deletion, in-app purchase, login, third-party AI consent); 379 cards — findings [R-070]
- [E-037] Skill descriptions trimmed to fit the listing (system design 5,843 → 1,400 chars; company 2,158 → 1,309; coding 1,614 → 1,183), "Use when" now visible; T-023 answered — decisions [E-037]
- [R-072] System-design brain: changing stored data in steps (expand, migrate, contract; Stripe four-step migration); 380 cards — findings [R-072]
- [R-073] Company brain: the first sales conversations (Carnegie, The Personal MBA, forward-deployed engineers 2026); 19 cards — findings [R-073]
- [R-074] System-design brain: scheduled jobs (double, missed, late and dropped runs; Kubernetes, GitHub Actions); 381 cards — findings [R-074]
- [R-075] System-design brain: storing times (instants, future local times, floating dates; W3C, Skeet); 382 cards — findings [R-075]
- [R-076] System-design brain: sending webhooks to customers (signing, retries, SSRF); incident communication marked covered; 383 cards — findings [R-076]
- [R-074/R-075 correction] The system-design description never received "scheduled jobs" and "time zones" (a length guard skipped the first edit silently, so the second had nothing to match); added now, with assertions on every description edit
- [R-077] System-design brain: controlling what search engines index (robots.txt, noindex, Google-Extended); 384 cards — findings [R-077]
- [R-078] Coding-styles brain: concurrency, shared memory with locks or messages (SICP, Effective Go, Armstrong); 20 cards — findings [R-078]
- [R-079] System-design brain: cookie and tracker consent (EDPB taskforce and guidelines; UK 2026 analytics exception); 385 cards — findings [R-079]
- [R-080] System-design brain: application logging (what to record, what never to log, log injection); 386 cards — findings [R-080]
- [R-081] Coding-styles brain: static or dynamic types (Cardelli, Gao et al. 2017, Hickey); 21 cards — findings [R-081]
- [R-082] System-design brain: keyword search inside the product (PostgreSQL full text, pg_trgm); tested backups marked covered; 387 cards — findings [R-082]
- [R-083] System-design brain: issuing API keys to customers (token format, secret scanning, OWASP API2); 388 cards — findings [R-083]
- [R-084] System-design brain: SMS verification abuse (SMS pumping); 389 cards — findings [R-084]
- [R-085] System-design brain: text for many languages (UTF-8, personal names, CLDR plurals); 390 cards — findings [R-085]
- [R-086] System-design brain: serving user-uploaded files safely (separate origin, headers, expiring links); 391 cards — findings [R-086]
- [R-087] Coding-styles brain: inheritance or composition (Refactoring, Effective Go); process lapse recorded; 22 cards — findings [R-087]
- [R-088] Company brain: hearing the brutal facts (Good to Great, 2026 AI shutdowns); 20 cards — findings [R-088]
- [R-089] System-design brain: children's data and age checks (COPPA 2025 amendments, UK Online Safety Act); 392 cards — findings [R-089]
- [R-090] Coding-styles brain: fail fast or program defensively (The Pragmatic Programmer, Armstrong); 23 cards — findings [R-090]
- [E-038] Search spike: stemming and synonyms gave no top-20 gain on 20 fresh questions (23/24 for all; ceiling effect); search unchanged; T-018 answered, T-024 opened — findings [E-038]
- [R-091] Company brain: paying and motivating the first people (Drive; Kuvaas & Ding 2025); 21 cards — findings [R-091]
- [R-092] System-design brain: normalise or denormalise the schema (Elmasri & Navathe); 393 cards — findings [R-092]
- [R-093] Company brain: one-on-ones with the first team (Managing Humans; Gallup 2025); 22 cards — findings [R-093]
- [R-094] System-design brain: turning text into index terms (Introduction to Information Retrieval ch. 2); 394 cards — findings [R-094]
- [R-095] System-design brain: AI agents optimise the measure, not the intent (AIMA; METR 2025); 395 cards — findings [R-095]
- [R-096] Company brain: interviewing engineers when candidates have AI (Cracking the Coding Interview; Pichai 2025); 23 cards — findings [R-096]
- [E-039] Company brain description: four book titles plus "and others"; full sources moved to the body (1,371 → 1,174 characters) — decisions [E-039]
- [R-097] Coding-styles brain: pass dependencies in or reach for them (Clean Code, GOOS, WELC); 24 cards — findings [R-097]
- [R-098] Coding-styles brain: code review (Google Engineering Practices); 25 cards — findings [R-098]
- [R-099] System-design brain: dev/prod parity and disposable processes (Twelve-Factor App); 396 cards — findings [R-099]
- [R-100] System-design brain: CORS allow-list (MDN; OWASP HTML5 cheat sheet); 397 cards — findings [R-100]
- [R-101] System-design brain: CSRF defences (OWASP); 398 cards — findings [R-101]
- [R-102] System-design brain: Content Security Policy (OWASP); 399 cards — findings [R-102]
- [R-103] System-design brain: mass assignment and property-level authorisation (OWASP); 400 cards — findings [R-103]
- [R-104] System-design brain: session lifetime (timeouts, renewal, logout; OWASP); 401 cards — findings [R-104]
- [R-105] System-design brain: open redirects (OWASP); 402 cards — findings [R-105]
- [R-106] System-design brain: error responses that leak internals (OWASP); 403 cards — findings [R-106]
- [R-107] System-design brain: running containers with least privilege (OWASP Docker cheat sheet); 404 cards — findings [R-107]
- [R-108] System-design brain: third-party scripts on your pages (OWASP); 405 cards — findings [R-108]
- [R-109] System-design brain: JWT verification (IETF RFC 8725); 406 cards — findings [R-109]
- [R-110] Coding-styles brain: optimise up front or measure first (Pike; The Pragmatic Programmer); process lapse recorded; description writers list shortened; 26 cards — findings [R-110]
- [R-111] System-design brain: GraphQL query limits and field-level access (OWASP; graphql.org); 407 cards — findings [R-111]
- [R-112] Coding-styles brain: debugging (The Pragmatic Programmer; Pressman & Maxim); stale card count in SKILL.md corrected; 27 cards — findings [R-112]
- [R-113] System-design brain: OWASP ASVS 5.0, choosing a verification level; 408 cards — findings [R-113]
- [R-114] System-design brain: story maps for the first release and splitting stories into thin vertical slices (Patton; Wake; Lawrence); 410 cards — findings [R-114]
- [R-115] System-design brain: what the internet can reach (NSA/CISA AA23-278A; AWS VPC and RDS docs); 411 cards — findings [R-115]
- [R-116] Coding-styles brain: pairing with a person or an AI, or review afterwards (Clean Coder; Cockburn & Williams; Peng et al.; METR); 28 cards — findings [R-116]
- [R-117] System-design brain: load-balancing algorithm and sticky sessions (Ramirez, HAProxy); 412 cards — findings [R-117]
- [R-118] Company brain: is it working (Lean Startup cohorts; Andreessen; Vohra/Ellis survey; RevenueCat 2026); 24 cards — findings [R-118]
- [R-119] Company brain: founder foundations (Zero to One; IRS Form 15620; 26 U.S.C. 83); 25 cards — findings [R-119]
- [R-120] System-design brain: pay.webhook-events widened to GitHub (no new card; the receiver was already covered); 412 cards — findings [R-120]
- [R-121] System-design brain: OAuth sign-in with outside providers (IETF RFC 9700); 413 cards — findings [R-121]
- [R-122] Company brain: do things that don't scale (Graham 2013; Lean Startup concierge MVP; TechCrunch 2026); 26 cards — findings [R-122]
- [R-123] System-design brain: password reset and email sign-in links (OWASP Forgot Password Cheat Sheet); 414 cards — findings [R-123]
- [R-124] Coding-styles brain: formatting (Effective Go; Google review guide; Clean Code ch. 5); 29 cards — findings [R-124]
- [R-125] System-design brain: money amounts (Stripe currencies; PostgreSQL numeric and money; Python decimal); 415 cards — findings [R-125]
- [E-040] System-design brain: last unverified quote fixed (Release It! p. 155, pull-quote interleaving); audit 0 not found — ticket E-040
- [R-126] System-design brain: adding two-factor sign-in for users (OWASP Multifactor Authentication Cheat Sheet); 416 cards — findings [R-126]
- [R-127] Company brain: raising a first round with SAFEs (YC post-money safe user guide; Carta refused plain fetch); 27 cards — findings [R-127]
- [R-128] System-design brain: push notification device tokens (Firebase registration management guide); 417 cards — findings [R-128]
- [R-129] Company brain: letting people go (Horowitz); 28 cards — findings [R-129]

## 2026-12-05 · Session (continued after midnight)

- [R-130] Company brain: management debt and politics (Horowitz); 29 cards — findings [R-130]
- [R-131] Company brain: positioning (Moore, Crossing the Chasm); 30 cards — findings [R-131]
- [R-132] Company brain: lead bullets (Horowitz; recall misattributed the line, corrected); 31 cards — findings [R-132]
- [E-041] README card count and BRANCHES proposed rows brought up to date — ticket E-041
- [R-133] System-design brain: rate limiting at the edge with NGINX limit_req (nginx.org); 418 cards — findings [R-133]
- [R-134] Company brain: negotiating the first deals (The Personal MBA); 32 cards — findings [R-134]
- [R-135] Coding-styles brain: rewrite or refactor (Spolsky 2000; Fowler); 30 cards — findings [R-135]
- [R-136] Company brain: the struggle (Horowitz); 33 cards — findings [R-136]
- [R-137] Company brain: peacetime or wartime (Horowitz); 34 cards — findings [R-137]
- [R-138] Company brain: programming the culture of a small company (Horowitz); 35 cards — findings [R-138]
- [R-139] Company brain: should you sell the company (Horowitz; Base44 2025); recall 1 of 5; 36 cards — findings [R-139]
- [R-140] Company brain: performance oversupply (Christensen, The Innovator's Dilemma ch. 9); 37 cards — findings [R-140]
- [R-141] Company brain: running a customer interview with a prototype (Sprint); 38 cards — findings [R-141]
- [R-142] Company brain: sunk costs (Kahneman); pivot card points to it; 39 cards — findings [R-142]
- [R-143] Company brain: first principles (The Great Mental Models); 40 cards — findings [R-143]
- [R-144] Company brain: leverage points (Meadows); 41 cards — findings [R-144]
- [R-145] Company brain: the hedgehog concept (Collins, Good to Great ch. 5); 42 cards — findings [R-145]
- [R-146] Company brain: first who, then what (Collins, Good to Great ch. 3); 43 cards — findings [R-146]
- [R-147] Company brain: the flywheel and the doom loop (Collins), disagreement with pivot-or-persevere stated on both cards; 44 cards — findings [R-147]
- [R-148] Company brain: bored people quit (Lopp); 45 cards — findings [R-148]
- [R-149] Coding-styles brain: third-party code at the boundary (Clean Code ch. 8); 31 cards — findings [R-149]
- [R-150] Coding-styles brain: code smells (Beck and Fowler, Refactoring ch. 3); 32 cards — findings [R-150]
- [R-151] Coding-styles brain: function arguments (Clean Code ch. 3; Refactoring); 33 cards — findings [R-151]
- [R-152] Coding-styles brain: programming by coincidence (The Pragmatic Programmer); 34 cards — findings [R-152]
- [R-153] Coding-styles brain: broken windows (The Pragmatic Programmer); 35 cards — findings [R-153]
- [E-042] Coding-styles description: shorter source list, room for new topics — ticket E-042
- [R-154] Coding-styles brain: testing the tests (The Pragmatic Programmer); 36 cards — findings [R-154]
- [R-155] Coding-styles brain: DRY (The Pragmatic Programmer) added to the duplication card, inferred branch now sourced; 36 cards — findings [R-155]
- [R-156] Coding-styles brain: reviewing generated code (Pearce et al. 2022; Perry et al. 2023); 37 cards — findings [R-156]
- [R-157] System-design brain: non-functional requirements (Sommerville, Software Engineering 9E ch. 4); 419 cards — findings [R-157]
- [R-158] System-design brain: checking requirements before building (Sommerville 9E §4.6); 420 cards — findings [R-158]
- [R-159] Company brain: the top risks (Sommerville §22.1); 46 cards — findings [R-159]
- [R-160] Coding-styles brain: Lehman's laws (Sommerville §9.2) added to the broken-windows card; 37 cards — findings [R-160]
- [R-161] Company brain: default alive or default dead (Graham 2014, 2015; a16z 2026); 47 cards — findings [R-161]
- [R-162] Company brain: running a raise (Graham 2013; Wilson Sonsini Q1 2026); 48 cards — findings [R-162]
- [R-163] Company brain: 2026 SAFE figures (Wilson Sonsini Q1 2026) on the SAFEs card — findings [R-163]
- [R-164] Company brain: when the date is fixed and the work does not fit (Clean Agile; Mythical Man-Month ch. 2); 49 cards — findings [R-164]
- [R-165] Company brain: signal or noise, variation in the numbers (Scholtes, The Leader's Handbook; Kahneman); 50 cards — findings [R-165]
- [R-166] System-design brain: many small queries or one (High Performance MySQL); 421 cards — findings [R-166]
- [R-167] System-design brain: loading related rows in an ORM (Django 6.1, Rails, SQLAlchemy docs); 422 cards — findings [R-167]
- [E-043] System-design lookup: page no longer prints a fixed fetch date for web documents — ticket E-043
- [R-168] Company brain: weekly growth rate (Graham, "Startup = Growth") on the is-it-working card — findings [R-168]
- [R-169] System-design brain: what a dependency's licence obliges (MIT, Apache 2.0, GPL v3, AGPL v3 texts); 423 cards — findings [R-169]
- [R-170] Company brain: which entity and where (YC FAQ; IRS; Delaware franchise tax); 51 cards — findings [R-170]
- [R-171] System-design brain: recurring charges and cancelling (ROSCA; Eighth Circuit 2025; FTC 2026; BGB 312k); 424 cards — findings [R-171]
- [R-172] System-design brain: personal data leaving the EU (GDPR Articles 44–46, 49; Commission adequacy list); 425 cards — findings [R-172]
- [R-173] System-design brain: tax on digital sales to consumers abroad (EU One Stop Shop; HMRC); 426 cards — findings [R-173]
- [R-174] System-design brain: file-uploads card widened (bypasses, decompression, image re-encoding, config overrides, public files) — findings [R-174]
- [E-044] Audits fail on duplicate card IDs — ticket E-044
- [R-175] System-design brain: the European Accessibility Act (Ireland's S.I. 636/2023; European Commission); 427 cards — findings [R-175]
- [R-176] Coding-styles brain: how much one class should do (Clean Code ch. 10; Clean Architecture ch. 7; Refactoring smells); 38 cards — findings [R-176]
- [R-177] Coding-styles brain: Liskov substitution (Clean Architecture ch. 9) on the inheritance card — findings [R-177]
- [R-178] Coding-styles brain: dependency inversion (Clean Architecture ch. 11) on the dependencies card — findings [R-178]
- [R-179] Company brain: ramen profitability (Graham 2009) on the default-alive card — findings [R-179]
- [R-180] System-design brain: connecting tools through MCP servers (OWASP; MCP security best practices 2026-07-28); 428 cards — findings [R-180]
- [R-181] Coding-styles brain: OWASP Secure Coding with AI on the reviewing-generated-code card — findings [R-181]
- [R-182] System-design brain: approvals bound to the exact tool call (OWASP AI Agent Security) on the tool-permissions card — findings [R-182]
- [R-183] System-design brain: OWASP RAG Security on the retrieval-permissions card — findings [R-183]
- [R-184] Company brain: a free plan, a free trial or paid from the start (Lean Startup; Graham; RevenueCat 2026); 52 cards — findings [R-184]
- [R-185] Company brain: the engines of growth, with Ries's numbers and pages, on the distribution card — findings [R-185]
- [R-186] System-design brain: what a model provider does with your data (Gemini, OpenAI, Anthropic terms); 429 cards — findings [R-186]
- [E-045] Crafter: card counts brought up to date — ticket E-045
- [R-187] System-design brain: consent and opt-out for marketing email (CAN-SPAM; 16 CFR 316.3; UK PECR reg. 22); 430 cards — findings [R-187]
- [R-188] Company brain: who owns what the AI generated (US Copyright Office 2025; Thaler v. Perlmutter); 53 cards — findings [R-188]
- [R-189] System-design brain: session cookie flags and no tokens in web storage, on the session card — findings [R-189]

## 2026-12-05 · Session (T-020)

- [E-046] Company brain: revised workflow (answer from the founder's situation first, cards only to change it) closes the blind-judged quality gap, 7.92 against plain 7.96, while the old workflow stays 2.4 below; shipped in company-brain/SKILL.md; $7.36 — experiments/company-test/results.md, findings [E-046]
- [E-048] Company brain: stale card counts in its SKILL.md body replaced by a per-file map — ticket E-048
- [E-047] System-design brain judged blind: earlier workflow 6.00 vs plain 8.46 (crowd-out, as the company brain); revised workflow 8.58 vs 7.62, best in 21 of 24; shipped; T-026, T-027 opened; $19.29 — experiments/sd-judge/results.md, findings [E-047]
- [E-050] Coding-styles brain judged blind: earlier workflow 6.54 vs plain 8.62 (crowd-out); revised 7.71 vs 8.04, level not better; shipped; T-028 opened; $10.64 — experiments/code-judge/results.md, findings [E-050]
- [E-051] Revised brain workflows on 24 public questions, two Claude judges: level with plain (held in 5 of 6 brain-and-judge cells, mean +0.04; coding under Sonnet −0.75); Limits updated in all three brains — experiments/public-briefs/results.md
- [E-052] Reverse-architecture test stopped by its rule: no funded company with a post-cutoff whole-system write-up found (0 of 16 queries, 300 aggregator posts, 94 HN stories); $0 — experiments/reverse-arch/results.md
- [E-053] Older write-ups with name-stripped pages: stopped by its rule, at most 1 qualifying company in 548 HN stories since 2023; $0 — experiments/reverse-arch/results.md
- [E-054] Stacks scored against job postings: stopped by its rule, 2 of 60 young YC companies' postings name 8+ technologies; $0.05 — experiments/reverse-arch/results.md
- [E-055] Stacks inferred from ten YC companies' pages, scored against their job postings: pages 0.31, generic template 0.48, name alone 0.43, brain 0.33; Limits and README updated; $16.97 — experiments/reverse-arch/results.md
- [E-056] Business-level analyses of ten companies (local); capability maps from marketing pages cover 0.72 of their docs sections; $0 — experiments/reverse-arch/results.md
- [E-057] System definition for one company with both brains (pilot): 40 points, 29 sharpened, 1 changed, 5 added; local output; $0 — experiments/reverse-arch/results.md
- [E-058] System definitions for seven companies via paid sessions with both brains: 2–4 changes, 7–25 additions each, spot-checked changes supported; two left at the $12 cap; $12.56 — experiments/reverse-arch/results.md
- [E-049] Refused commands in brain sessions fixed by asking for one plain python3 command per lookup (0 refusals in seven sessions); line added to all four skills — agents/shared/decisions.md
- [E-058] Addendum: last two companies done (cap raised by the user to $16.50); all ten companies have system definitions; $16.63 total — experiments/reverse-arch/results.md
- [E-059] Round trip through the three brains on one company: first release 16 → 4 modules, 9 capabilities dropped; deferral 27.5% (bar 30%), not shipped automatically; $0 — experiments/reverse-arch/results.md
- [E-060] Round trip vs plain first-release cut, judged blind: round trip 8 of 8 (+1.06); shipped as crafter's round-trip workflow; first run failed on caps (RCA); $10.94 — experiments/reverse-arch/results.md
- [E-061] Control: a plain session told the judges' criteria still lost to the round trip 8 of 8 (+1.00); crafter section updated; $1.54 — experiments/reverse-arch/results.md
- [R-190] Four cards for the round trip's gaps (Stripe Connect liability, US calls and texts, funding customers' costs, off-platform leakage); recall 15 of 20 checkable claims fully supported — agents/shared/findings.md
- [E-062] Round trip for the eight remaining companies; all ten now have first-release designs (local); $10.85 — experiments/reverse-arch/results.md

## 2026-12-06 · Session (free checks: T-025, T-024, T-013, T-012, T-011, T-019)

- [E-063] Recall misses by claim class: no clustering by a mechanical measure (93.5% vs 93.3%), weak measure — experiments/recall-classes/results.md
- [E-064] System-design search on public questions: 13 of 21 expected cards in the top 20 (author's wording 23 of 24); stemming and synonyms −2 — experiments/search-public/results.md
- [E-065] Rewording of 8 worst-found cards: hold-out unchanged (13 of 21), development 13 → 18 (fitted); shipped as harmless; E-064 rank swap corrected — experiments/reword/results.md
- [E-066] `lookup.py fetch DOC` with a per-card quote check on today's copy (T-011); T-012 dropped as moot — system-design-brain/lookup.py
- [R-191] Cursor (SpaceX, now Grok Build) and Fin (Salesforce) cases updated from primary sources; re-check rule in company SKILL.md (T-019) — company-brain/cards/core.md, money-and-people.md
- [E-067] A person judging blind split 2 of 4 on the round-trip designs (Claude judges: 4 of 4); crafter and README claims narrowed; T-038, T-039 opened — experiments/human-judge/results.md
- [R-192] New diagrams brain: six cards on clear qualitative diagrams (C4, Google technical writing, Mermaid), 15 quotes checked; in crafter — diagrams-brain/

## 2026-12-06 · Session (coding-brain threads)

- [E-068] Keep-behaviour line for refactoring: t1 from −2.75 to +0.75, other five −0.30 against a −0.25 bar inside the noise; not shipped — experiments/code-judge/results-e068.md; T-042 opened
- [E-069] Showing code that was run: 7 of 7 claims shown, Sonnet doubts unchanged (4 of 16); not shipped — experiments/public-briefs/results-e069.md; T-043 opened
- [E-070] Unit tests in the hard case: plain 20 of 20 bugs caught, 40 of 53 tests brittle; brain 20 of 20 and 1 of 49 — experiments/test-quality/results.md; T-017 answered; $6.65, over the $6 stop
- [E-071] Review pass on planted design problems: plain 8 of 10, review pass 10 of 10 (blind); ceiling, not shipped — experiments/review-pass/results.md; T-015 partly answered
- Threads: T-014 parked (a decisive change-cost run costs about $40–50); T-016 parked unstarted at field 6
- Billed this session: $17.68

## 2026-12-06 · Session (diagrams, readability, older threads)

- [E-072] software-diagrams skill: templates, check.py (all planted faults found), render.mjs (Chrome's headless shell; Dia opened a window, Arc cannot be driven) — software-diagrams/
- [E-073] The user, blind: plain opening and the skill's diagrams scored 10/10 vs 5/6 (diagrams), 8/10 vs 5/5 (opening); gentle opening added to the system-design and company brains and crafter — experiments/diagram-judge/; T-040, T-041 answered; T-044 opened
- [E-074] Claude judges told to weigh readability still disagreed with the user (8 of 16, unchanged) — experiments/judge-criteria/; T-039 answered
- [R-193] sre.canary-side-effects: canarying paths that move money or send messages (books give the danger; GitHub, Stripe, Hodgson the recipe) — system-design-brain/cards/sre.md; T-007 answered
- [E-075] One-sentence build-or-buy rule: 5 of 5 first replies named a product with a price (plain 0 of 2); the brain unmeasured (capped; RCA) — experiments/build-or-buy/; T-005 partly answered
- [E-076] A five-line STYLE.md: 14 of 14 checks vs 2 of 14; the coding brain now follows a project's style file — experiments/style-profile/; T-015 answered
- [E-077] Dated sources: judge doubt of post-cutoff cases 6 of 24 to 0; headline-only sources caused 2 false "misreports"; company brain gives publisher and date — experiments/source-dates/; T-021 answered
- Threads: T-038 parked (the user will not pay OpenAI or Google)
- Billed this stretch: $6.71 (session total $24.39)

## 2026-12-06 · Session (noise, reader checks, story body)

- [E-078] System-design brain with pilot-sized caps: 3 of 3 framed first replies named products with prices before the build — experiments/build-or-buy/results-e078.md; T-005 answered
- [E-079] The blind-judge tests see about 1.0 point against plain and 1.4 between versions at 24 judgments; bars now come from noise.py — experiments/noise/; T-042 answered
- [E-080] A check the reader can do instead of run claims: 8 of 8 complied, Sonnet doubts 4 of 16 to 0; coding brain step 7 — experiments/public-briefs/results-e080.md; T-043 answered
- [E-081] The user, blind: deferred and failure sections as short paragraphs scored 9/9 vs 6/6 for following the reasons, handed over for both; rule in the system-design brain's Output and crafter — experiments/story-judge/; T-044 answered
- Billed this stretch: $4.99 (E-078 $2.96, E-080 $2.03); session total $29.38

## 2026-12-29 · Session (memory brain)

- [R-194] Memory brain, batch 1: nine cards on RAM and CPU in large data jobs (bottleneck first, one machine before a cluster, engine settings, cache-line access, struct layout, false sharing, GC in containers, stale caches, growth or leak); recall 12 of 17 supported, 0 wrong — memory-brain/cards/ram-and-cpu.md; T-045 answered
- [R-195] Batch 2: eight GPU-memory cards (training memory, recomputation, ZeRO/FSDP/offload, precision, quantisation and GQA, FlashAttention, compute/memory/overhead-bound, PyTorch allocator); recall 13 of 16, 0 wrong — memory-brain/cards/gpu.md; T-046 answered
- [R-196] Batch 3: eight agent-memory cards (context budget, kinds of memory, paging, ranking recalls, add/update/forget, compaction and sub-agents, learning from attempts, testing memory); recall 13 of 16, one error (Mem0 against full context) — memory-brain/cards/agent.md; T-047 answered
- [R-197] Batch 4: seven low-level cards (compiler output, vectorizer, hand SIMD, branch or branchless, dependency chains, honest benchmarks, compiler facts); recall 14 of 16, 0 wrong — memory-brain/cards/lowlevel.md; T-048 answered
- [E-082] With the brain, answers stated 32 of 32 frozen specifics against 28 of 32 plain, never fewer, no planted errors either way, 2.3x the cost; partial (ceiling effect) — experiments/memory-test/; T-049 answered
- Billed this session: $1.70
- [T-028] Keep-behaviour line shipped in the coding brain's Workflow (tested in E-068) by the user's decision — coding-styles-brain/SKILL.md, agents/shared/decisions.md
- [E-083] 28 runnable before-and-after examples for the coding cards, all checks passing, behind `lookup.py example` — coding-styles-brain/examples/
- [E-084] Examples did not visibly change Claude's code (7 against 11 counted habits, the gap one signature); the brain itself 20 to 11 — experiments/example-test/; T-016 answered; $3.49 billed (session total $5.19)

## 2026-12-31 to 2027-01-01 · Session (writing brain)

- [R-198] Writing brain, batch 1: 14 cards from seven open writing guides (Gopen and Swan, Research Debt, US plain-language guidelines, Google Technical Writing One, Diátaxis, Orwell, Mensh and Kording); recall 19 of 20, 0 wrong; re-opened the same day: quotes now checked character for character, emphasis restored on 7 — writing-brain/cards/writing.md
- [R-199] Batch 2: 8 cards on how Darwin, Einstein, Shannon, Feynman, Knuth with Halmos, Axler and "Zoom In" explain hard problems; Feynman's quotes read off the page images — writing-brain/cards/explaining.md
- [R-200] Turing and Watson and Crick from the user's copies: recall X8-X11 all supported; Nature's own page misquotes Watson and Crick (the printed page matches the recall); new card explain.replace-a-vague-question — writing-brain/cards/explaining.md
- [E-085] 28 reference passages cut by code from the saved sources and fingerprinted; 11 from public-domain and Creative Commons sources published with licence and changes; a Research Debt footnote had been read as main text — writing-brain/passages.py, writing-brain/passages-public/
- [T-053] Quote policy restated by the user's decision: verbatim, checked, as short as the point allows (the 20-word claim did not hold for 143 of 863 quotes) — README.md, agents/researcher/extraction-spec.md
- [E-086] check.py calibrated by a frozen rule on the sources' labelled bad examples: hidden verbs and acronyms warn, long sentences note, passives and Orwell's stock phrases dropped — writing-brain/check.py, experiments/writing-check/
- [E-087] Blind, judged by the user: plain explanations preferred in 7 of 8 pairs, the brain's in 0; the brain is now a reference, not a drafting recipe ($2.92) — experiments/writing-test/
- [E-088] Blind, judged by the user: one story instruction preferred in 8 of 8; now the standing rule for explanations ($0.90) — experiments/story-test/, experiments/blindpair.py
- [E-089] tools/check.py runs every check before each commit; replayed over 221 commits it stops R-197's and R-199's slips, not E-078's, and found three stale counts nobody noticed — tools/check.py, experiments/check-replay/
- Threads: T-051 opened and parked (distributed systems at the seams between teams); T-050, T-052, T-053, T-054 answered; T-003 dropped
- Billed this session: $3.82 (E-087 $2.92, E-088 $0.90)
