# Agentic Crafter

[Claude Code](https://claude.com/claude-code) skills, called brains, that check work in one field against the books and public sources of that field, and a fifth skill, crafter, that puts several of them on one problem at once.

A brain holds cards. A card is one question worth asking, for example *"If a request times out and is sent again, can it charge the customer twice?"*, with what the answer changes, if → then branches, when the question can be skipped, a real failure story where the source has one, and the source with a page or section and a short verbatim quote checked against that page.

| Skill | Cards | For |
|---|---|---|
| [`system-design-brain`](system-design-brain/) | 433 | designing a system or a major feature: data, reliability, security, APIs, multi-tenant SaaS, LLM features and agents, payments, privacy law |
| [`coding-styles-brain`](coding-styles-brain/) | 38 | everyday coding decisions and testing, set out school by school, with runnable before-and-after examples for 28 of the cards |
| [`company-brain`](company-brain/) | 55 | founder decisions: testing demand, pricing, hiring, raising money, how far to trust your own estimates |
| [`diagrams-brain`](diagrams-brain/) | 6 | drawing diagrams a reader can follow |
| [`memory-brain`](memory-brain/) | 32 | memory and speed in data jobs, services, GPU training and AI agents: bottlenecks, cache-friendly layout, struct padding, false sharing, garbage collectors in containers, stale caches, leaks; GPU memory, sharding, recomputation, precision, quantisation; what agents keep, retrieve, forget and compact; vectorisation, branches and honest benchmarks |
| [`writing-brain`](writing-brain/) | 23 | writing for a reader: who reads it, the point in the title, context before content, old information before new, subject near verb, the action in the verb, active or passive, one idea and one name at a time, stale phrases, documentation by kind, headings and lists, testing on a reader; and how classic papers and math books (Darwin, Einstein, Shannon, Turing, Watson and Crick, Feynman, Knuth, Axler, Olah) describe hard problems simply |
| [`software-diagrams`](software-diagrams/) | | draws diagrams by the diagrams brain's cards, checks them and renders them to look at |
| [`crafter`](crafter/) | | one entry point: searches every brain at once, opens any card from the brain that owns it, and runs the round trip |

The brains do not write the answer. Claude writes it from the problem first, then checks it against the cards and changes it only where a card changes what to do. That order comes from blind tests: answers written from the cards, with citations in the body, were judged worse than plain answers in every brain, and answers written first and then checked were judged level with them or better (E-036, E-046, E-047, E-050; details below).

**The round trip.** Crafter can pass a full system design forward through the coding and company brains and back again, to cut it down to what a small team should build first. In a blind test, Claude judges preferred it to a plain "cut this to a first release" in 8 of 8 judgments; a person judging the same designs blind split 2 of 4 (E-060, E-067).

## Install all of it

```sh
git clone https://github.com/Rubix982/agentic-crafter
cd agentic-crafter
for s in system-design-brain coding-styles-brain company-brain diagrams-brain memory-brain writing-brain software-diagrams crafter; do cp -R "$s" ~/.claude/skills/; done
```

It needs `python3` and nothing else; software-diagrams' optional renderer needs Node (see its `SKILL.md`). In Claude Code, ask a question in one of these fields and the right skill loads by itself, or name it, for example `/crafter`. Each brain can also be installed on its own, as its section below shows.

## License

MIT, for the code, the cards and the records (see [LICENSE](LICENSE)). The quotes in the cards belong to their authors and are quoted to support the cards. Each is verbatim and as short as its point allows: most are a sentence or less, and a few run to a short paragraph where the passage itself is the point; the books and saved web pages they come from are not in this repository. The exception is [`writing-brain/passages-public/`](writing-brain/passages-public/): eleven longer passages from public-domain and Creative Commons sources (Darwin, Einstein in translation, Axler, "Zoom In", "Research Debt", Mensh and Kording), each under its own licence as named in the file and in that folder's README, not under MIT.

## The system-design brain

A [Claude Code](https://claude.com/claude-code) skill that checks design thinking against software-architecture books and public engineering sources. It holds 432 cards as of 5 December 2026 (`lookup.py index | wc -l` gives the current count). Each card is one question worth asking about a design, for example *"If a request times out and is sent again, can it charge the customer twice?"*, with:

- what the answer drives (which parts of the design change),
- if → then branches,
- when the question can be skipped,
- a real failure story where the source has one,
- the source, with a page number or section, and a short verbatim quote that has been checked against that page.

The skill does not write the design. Claude brainstorms its own design points first, then uses the cards to confirm, sharpen or change them, and lists the questions it skipped on purpose.

### Install

```sh
git clone https://github.com/Rubix982/agentic-crafter
cp -R agentic-crafter/system-design-brain ~/.claude/skills/system-design-brain
```

Needs `python3` and nothing else: the books and web pages the cards come from are not needed (see below).

### Use

In Claude Code, ask a design question ("how should I architect…", "review this design…"). The skill loads by itself, or type `/system-design-brain`.

The command-line tool works on its own too:

```sh
B=~/.claude/skills/system-design-brain/lookup.py
python3 $B index                                   # one line per card: id | question
python3 $B search per-tenant limits on shared GPUs # top 20 cards for a design point (pass the whole point)
python3 $B show gpu.overload-admission             # the full card
python3 $B page ddia 311                           # the cited book page
python3 $B page gpu-mooncake 12                    # a saved web source, by page or section words
```

### What the cards cover

| Cards | Source |
|---|---|
| sre 61 | *The Site Reliability Workbook* (Google) |
| ddia 34 | Kleppmann, *Designing Data-Intensive Applications* |
| sdi 31 | Xu, *System Design Interview* |
| ddd 27 | Evans, *Domain-Driven Design* |
| bsrs 22 | Adkins et al., *Building Secure and Reliable Systems* |
| releaseit 15 | Nygard, *Release It!* |
| cleanarch 14 | Martin, *Clean Architecture* |
| microservices 11, accelerate 11, mmm 5 | Hunter, *Advanced Microservices*; Forsgren, Humble & Kim, *Accelerate*; Brooks, *The Mythical Man-Month* (1975) |
| pragprog 10, goos 5 | Hunt & Thomas, *The Pragmatic Programmer*; Freeman & Pryce, *Growing Object-Oriented Software, Guided by Tests* |
| saas 7, localfirst 6 | AWS and Azure multi-tenant SaaS guidance; Kleppmann et al., "Local-First Software" (2019) |
| bl 8, aip 5, dora 3 | AWS Builders' Library; Google API Improvement Proposals; DORA 2024 report |
| llm +1 (MCP servers) | OWASP MCP Security Cheat Sheet; Model Context Protocol, "Security Best Practices" (version 2026-07-28) |
| llm (tool-permissions widened) | OWASP AI Agent Security Cheat Sheet ("Tool Authorization Middleware"; "Coding Agents: Pre-Execution Hooks") |
| llm +1 (provider data use) | Google, Gemini API Additional Terms; OpenAI, "Data controls in the OpenAI platform"; Anthropic Privacy Center (1 July 2026) and Commercial Terms (17 June 2025) |
| llm (retrieval-permissions widened) | OWASP RAG Security Cheat Sheet ("Access Control Inheritance", "Data Deletion and Retention", "Caching Risks", "Embedding Privacy", "Fail-Closed Design") |
| llm 7, applied 8, genai 5 | OWASP Top 10 for LLM Applications (2025) and Anthropic's agents article; "What We've Learned From A Year of Building with LLMs" (2024); Huyen, "Building A Generative AI Platform" (2024) |
| websec 6 | OWASP Cheat Sheet Series (authorization, object references, secrets, passwords and sessions, injection and XSS, file uploads), with Moltbook (2026) and CVE-2025-48757 as failure stories |
| hpm 6, sqlc 1 | Schwartz et al., *High Performance MySQL* (3rd ed., 2012); Molinaro & de Graaf, *SQL Cookbook* (2nd ed., 2020) |
| orm 1 | Django documentation 6.1 ("Fetch modes", "Database access optimization"); Rails Guides, "Active Record Query Interface"; SQLAlchemy 2.0, "Relationship Loading Techniques" |
| tps 2, phoenix 2, aad 1 | Ohno, *Toyota Production System* (1988); Kim, Behr & Spafford, *The Phoenix Project* (2013); Shore & chromatic, *The Art of Agile Development* (2007) |
| tia 2, dd 1, ha 2, kur 2, gha 1 | Winkler, *Terraform in Action* (2021); Poulton, *Docker Deep Dive* (2020); Ramirez, *Load Balancing with HAProxy* (2016); Burns, Beda & Hightower, *Kubernetes: Up and Running* (2nd ed., 2019); GitHub Docs on secure use of Actions |
| geron 3 | Géron, *Hands-On Machine Learning*, 2nd ed. (2019) |
| kurose 3 | Kurose & Ross, *Computer Networking: A Top-Down Approach*, 7th ed. (2017) |
| pcs 1 | Dotson, *Practical Cloud Security* (2019) |
| podeswa 1 | Podeswa, *The Agile Guide to Business Analysis and Planning* (2021) |
| stories 2 | Patton, "The New User Story Backlog is a Map" (2008); Wake, "INVEST in Good Stories, and SMART Tasks" (2003); Humanizing Work, "Guide to Splitting User Stories" |
| sommerville 2 | Sommerville, *Software Engineering*, 9th ed. (2011), ch. 4 (non-functional requirements; requirements validation) |
| pay 2, mail 1 | Stripe Docs (webhooks; idempotent requests); Google, "Email sender guidelines" |
| webq 2 | web.dev, "Web Vitals"; W3C, "What's New in WCAG 2.2" and Understanding 1.4.3 |
| webq +1 (European Accessibility Act) | Ireland, S.I. No. 636 of 2023 (transposing Directive (EU) 2019/882); European Commission, "European Accessibility Act" |
| deps 4 | Spracklen et al., package hallucinations (arXiv 2406.10279); Cox, "Our Software Dependency Problem"; npm ci and pip secure-installs docs; NVD CVE-2024-3094; licence texts (MIT, Apache 2.0, GPL v3, AGPL v3) |
| http 2 | RFC 9111 "HTTP Caching"; MDN "HTTP caching"; Valve, "Update on Christmas Issues" (2015) |
| tls 2 | CA/Browser Forum ballot SC-081v3; Let's Encrypt posts (2025-06, 2025-12, 2026-10); MDN Strict-Transport-Security; hstspreload.org |
| cost 1 | Google Cloud Billing docs (budgets, spend caps, disabling billing); AWS Cost Management docs (Budgets, budget actions, AI budgets) |
| privacy 2 | GDPR (Regulation (EU) 2016/679) Articles 3, 12, 27, 28, 33, 34, 83, as adopted, via legislation.gov.uk |
| privacy +1 (cookies) | EDPB Cookie Banner Taskforce report (2023); EDPB Guidelines 2/2023 v2.0 (2024); UK Data (Use and Access) Act 2025, Schedule 12 |
| privacy +1 (transfers) | GDPR Articles 44, 45, 46 and 49, as adopted, via legislation.gov.uk; European Commission, "Adequacy decisions" (fetched 5 December 2026) |
| privacy +1 (children) | FTC, COPPA Rule final amendments (Federal Register, 22 April 2025); UK Online Safety Act 2023, s. 12 and Sch. 13 |
| aiact 1 | AI Act (Regulation (EU) 2024/1689) Articles 50, 99, 111, 113 as amended, via artificialintelligenceact.eu; European Commission AI Act page |
| websec +1 | NIST SP 800-63B-4, "Password Verifiers" and related sections |
| websec +1 (logging) | OWASP Logging Cheat Sheet |
| websec +1 (API keys) | GitHub, "Behind GitHub's new authentication token formats"; GitHub Docs, secret scanning partner program; OWASP API2:2023 |
| websec +1 (SMS) | Twilio Verify docs, "Preventing toll fraud"; Twilio glossary, "What is SMS pumping fraud?" |
| websec +1 (serving files) | Google, "Content hosting for the modern web" (2012); MDN, X-Content-Type-Options and Content-Disposition; AWS, presigned URLs |
| websec +1 (CORS) | MDN, "Cross-Origin Resource Sharing (CORS)"; OWASP HTML5 Security Cheat Sheet |
| websec +1 (CSRF) | OWASP Cross-Site Request Forgery Prevention Cheat Sheet |
| websec +1 (CSP) | OWASP Content Security Policy Cheat Sheet |
| websec +1 (mass assignment) | OWASP Mass Assignment Cheat Sheet; OWASP API Security Top 10 2023, API3 |
| websec +1 (session lifetime) | OWASP Session Management Cheat Sheet, sections on life cycle, expiration and reauthentication |
| websec +1 (open redirects) | OWASP Unvalidated Redirects and Forwards Cheat Sheet |
| websec +1 (error responses) | OWASP Error Handling Cheat Sheet |
| websec +1 (third-party scripts) | OWASP Third Party JavaScript Management Cheat Sheet |
| websec +1 (JWT) | IETF RFC 8725, JSON Web Token Best Current Practices |
| websec +1 (GraphQL) | OWASP GraphQL Cheat Sheet; graphql.org, "Learn: Security"; Detectify Labs on New Relic (2018) |
| websec +1 (ASVS level) | OWASP Application Security Verification Standard 5.0.0: "What is the ASVS?", "Assessment and Certification", "Changes Compared to v4.x" |
| websec +1 (OAuth sign-in) | IETF RFC 9700, Best Current Practice for OAuth 2.0 Security (January 2025) |
| websec +1 (reset links) | OWASP Forgot Password Cheat Sheet |
| websec +1 (MFA) | OWASP Multifactor Authentication Cheat Sheet |
| pay +1 (money amounts) | Stripe Docs, "Supported currencies"; PostgreSQL "Numeric Types" and "Monetary Types"; Python "decimal" |
| pay +1 | Stripe, "A guide to PCI compliance" and "Integration security guide"; PCI SSC blog on SAQ A (January 2025) |
| company channels 1 | Pew Research Center (July 2025); Google blog (August 2025) and Search Central "AI features and your website"; The Personal MBA |
| company sales 1 | The Personal MBA ("Sales"); Carnegie, How to Win Friends and Influence People; TechCrunch on forward-deployed engineers (2026) |
| company brutal facts 1 | Collins, Good to Great, ch. 4; TechCrunch, "The AI graveyard" (November 2026) |
| company pay 1 | Pink, Drive; Kuvaas & Ding, Journal of Occupational and Organizational Psychology 98(3), 2025 (preprint) |
| company one-on-ones 1 | Lopp, Managing Humans, ch. 6; Gallup (April 2025) |
| company owning AI output 1 | US Copyright Office, "Copyright and Artificial Intelligence, Part 2: Copyrightability" (January 2025); Thaler v. Perlmutter (D.C. Cir. 2025) |
| company free or paid 1 | The Lean Startup (pdf pp. 98, 163–164); Graham, "Ramen Profitable" (2009); RevenueCat on AI app retention (August 2026) |
| company is it working 1 | The Lean Startup (measurement); Andreessen (2007); Vohra, First Round Review (Superhuman); RevenueCat (August 2026); Graham, "Startup = Growth" (2012) |
| company foundations 1 | Zero to One, "Foundations"; IRS Form 15620 (Rev. April 2025); 26 U.S.C. § 83 |
| company don't scale 1 | Graham, "Do Things that Don't Scale" (2013); The Lean Startup (concierge MVP); TechCrunch on forward-deployed engineers (2026) |
| company SAFEs 1 | Y Combinator, post-money safe user guide |
| company letting go 1 | Horowitz, The Hard Thing About Hard Things (layoffs; firing an executive; demoting a loyal friend) |
| company management debt 1 | Horowitz, The Hard Thing About Hard Things ("Management Debt"; "How to Minimize Politics") |
| company positioning 1 | Moore, Crossing the Chasm (the claim and the elevator test; the whole product as a beachhead test) |
| company lead bullets 1 | Horowitz, The Hard Thing About Hard Things ("Lead Bullets") |
| company negotiating 1 | Kaufman, The Personal MBA (Next Best Alternative; Three Universal Currencies; Three Dimensions of Negotiation; Buffer; Reciprocation) |
| company the struggle 1 | Horowitz, The Hard Thing About Hard Things ("The Struggle") |
| company peacetime or wartime 1 | Horowitz, The Hard Thing About Hard Things ("Peacetime CEO/Wartime CEO") |
| company culture 1 | Horowitz, The Hard Thing About Hard Things ("Programming Your Culture") |
| company sell or keep going 1 | Horowitz, The Hard Thing About Hard Things ("Should You Sell Your Company?"); TechCrunch on Base44 (June 2025) |
| company good enough and cheaper 1 | Christensen, The Innovator's Dilemma, ch. 9 (performance oversupply) |
| company customer interviews 1 | Knapp, Zeratsky & Kowitz, Sprint (five is the magic number; the Five-Act Interview; interviewer tips) |
| company sunk costs 1 | Kahneman, Thinking, Fast and Slow (the sunk-cost fallacy; escalation of commitment; the disposition effect) |
| company first principles 1 | Parrish, The Great Mental Models, vol. 1 ("First Principles Thinking") |
| company leverage points 1 | Meadows, Thinking in Systems, ch. 6 ("Leverage Points—Places to Intervene in a System") |
| company hedgehog concept 1 | Collins, Good to Great, ch. 5 ("The Hedgehog Concept") |
| company first who 1 | Collins, Good to Great, ch. 3 ("First Who . . . Then What") |
| company flywheel 1 | Collins, Good to Great, chs. 7–8 (technology accelerators; "The Flywheel and the Doom Loop") |
| company bored people quit 1 | Lopp, Managing Humans, ch. 28 ("Bored People Quit") |
| company top risks 1 | Sommerville, Software Engineering 9E, §22.1 "Risk management" |
| company default alive 1 | Graham, "Default Alive or Default Dead?" (2015), "The Fatal Pinch" (2014) and "Ramen Profitable" (2009); a16z, "Charts of the Week" (18 September 2026, SVB and SimpleClosure data) |
| company running a raise 1 | Graham, "How to Raise Money" (2013); Wilson Sonsini, The Entrepreneurs Report, Q1 2026 |
| company date, scope or people 1 | Martin, Clean Agile, ch. 1 (pdf pp. 37–61); Brooks, The Mythical Man-Month, ch. 2 (pp. 14–26) |
| company which entity 1 | Y Combinator FAQ; IRS pages on corporations and LLCs; IRS Instructions for Form 5472 (Rev. December 2024); Delaware Division of Corporations (annual report, franchise tax methods) |
| company signal or noise 1 | Scholtes, The Leader's Handbook (pp. 26–29, 38, 164, 308, 314); Kahneman, Thinking, Fast and Slow (pdf pp. 172–173) |
| company interviewing 1 | McDowell, Cracking the Coding Interview, 6th ed.; Lex Fridman Podcast #471 transcript (Sundar Pichai, 5 June 2025) |
| coding comments 1 | Clean Code ch. 4; Refactoring "Comments" smell; Knuth, "Literate Programming" (1984); SICP preface |
| coding naming 1 | Clean Code ch. 2 "Meaningful Names"; Pike, "Notes on Programming in C" (1989) |
| coding concurrency 1 | SICP §3.4; Effective Go ("Share by communicating"); Armstrong, Erlang thesis (2003) |
| coding types 1 | Cardelli, "Type Systems" (2004); Gao, Bird & Barr, "To Type or Not to Type" (ICSE 2017); Hickey, "Effective Programs" (2017, transcript) |
| coding class responsibility 1 | Clean Code ch. 10 "Classes"; Clean Architecture ch. 7 "SRP"; Refactoring (Large Class, Divergent Change, Shotgun Surgery) |
| coding inheritance 1 | Refactoring (Refused Bequest; Replace Inheritance with Delegation and back); Effective Go ("Embedding"); Clean Architecture ch. 9 "LSP" |
| coding fail fast 1 | The Pragmatic Programmer ("Dead Programs Tell No Lies", "Assertive Programming", "Design by Contract"); Armstrong (2003) |
| coding dependencies 1 | Clean Architecture ch. 11 "DIP"; Clean Code ch. 11 "Systems"; Growing Object-Oriented Software (context independence); Working Effectively with Legacy Code (singletons) |
| coding review 1 | Google Engineering Practices, code review guide |
| coding measure first 1 | Pike, "Notes on Programming in C" (Complexity); The Pragmatic Programmer, "Algorithm Speed" |
| coding debugging 1 | The Pragmatic Programmer, "Debugging" (pp. 91–98); Pressman & Maxim, section 22.9 "The Art of Debugging" (pp. 488–493) |
| coding pairing 1 | The Clean Coder (pp. 62–65, 164); Cockburn & Williams (XP2000); Peng et al., arXiv 2302.06590 (2023); METR (July 2025, February 2026) |
| coding formatting 1 | Effective Go, "Formatting"; Google code review guide ("The Standard of Code Review", "Style"); Clean Code, ch. 5 |
| coding rewrite or refactor 1 | Spolsky, "Things You Should Never Do, Part I" (2000); Fowler, Refactoring (when to and when not to refactor) |
| coding third-party boundaries 1 | Clean Code, ch. 8 "Boundaries" |
| coding code smells 1 | Beck and Fowler, Refactoring, ch. 3 "Bad Smells in Code" |
| coding function arguments 1 | Clean Code, ch. 3 (function arguments; command query separation); Refactoring (long parameter list) |
| coding know why it works 1 | The Pragmatic Programmer, "Programming by Coincidence" (and the "Evil Wizards" warning) |
| coding broken windows 1 | The Pragmatic Programmer, "Software Entropy"; Sommerville, Software Engineering 9E, §9.2 "Program evolution dynamics" (pp. 240–242) |
| coding test the tests 1 | The Pragmatic Programmer, "Ruthless Testing" |
| coding duplication (DRY added) | The Pragmatic Programmer, "The Evils of Duplication" (on the existing duplication card) |
| coding reviewing generated code 1 | Pearce et al., IEEE S&P 2022 (arXiv 2108.09293); Perry et al., ACM CCS 2023 (arXiv 2211.03622); OWASP, "Secure Coding with AI Cheat Sheet" (fetched 2026-12-05) |
| flags 1 | Hodgson, "Feature Toggles (aka Feature Flags)" (2017); Wikipedia, "Knight Capital Group" |
| appstore 1 | Apple, "App Store Review Guidelines" (16 October 2026); Google Play Console Help, account deletion requirements |
| db +1 | Sato, "Parallel Change" (2014); Xu, "Online migrations at scale" (Stripe, 2017) |
| infra +1 | Kubernetes, "CronJob"; GitHub Docs, "Events that trigger workflows" (schedule) |
| infra +1 (twelve-factor) | The Twelve-Factor App: Config, Backing services, Dev/prod parity, Disposability, Logs |
| infra +1 (containers) | OWASP Docker Security Cheat Sheet |
| infra +1 (network exposure) | NSA and CISA advisory AA23-278A (2023); AWS VPC User Guide and RDS User Guide pages |
| infra +1 (push tokens) | Firebase, "Best practices for FCM registration management" |
| infra +1 (edge rate limits) | nginx.org, "Module ngx_http_limit_req_module"; NGINX Community Blog (2017, multiple limits only) |
| pay (webhook-events widened) | GitHub Docs: best practices for webhooks; validating deliveries; handling failed deliveries |
| db +1 (time) | W3C, "Working with Time and Timezones" (2026 draft); Skeet, "Storing UTC is not a silver bullet" (2019) |
| db +1 (search) | PostgreSQL documentation, chapter 12 "Full Text Search" and "pg_trgm" |
| db +1 (normalisation) | Elmasri & Navathe, Fundamentals of Database Systems, 7th ed., ch. 14 |
| ir +1 | Manning, Raghavan & Schütze, Introduction to Information Retrieval, ch. 2 |
| agents 1 | Russell & Norvig, AIMA 3rd ed., §2.2; METR, "Recent Frontier Models Are Reward Hacking" (June 2025) |
| pay +1 (webhooks) | Standard Webhooks specification; OWASP SSRF Prevention Cheat Sheet |
| mail +1 (marketing consent) | 15 U.S.C. 7704 (CAN-SPAM); 16 CFR 316.3; UK PECR 2003, regulation 22 |
| pay +1 (tax on digital sales) | European Commission, VAT One Stop Shop portal (register; declare and pay); HMRC, "The VAT rules if you supply digital services to private consumers" (updated 28 March 2022) |
| pay +1 (subscriptions) | 15 U.S.C. 8403 (ROSCA); Custom Communications v. FTC (8th Cir. 2025); FTC Federal Register notices of 12 February and 13 March 2026; BGB section 312k |
| webq +1 | Google Search Central, "Introduction to robots.txt" and "Block Search indexing with noindex"; "Overview of the Google-Extended token" |
| webq +1 (i18n) | W3C, "Choosing & applying a character encoding" and "Personal names around the world"; Unicode CLDR, "Plural Rules" |
| azai 7, awsai 8 | Azure Architecture Center AI guidance (2026); AWS Well-Architected Generative AI Lens (2025) |
| ir 5 | Manning, Raghavan & Schütze, *Introduction to Information Retrieval*, ch. 8; Joachims et al. (2005) on clicks; Thomas et al. (2024) on model-written relevance labels |
| gpu 12 | Mooncake (Kimi's serving system), DeepSeek's V3/R1 inference overview, Orca, vLLM, and two model providers' docs on rate limits, prompt caching and batch processing |

Each file in `system-design-brain/cards/` lists its sources, with URLs and fetch dates for the web ones.

### Works without the books

Everything the skill uses to design is in the cards: the question, what it drives, the branches in our own words with page numbers, when to skip it, the failure story, and a short verbatim quote.

The books and the saved web pages are not in this repository, because they belong to their owners. What ships instead is the result of checking against them:
- `system-design-brain/verified.tsv` records, for every card, where its quote was found when it was audited against the source, and when. `show` prints that line at the end of each card.
- `system-design-brain/source-urls.tsv` gives the original URL of every web source.
- `page` re-reads a cited page if the source is on your machine. If it is not, `page` prints the recorded check for that page and the URL instead of failing.

To re-read pages yourself, put the book PDFs under `~/code/books` (or set `SD_BOOKS_DIR`) with the file names in `BOOKS` in `lookup.py`, and save web pages into `system-design-brain/sources/` with the names in `WEB`. Re-reading needs `pdftotext` (poppler).

### How it was checked

- **Quotes** ([`verified.tsv`](system-design-brain/verified.tsv)). An audit script opens the cited page or section for every card and looks for the quote. Of 279 quotes cited by page: 276 on the cited page, 2 starting there and running onto the next, 1 confirmed by eye (a pull-quote that both PDF extractions scramble). Of 48 cited by section of a web page: 37 in the cited section, and 11 found in the saved page where the checker could not tie them to the section named.
- **On designs.** On two brainstorms ([`experiments/brainstorm/`](experiments/brainstorm/)), 35 of 41 design points found a card, 22 were sharpened, 1 decision changed, and the index added 11 points. On three AI-service designs (given in conversation, tallied in [`agents/shared/findings.md`](agents/shared/findings.md) under E-020), 41 of 57 points were sharpened, 2 changed, and 9 were added. Reruns after the AI and GPU cards were added ([`experiments/ai-rerun/`](experiments/ai-rerun/)): an enterprise-search design gained 13 points, and of the 3 gaps it had admitted, 2 are now covered and 1 partly; a ChatGPT-at-scale answer had 1 claim corrected, 4 sharpened, 4 added.
- **Search** ([`experiments/retrieval-test/`](experiments/retrieval-test/)). At 327 cards, searching with a whole design point puts 39% of the right cards from the original test set in the top 20, and 69% of the right cards from the 45 newest. That is under half for the older cards, so the skill reads the full index first and uses search as a check.

- **Earlier tests** of whether the cards help at all, including one where they did not beat noise, are listed in [`experiments/README.md`](experiments/README.md).

**Judged blind (E-047).** On six design briefs, a separate Claude session scored answers that followed the brain's earlier instructions (cite sources in the body, list open questions with sources) 6.0 out of 10 against 8.5 for plain answers, lower in 23 of 24 judgments: the same crowding-out found for the company brain. With the instructions changed as for the company brain (design from the team's situation first, then check it against the cards and change it only where a card changes what to do, sources in one closing line), the brain's answers scored 8.6 against 7.6 and were picked best in 21 of 24, while all still cited the books. The judge is one model, and the briefs and the new instructions are the card author's ([`experiments/sd-judge/`](experiments/sd-judge/)).

**On other people's questions (E-051).** All three brains, with the revised instructions, then answered eight questions each that other people had posted in 2026 (Ask HN for the company brain, Software Engineering Stack Exchange for system design, Code Review Stack Exchange for coding), judged blind by Opus 5.5 and by Sonnet 5.5. In five of the six brain-and-judge pairs the brain's answers scored within half a point of plain answers or above; averaged over all six they were level (+0.04 out of 10). The system-design gain above did not carry over: on these questions it was level (7.9 against 8.0 under Opus, 7.9 against 7.6 under Sonnet). The exception was coding under Sonnet, 7.3 against 8.1, where the judge called the closing citations padding. Both judges are Claude models ([`experiments/public-briefs/`](experiments/public-briefs/)).

**Inferring a real company's stack (E-055).** Asked to infer ten YC companies' architectures from their public pages, Claude named technologies that covered 0.31 of those in the companies' own engineering job postings, less than a fixed generic startup template (0.48) or the company's name alone (0.43). With the brain the figure was 0.33, no measurable difference. Public product pages show what a company sells, not what it runs ([`experiments/reverse-arch/`](experiments/reverse-arch/); three earlier designs stopped because published architecture write-ups were too rare to score against).

**Limits.** In the earlier design tests, Claude wrote the design points, wrote the cards and judged the matches, so they are not blind. A blind test, with design points written by a person, is set up and waiting for input. Cards cover chosen chapters, not whole books, so silence is not evidence. The vendor sources (AWS, Azure, model providers) describe their own services and lean toward them.

## A second brain: coding styles (in progress)

[`coding-styles-brain/`](coding-styles-brain/) is a smaller skill for code rather than systems. Its cards take one everyday coding decision (types versus operations, where state lives, data versus objects, layers, function size, recursion and early exits, errors, validating input, where effects go, what makes code modular, duplication versus abstraction, simple versus easy, building only for today) and set out what different schools say about it: SICP, *Clean Code* and *Refactoring*, functional writers (Hughes, "Out of the Tar Pit", King, Minsky, Wlaschin, Seemann) and simplicity writers (Hickey, Metz, Fowler, Carmack, tef). Each card says how to tune code toward simpler, more abstract, more functional or more object-oriented, and when each choice fits. It also carries the less-known points the books make.

It is built this way because of a check made first ([`experiments/coding-recall/`](experiments/coding-recall/)): Claude's recall of what these sources say was already good (34 of 36 claims about the three books, 14 of 16 about the functional writers, 15 of 15 about the simplicity essays, none invented), so cards that restate them would add little. Judged blind on six coding requests ([`experiments/code-judge/`](experiments/code-judge/), E-050), answers that named the school and book behind each change scored 6.5 out of 10 against 8.6 for plain answers. With the same change of instructions as the other two brains (write the change first, then check it against the cards, sources in one closing line) they scored 7.7 against 8.0, level rather than better, and still named their sources. One judge model, and the requests are the card author's. On eight public Code Review questions (E-051) the result split by judge: 8.4 against 8.0 under Opus, 7.3 against 8.1 under Sonnet. 38 cards as of 2026-12-05, with every quote checked at its page, section or article ([`verified.tsv`](coding-styles-brain/verified.tsv)). Install it the same way: Where it clearly helped was unit tests ([`experiments/test-quality/`](experiments/test-quality/), E-070): asked to test a 44-line billing job that calls a payment library and the clock directly, plain Claude's tests caught all 20 bugs planted in it, but 40 of their 53 tests broke when the code passed the same values by keyword, because they asserted exact calls on mocks. With the brain, the tests caught the same 20 bugs and 1 of 49 broke. One task and three runs each.

```sh
cp -R agentic-crafter/coding-styles-brain ~/.claude/skills/coding-styles-brain
```

## A third brain: company and product (started)

[`company-brain/`](company-brain/) covers founder decisions for building a company proof of concept, often alone: how to test demand, whether to take on an incumbent, how small the team can stay, what to charge, when to pivot, whom to hire first, what to leave out, whether to raise money, and how far to trust your own estimates. Each card sets classic books from the author's library (*The Lean Startup*, *Sprint*, *Zero to One*, *Crossing the Chasm*, *The Innovator's Dilemma*, *The Personal MBA*, *The Hard Thing About Hard Things*, *The Goal*, *The 80/20 Principle*, *Thinking, Fast and Slow*, *Thinking in Systems*, *The Great Mental Models*) against sourced cases of companies funded or sold in 2025–2026, and says where the old advice still holds and where it has broken. Every case carries a warning that funding is not evidence of success. A test on six founder questions ([`experiments/company-test/`](experiments/company-test/), E-035 and E-036) found two things. Answers written after consulting the brain did carry its specific points (about 3 of 4 per question, against about 1 without it) and named recent cases. But a separate Claude session, judging blind, rated those answers worse than plain ones in all 24 comparisons (5.7 against 8.6 out of 10): book citations and case stories took the space that plain answers gave to advice specific to the founder's situation. A retest (E-046) changed the brain's instructions: write the answer from the founder's situation first, then use the cards only where one changes what to do, with sources in one closing line. The same judge then scored brain answers level with plain ones (7.9 against 8.0, picked best in 14 of 24), and they still carried about twice as many of the cards' points; the old instructions over the same cards stayed 2.4 points below. The new instructions were written after reading that judge's complaints and tested on the same six questions. On eight public Ask HN questions and with a second judge (E-051) they stayed level: 7.9 against 7.7 under Opus and 7.6 against 7.5 under Sonnet, picked best in 10 of 16 under each. The plan for further branches is in [`BRANCHES.md`](BRANCHES.md).


## A fourth brain: diagrams (started)

[`diagrams-brain/`](diagrams-brain/) covers how to draw qualitative diagrams a reader can follow: which diagram and which level of zoom (the C4 model's system context, containers, components, dynamic diagrams), one point per picture with the caption written first, labelling every box and arrow, leading the eye from one starting point, sets of diagrams that read in order, and what Mermaid lets you control. Six cards as of 2026-12-06, from the C4 model, Google's technical-writing course and Mermaid's documentation, with every quote checked ([`verified.tsv`](diagrams-brain/verified.tsv)). It was started because the user found the brains' diagrams hard to follow; whether diagrams drawn with it read better has not been tested yet. Install it the same way:

```sh
cp -R agentic-crafter/diagrams-brain ~/.claude/skills/diagrams-brain
```

[`software-diagrams/`](software-diagrams/) is the skill that draws with those cards. It writes a short set in Mermaid, overview first (system context, then containers, then one step-by-step flow where a flow is risky), with a plain opening paragraph before the first diagram and a caption under each. Its `check.py` turns the cards' rules into errors and warnings (title, reading direction, unlabelled or two-way arrows, more than 12 elements, colours without a key, missing captions, one element under two names): on a set with one planted fault per rule it found all of them, and on a clean set it found nothing. Its `render.mjs` renders each diagram to an image through a local browser so the layout itself gets looked at. The first round of looking changed the templates: diagrams with a key go top to bottom (left to right came out almost five times wider than tall), labels wrap wider, and the key goes last so the eye starts at the users. Rated blind by the user on two first-release designs (E-073), the same text with this skill's diagrams and a plain opening scored 10 and 10 for its diagrams against 5 and 6 for the originals, and 8 and 10 for ease of following against 5 and 5; the user would hand over the new version of both. One reader, two designs.

```sh
cp -R agentic-crafter/software-diagrams ~/.claude/skills/software-diagrams
# rendering (optional): mermaid and puppeteer-core in a tools folder, see software-diagrams/SKILL.md
```

## A fifth brain: memory and CPU (started)

[`memory-brain/`](memory-brain/) covers memory and CPU use in large data jobs and long-running services, and the improvements that are often missed: finding which resource is the bottleneck, and why a high %CPU can mean a processor stalled on memory; whether a job needs a cluster at all or one machine with an engine that spills to disk; memory settings that multiply under load (PostgreSQL's work_mem, Spark's unified memory, JVM object overhead); reading memory in cache-line order; struct padding and field order across C, Go, Rust, the JVM and Python; false sharing between threads; garbage collectors in containers; stale data in caches; and telling memory growth from a leak on a live process. Nine cards as of 2026-12-29, from Brendan Gregg, Ulrich Drepper, Sergey Slotin, Eric S. Raymond, McSherry, Isard and Murray's COST paper, Facebook's memcache paper and the Linux, Go, PostgreSQL, Spark, DuckDB and Python documentation, with every quote checked ([`verified.tsv`](memory-brain/verified.tsv)). Before reading, Claude wrote down 17 claims from memory (R-194): 12 were supported, 4 partly and none wrong, so the cards mostly add the sources' numbers and corrections, such as Gregg's admission that his IPC cut-off of 1.0 is made up and should be calibrated, and Slotin's benchmark where a structure of arrays loses. A second batch (R-195) adds eight cards on GPU memory in training and fine-tuning: where the memory goes (16 to 18 bytes per parameter with Adam, before activations), checkpointing and selective recomputation, ZeRO stages, FSDP and CPU offload, fp16, bf16 and loss scaling, 8-bit and 4-bit quantisation and grouped-query attention, FlashAttention's memory traffic, whether a GPU job is compute-, memory- or overhead-bound, and PyTorch's allocator. Recall there was 13 of 16 supported and 3 partly. A third batch (R-196) adds eight cards on agent memory: context as a limited budget (Lost in the Middle, Chroma's context-rot report), the kinds of memory (CoALA), paging between the prompt and outside stores (MemGPT, Claude's memory tool), ranking what to recall (Generative Agents, LongMemEval), adding, updating and forgetting (Mem0), compaction, notes and sub-agents (Anthropic's engineering posts), learning from attempts (Reflexion, Voyager), and testing memory (LongMemEval, LoCoMo). Recall there was 13 of 16 supported, with one error: Mem0 does not beat full context on accuracy, only on cost. A fourth batch (R-197) adds seven cards on low-level code: reading what the compiler did (vectorizer remarks, -march), helping the vectorizer (restrict, padding, why float sums need reassociation and why -ffast-math is risky), hand-written SIMD, branch or branchless (a mispredict costs 15-20 cycles; branches win above about 75% predictability), dependency chains and accumulators, honest benchmarks, and passing the compiler facts it cannot prove, from Slotin's Algorithms for Modern Hardware, the LLVM and GCC manuals and Agner Fog. Recall there was 14 of 16 supported, none wrong. In one test (E-082, eight problems written by the card author, graded against a key fixed in advance), answers with the brain stated all 32 of the expected specifics against 28 without it, never fewer, at about 2.3 times the cost; neither version made any of the planted errors, so plain Claude already gets most of this right.

```sh
cp -R agentic-crafter/memory-brain ~/.claude/skills/memory-brain
```

## A sixth brain: writing for a reader (started)

[`writing-brain/`](writing-brain/) covers writing technical prose and documentation for a reader who does not share the writer's knowledge. It starts from who the reader is and what they need, puts the one main point in the title and at the start, and gives context before new material at every scale. Inside a sentence it puts old information first and new information last, keeps the subject close to its verb, and states the action as a verb instead of hiding it in a noun. It says when the passive is the better choice, keeps one idea to a sentence and one name to a thing, and cuts stale phrases. For documentation it separates tutorials, how-to guides, reference and explanation. The sources are Gopen and Swan's "The Science of Scientific Writing", Olah and Carter's "Research Debt", the US plain-language guidelines, Google's Technical Writing One, Diátaxis, Orwell's "Politics and the English Language" and Mensh and Kording's "Ten simple rules for structuring papers". A second set of nine cards looks at how classic papers and math books describe hard problems simply. Darwin states his whole theory in one sentence. Einstein opens with a magnet and a conductor. Shannon sets meaning aside and asks what any measure of information must do. Feynman puts an encyclopaedia on the head of a pin with arithmetic the reader can check. Knuth and Halmos keep words around symbols. Axler proves that eigenvalues exist without determinants. Turing replaces "Can machines think?" with a game that can be played and scored. Watson and Crick call their double helix a suggestion and "unproved". Olah and colleagues state their claims strongly enough to be wrong. All 118 quotes are checked character for character against saved copies, and the record is in `verified.tsv`. `check.py` runs the rules code can check on a draft (verbs hidden in nouns, noun strings, acronyms before they are spelled out, and, as notes, long sentences); each was kept, demoted or dropped by a rule frozen before it was calibrated on the sources' own bad examples and on the exemplar passages (`calibrate.py`, `test_check.py`). Twenty-eight longer passages are cut from the same copies by `passages.py` (one command builds and checks them) and opened with `lookup.py passage ID`; the passages and sources stay on the machine that fetched them, and `passages.tsv` with `passages.lock.tsv` records exactly which text each one is. In a blind test the user judged (E-087), explanations written after reading the cards were preferred in none of eight pairs and the plain ones in seven, so the skill is now a reference for revising and for what the sources say, not a recipe for drafting.

```sh
cp -R agentic-crafter/writing-brain ~/.claude/skills/writing-brain
```

## Repository layout

- `system-design-brain/`: the skill (`SKILL.md`, `lookup.py`, `cards/`).
- `coding-styles-brain/`: the second skill, on coding styles (`SKILL.md`, `lookup.py`, `cards/`).
- `company-brain/`: the third skill, on founder decisions (`SKILL.md`, `lookup.py`, `cards/`).
- `memory-brain/`: memory and CPU use (`SKILL.md`, `lookup.py`, `cards/`, `verified.tsv`).
- `writing-brain/`: writing for a reader (`SKILL.md`, `lookup.py`, `cards/`, `verified.tsv`).
- `crafter/`: one entry point that searches all brains at once and opens any card from the brain that owns it. It also carries the **round trip**: a full system design passed forward through the coding and company brains and back, to cut it to what a small team should build first; in a blind test Claude judges preferred it to a plain first-release cut in 8 of 8 judgments ([`experiments/reverse-arch/`](experiments/reverse-arch/), E-060), but a person judging the same designs blind split 2 of 4, preferring the plain designs for one company as easier to read ([`experiments/human-judge/`](experiments/human-judge/), E-067).
- `tools/check.py`: one command for every check (skill descriptions, stated card counts, every lookup, every cited source's link, and the quote audits, coding examples and writing tests where the sources are on the machine); `--fix` corrects stated card counts, and `--install` makes it the git pre-commit hook (run it once in a new clone).
- [`experiments/`](experiments/): every test of the brain, with its question, result and ticket ([index](experiments/README.md)).
- `agents/`: the records behind it. Tickets per role, `agents/shared/findings.md` (what each research step found, with numbers), `agents/shared/decisions.md`, and the citation audit (`agents/researcher/findings/cite-audit/`).
- `CARD.md`, `threads.md`, `plan.md`, `CHANGELOG.md`: the working protocol. One question open at a time, with both outcomes written down before the work.

Older records refer to `agents/engineer/workspace/` for the skill and the experiments; they moved to the top level on 2026-11-28 (tickets E-026, E-027).

Built with Claude Code.
