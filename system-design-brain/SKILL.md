---
name: system-design-brain
description: Design questions, decision branches and failure stories for building a software system: data, storage, search, consistency and concurrency, reliability and operations, security and authentication, APIs and GraphQL, multi-tenant SaaS, offline sync, LLM features and agents, delivery flow, infrastructure for a small team, payments, card-data scope and webhooks, email delivery, web performance, accessibility, search indexing and i18n, dependencies (licences, AI-invented packages), HTTP caching, TLS certificates, cloud spend limits, privacy and AI law (GDPR, cookies, children, EU AI Act), password rules, scheduled jobs, time zones and app store rules. From about 25 books (DDIA, Release It!, the SRE books and others) and official standards and docs (OWASP, NIST, IETF, W3C and vendors), every quote checked. Use when brainstorming, planning or reviewing the design of a new system or a major feature, when asked how to architect something, when someone arrives with a stack already chosen, when deciding how changes reach production and how the system is run (canary releases, feature flags, monitoring, incidents, on-call), when designing multi-tenant SaaS (tenant isolation, noisy neighbours), offline sync, or a feature that uses a language model or an agent (prompt injection, tool permissions, MCP servers, retrieval, cost), or when a legal, payment or app store rule may shape the design.
---

# System-design brain

Cards drawn from the books and web sources listed under "Sources covered" at the end, among them: AWS and Azure multi-tenant SaaS guidance, the local-first software paper, AWS Builders' Library articles, OWASP and Anthropic LLM guidance, DORA 2024, Google API Improvement Proposals, applied-llms.org, Chip Huyen's generative AI platform, Azure AI architecture guidance, and the AWS Well-Architected Generative AI Lens, plus two papers on judging search ranking from clicks and from model-written labels, two production write-ups on serving models on GPUs, and model providers' documentation on limits, caching and batch processing, and the Orca and vLLM serving papers (327 as of 2026-11-28; `index | wc -l` for the current count). Phases run from scale-and-stakes through the first slice, plus "operate" for how the system is changed and run. Each card has a question, what it
drives, if → then branches, when to skip it, a real failure story, and a
source with page numbers checked against the PDFs. Use them as a reference
to check and sharpen your own design thinking. They do not replace it.

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables (E-049).
- `index`: one line per card (about 13K tokens at 433 cards). Read it once per design.
- `search TEXT...`: the top 20 cards, ranked so rarer words count more (BM25). Pass the whole design point as you wrote it, not two or three keywords: in a test at 282 cards, whole points put 43% of the right cards in the top 15, three keywords 24%. At 327 cards (E-024) the same test found 31% of the original links in the top 15, because the longer AI cards push some older cards just past 15th place (to 19th); in the top 20 it found 39%, which is why search now returns 20 (E-025, about 175 more tokens per search). Links to the 45 newest cards: 69% in the top 20. Under half for the older cards, so it does not replace reading the index. On questions other people wrote (8 public questions, E-064) it put 13 of 21 expected cards in the top 20, against 23 of 24 on the card author's own wording (E-038); stemming and synonyms made it worse.
- `show ID...`: the full card, ending with a `checked:` line that says where its quote was found when it was checked against the source (from `verified.tsv`). Open only the ones you need.
- `page BOOK PAGE`: the cited page from the PDF, for re-reading a claim
  (books in ~/code/books, or set SD_BOOKS_DIR). For web sources use the
  `[doc ...]` key in the source line: `page aws-isolation 12`,
  `page local-first 172`, or
  `page azure-tenant-lifecycle coordinate` (words from a section heading).
- `fetch DOC`: download a web source the cards cite into `sources/` (saved copies are not shipped), then say whether each citing card's quote is still on today's copy; a page that answers with a refusal or a bot check is reported, not kept.
  The books and saved web pages are not shipped with the skill. When a source
  is missing, `page` prints the recorded check for that page instead (which
  card, where the quote was found, when) and, for web sources, the original
  URL from `source-urls.tsv`. Everything else works without them.

## Workflow

1. **Design from the team's situation first, without the cards.** Work out
   what this team should build: their users and load, their people, budget
   and deadline, the rules they are under, and the decisions in front of
   them. Prefer specifics that fit them (products, settings, limits,
   numbers) to general principles.
2. **If the user arrived with a stack or plan already chosen, the first point
   is build-or-buy.** Name the off-the-shelf option (a product, a SaaS or a
   managed service) once, with a rough cost, before designing the build. In
   tests this was the one question that disappeared when the user opened
   with their own plan. With this step, first replies to three such openings named an
   existing product and its price before building in 3 of 3 (E-078; the
   rule alone, 5 of 5, E-075).
3. **Then check the design against the cards.** Run `index` (use `search`
   only for a quick look-up mid-discussion), then `show` the cards that bear
   on the design, including ones for points you did not think of. They are
   for checking the design, not for writing it.
4. **Change the design only where a card changes what the team should do:**
   a risk they have not seen, a wrong choice, a step in the wrong order, a
   number that breaks the plan. Put the point in your own words, inside the
   part of the design it changes. A card that agrees with the design adds
   nothing; leave it out. Respect "skip when": for small, low-stakes or
   short-lived systems most cards are "not needed yet".
5. **Where sources disagree on a choice that matters here** (e.g. Evans vs
   Kleppmann on rules that span units), give both sides in a sentence and
   leave the choice to the user.
6. **Check before you rely on it.** For any card that changes a decision,
   run `page` on its source; if the source is not on this machine, `page`
   prints the recorded check instead.

## Output

- Open in plain words, before any component or decision: what the system
  is, who uses it and what this release must do, in two or three
  sentences. If the design carries a diagram, draw it with the
  software-diagrams skill, starting from the system's context, not its
  internals. (A reader rated the same design text opened this way 8 and 10
  against 5 and 5, and its diagrams 10 and 10 against 5 and 6, E-073.)
- Write the parts on what is deferred and on the decisions that prevent
  failures as short chains in paragraphs, not bullet lists. For each
  failure: what is at stake, what goes wrong without the decision (one
  case in this system), then the decisions. For each deferred item: what
  it is and why it can wait. Expect these parts to run about two thirds
  longer. (The same reader scored designs with these parts rewritten this
  way 9 and 9 for following why each decision is there, against 6 and 6
  for the compressed text, and would hand over the rewritten version of
  both, E-081.)
- The design, written for this team, with a card's point folded in only
  where it changed the design. Keep books, pages and failure stories out of
  the body unless one is the reason for a decision; then a clause.
- Open questions only where the user has to decide, one line each.
- End with one line of sources for the points you took from cards (book
  and page, or document). Do not mention the brain, the cards or this
  workflow.

Coverage, for choosing cards (not for the answer). For features built on a
  language model, the llm.* cards (OWASP Top 10 for LLM Applications 2025;
  Anthropic, "Building effective agents", 2024) cover when an agent is
  warranted, tool permissions under prompt injection, model output as
  untrusted input, system prompts, permission-aware retrieval, cost abuse
  and tool design; the applied.* cards (Yan et al., "What We've Learned
  From A Year of Building with LLMs", 2024) cover evals from day one,
  hallucination guardrails, pinning models, the retrieval baseline, looking
  at real data, human-in-the-loop design, buying generic LLM features, and
  API vs self-hosting; the genai.* cards (Chip Huyen, "Building A Generative
  AI Platform", 2024) cover the model gateway, routing, masking data before
  outside APIs, guardrails with streaming and handoff to people, and caching;
  the azai.* cards (Azure Architecture Center, 2026) cover the gateway's own
  costs and risks, chargeback and quota, conversation ownership checks, chat
  state and recovery, agents as code, agent permission boundaries, and
  private model traffic with per-component identities; the awsai.* cards
  (AWS Well-Architected Generative AI Lens, November 2025) cover handoff to
  people with context, agent run limits, derived data (embeddings, tuned
  weights, logs), the split between a shared AI platform and product teams,
  which prompt parts guardrails check, permissions across combined sources,
  memory contamination, and chunking and embedding choices.
  The ir.* cards (Manning et al., ch. 8; Joachims et al. 2005; Thomas et al.
  2024) cover ranking evaluation: test sets, which metric, A/B tests, clicks
  as relative preferences, and model-written relevance labels checked
  against searchers' own labels. The gpu.* cards (Mooncake for Kimi, and
  DeepSeek; each about its own system) cover what scarce GPUs
  mean for the application: two latency targets, overload admission,
  counting tokens rather than requests, reusing conversation state, memory
  per conversation, and capacity over the day; four more, from provider
  documentation and the AWS lens, cover the application side: limits counted
  in requests and input and output tokens, prompt layout for caching,
  deferred batch work, and reply length; two more (Orca, vLLM) cover
  engine choices for self-hosting: per-step batching and memory
  reservation. Not covered: GPU kernels,
  model parallelism and hardware choice. Still partly open (E-021): evaluating
  answers when staff may not read customer data. ir.model-relevance-labels
  has an inferred branch for it; applied.look-at-the-data and
  awsai.derived-data disagree on logging content.
  Treat a model as an untrusted, slow, expensive outside dependency; the
  cards on timeouts, degrading and trust boundaries transfer.

## Limits

- Cards cover chosen chapters, not whole books. Silence is not evidence.
- The Mythical Man-Month PDF is the 1975 first edition ("No Silver Bullet"
  is not in it).
- saas.*, localfirst.*, bl.*, llm.*, dora.*, aip.*, applied.*, genai.*, azai.*, awsai.*, ir-* papers, gpu.* and prov-* documents come from web sources, not books: AWS
  whitepapers (2020, 2022), Azure Architecture Center pages (updated June
  2025), Kleppmann et al., "Local-First Software" (2019) and AWS Builders'
  Library articles (2019–2021, Amazon engineers on Amazon's own systems),
  OWASP's LLM Top 10 (2025), Anthropic's agents article (2024) and DORA's
  2024 report (survey associations, not experiments) and Google AIPs
  (revised over time; saved copy is the cited version), and the AWS
  Generative AI Lens (November 2025; its scenarios are example designs, not
  measured deployments), saved
  on 2026-11-27/28 in sources/. The local-first findings come from in-house
  prototypes, not a formal study. They describe practice as of those dates and are
  written by cloud vendors, so they lean toward their own services.
- Cited pages are printed pages, except DDD, Accelerate, Clean Architecture,
  System Design Interview and the two ir-* papers, which cite PDF pages. `page` handles this.
- Tested on two brainstorms (findings [E-016] in ~/code/agentic-crafter):
  35 of 41 points found a source, 22 were sharpened, 1 decision changed,
  and 11 points were added.
- Judged blind (experiments/sd-judge, E-047, 2026-12-05): on six design
  briefs, answers that cited sources in the body under the earlier workflow
  scored 6.0 of 10 against 8.5 for plain answers, below plain in 23 of 24
  judgments. With the workflow above they scored 8.6 against 7.6, best in
  21 of 24, and every one still cited the books. One judge model, six
  briefs written by the card author, 600-word answers.
- Public questions (experiments/public-briefs, E-051, 2026-12-05): on
  eight Software Engineering Stack Exchange questions the same workflow
  was level with plain answers, 7.9 against 8.0 under an Opus judge and
  7.9 against 7.6 under a Sonnet judge, and all eight cited the books.
  The gain above did not carry over. Both judges are Claude models.
- Inferring a real company's stack from its public pages
  (experiments/reverse-arch, E-055, 2026-12-05): on ten YC companies,
  scored against their own engineering job postings, answers from their
  pages recovered 0.31 of the posted technologies, below a fixed generic
  startup template (0.48) and the name alone (0.43); with the brain,
  0.33. Public pages show what a company offers, not what it runs.

## Sources covered

Look up design questions, decision branches, failure stories and page-cited sources from thirteen software-architecture books (Designing Data-Intensive Applications, Release It!, SRE Workbook, Building Secure and Reliable Systems, Domain-Driven Design, Clean Architecture, System Design Interview, Accelerate, Mythical Man-Month, Growing Object-Oriented Software, Pragmatic Programmer, Advanced Microservices, and the evaluation chapter of Introduction to Information Retrieval), plus AWS and Azure guidance on multi-tenant SaaS, the local-first software paper on offline sync, AWS Builders' Library articles on fallback, static stability, shuffle sharding, caching, queues, rollback safety, quotas and constant work, OWASP and Anthropic guidance on features built on language models, web.dev's Core Web Vitals and W3C's WCAG 2.2 on web product quality (field performance at the 75th percentile, contrast, target size, focus, dragging, accessible login), Podeswa's Agile Guide to Business Analysis on acceptance criteria written first as examples, Stripe's documentation on webhook events and idempotency keys and Google's email sender requirements (SPF, DKIM, DMARC, spam rate, one-click unsubscribe), Spracklen et al.'s study of packages that code models invent, Russ Cox's "Our Software Dependency Problem" and npm's and pip's frozen, hash-checked installs (with the xz backdoor as the case), RFC 9111 and MDN on HTTP caching (private responses, versioned static assets, with Steam's 2015 cache leak as the case), the CA/Browser Forum's ballot SC-081 and Let's Encrypt on shrinking certificate lifetimes (398 to 47 days by 2029; 64-day Let's Encrypt default from February 2027) and MDN and hstspreload.org on HTTPS-only, Google Cloud and AWS billing documentation on budgets that alert but do not cap, spend caps and automatic budget actions, the GDPR's text on the 72-hour breach notice, processor contracts, one-month request deadlines and EU representatives for companies outside the EU, the EU AI Act's Article 50 as amended by the 2026 AI Omnibus (telling users they talk to an AI, machine-readable marking of generated content, labelled deep fakes), NIST SP 800-63B-4 on password rules (15-character minimum for password-only sign-in, no composition rules or forced expiry, breached-password blocklists, paste allowed) and phishing-resistant sign-in, Stripe's PCI guide and the PCI Council's 2025 SAQ A change on card-data scope (hosted fields keep you on SAQ A; raw card numbers through your servers mean SAQ D), Hodgson's "Feature Toggles" on kinds of flags, their lifetimes and removal (with Knight Capital's 2012 loss as the case), Apple's App Store Review Guidelines and Google Play's policy on rules that shape a mobile app (in-app account deletion, in-app purchase for digital goods, US external purchase links, equivalent private login, explicit consent before sharing data with third-party AI), Kurose & Ross's Computer Networking on round trips, DNS caching and traffic intensity, Géron's Hands-On Machine Learning on ML project hygiene (test set before looking, accuracy on skewed classes, models that rot), Terraform in Action, Docker Deep Dive, Load Balancing with HAProxy, Kubernetes: Up and Running and GitHub's Actions security guidance on infrastructure for a small team (remote state, refactoring without destroying, small images, health checks, liveness versus readiness, requests and limits, pinned actions and least-privilege CI, two-factor authentication on privileged accounts from Practical Cloud Security), Toyota Production System, The Phoenix Project and The Art of Agile Development on flow (overproduction, stopping to ask why, unplanned work, queueing at busy people, what done means), High Performance MySQL and SQL Cookbook on database depth (measure response time first, composite index column order, random UUID primary keys, blocking schema changes, deep OFFSET pagination, NOT IN with NULLs), the OWASP Cheat Sheets as a web-app security checklist (authorization on every request, object IDs, secrets, passwords and sessions, injection and framework escape hatches, file uploads), DORA's 2024 report on AI adoption, internal platforms and cloud migration, Google's API Improvement Proposals on long-running operations, etags, pagination, soft delete and compatibility, practitioner lessons on evaluating and running LLM features, the generative AI platform layer (gateway, router, guardrails, caching), and enterprise AI plumbing (chargeback, conversation ownership, private model traffic, agents as code), and the AWS Generative AI Lens on human handoff, agent run limits, derived data, shared AI platforms, permissions across combined sources, memory contamination and chunking, and how serving models on scarce GPUs shapes an application (two latency targets, overload admission, counting tokens not requests, reusing conversation state, memory per conversation, capacity over the day) and what an application calling a model provider should do about it (token-based limits, prompt caching, deferred batch work, reply length), and two engine choices for teams serving their own models (per-step batching, memory reservation). Also Sato's "Parallel Change" and Stripe's "Online migrations at scale" on changing stored data in steps (expand, migrate, contract). Also the Kubernetes CronJob and GitHub Actions schedule documentation on scheduled jobs (double, missed, late and dropped runs). Also W3C's "Working with Time and Timezones" and Skeet's "Storing UTC is not a silver bullet" on storing instants, future local times and floating dates. Also the Standard Webhooks specification and OWASP's SSRF Prevention Cheat Sheet on sending webhooks to customer URLs. Also Google Search Central on robots.txt, noindex and the Google-Extended token (what keeps pages out of search and AI use). Also the EDPB cookie banner taskforce report and Guidelines 2/2023, and the UK Data (Use and Access) Act 2025 Schedule 12, on consent for cookies and trackers. Also OWASP's Logging Cheat Sheet on which events to log and what never to log. Also PostgreSQL's documentation on full text search and pg_trgm, for keyword search inside a product. Also GitHub's token-format post and secret scanning partner program and OWASP API Security 2023 (API2) on issuing API keys. Also Twilio's documentation on SMS pumping and toll fraud. Also W3C's internationalisation articles on character encoding and personal names, and Unicode CLDR's plural rules. Also Google's 2012 post on content hosting, MDN on nosniff and Content-Disposition, and AWS on presigned URLs, for serving user-uploaded files. Also the FTC's 2025 COPPA amendments and the UK Online Safety Act 2023 on children's data and age checks. Also Elmasri & Navathe's Fundamentals of Database Systems (7th ed.) on design guidelines, update anomalies and denormalisation. Also Introduction to Information Retrieval chapter 2 on tokens, stop words, case folding and stemming. Also Russell & Norvig's AIMA (3rd ed.) on performance measures and METR's 2025 report on reward hacking by coding agents. Also The Twelve-Factor App on config, backing services, dev/prod parity, disposability and logs. Also MDN and OWASP on CORS (allow-lists, credentials, no reflected origins). Also OWASP's CSRF Prevention Cheat Sheet (tokens, Fetch Metadata, SameSite as defence in depth, login CSRF). Also OWASP's Content Security Policy Cheat Sheet (strict nonce or hash policies, report-only, frame-ancestors). Also OWASP's Mass Assignment Cheat Sheet and API Security Top 10 2023 (API3) on which fields a request may set or see. Also OWASP's cheat sheets on unvalidated redirects and session management (timeouts, renewal, logout). Also OWASP's Error Handling Cheat Sheet on generic error responses. Also OWASP's Docker Security Cheat Sheet (non-root, capabilities, the Docker socket, ports that bypass host firewalls). Also OWASP's Third Party JavaScript Management Cheat Sheet. Also IETF RFC 8725 on JWT verification. Also OWASP's GraphQL Cheat Sheet and graphql.org's security page (depth, aliases, batching, cost, trusted documents). Also OWASP's Application Security Verification Standard 5.0.0 (May 2025) on choosing a level (1, 2 or 3). Also Jeff Patton on story maps (2008), Bill Wake's INVEST (2003) and Humanizing Work's guide to splitting user stories. Also the NSA and CISA advisory on the ten most common misconfigurations (AA23-278A, 2023) and AWS's VPC and RDS guides on private subnets and database public access. Also GitHub's webhook documentation (best practices, validating and redelivering deliveries). Also IETF RFC 9700 (January 2025) on OAuth 2.0 security for sign-in with outside providers. Also OWASP's Forgot Password and Multifactor Authentication cheat sheets on reset links and two-factor sign-in. Also Stripe's currency documentation, PostgreSQL's numeric and money types and Python's decimal module on storing money. Also Firebase's guide to managing push registration tokens. Also nginx.org's limit_req module documentation on rate limiting at the edge. Also Sommerville's Software Engineering (9th ed.) on non-functional requirements and requirements validation.
