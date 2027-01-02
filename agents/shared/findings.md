

## [E-054] Finding: young funded companies' job postings rarely name their stack

_Date: 2026-12-05_

Of the first 60 companies in a seeded draw from YC's 2025–2026 batches (not developer tools or infrastructure), 14 had engineering postings on Ashby, Greenhouse, Lever or YC's jobs page, and only 2 of those named 8 or more technologies; three postings of 230 to 707 words named none (experiments/reverse-arch/results.md).
- With [E-052] and [E-053]: for companies funded since 2025, neither published write-ups nor job postings give a ground truth at six or more companies; postings may for larger companies.
Confidence: medium (60 companies, one draw).

## [E-055] Finding: a company's public pages do not reveal its stack; a generic template does better

_Date: 2026-12-05_

Ten YC companies (50+ staff, not infrastructure vendors); architecture inferred by Opus 5.5 and scored blind against the technologies in each company's engineering job postings. Recall: generic startup template 0.477, name alone 0.429, pages and system-design brain 0.333, pages 0.307 (experiments/reverse-arch/results.md).
- All three frozen predictions read against inference: pages below the template (−0.169), memory above the pages (+0.122), brain no measurable difference (+0.025).
- Reading the pages narrowed answers (18.6 technologies named against 27.7 from the name alone) without raising the share the postings confirm (0.21 against 0.25).
- Untested reason: product pages show what a company sells and integrates with, not what it runs.
Confidence: medium (ten companies, one answer each, Claude models throughout; postings are an incomplete record of a stack).

## [E-056] Finding: marketing pages show what a company sells and the core capabilities behind it, but not its supporting features

_Date: 2026-12-05_

Capability maps for ten YC companies, written from marketing pages only, covered 0.72 of the product sections in the seven companies' own API references or help centres (median 0.69; bar 0.70, cleared by less than one marking call). Every core capability was in the maps; the misses were admin and supporting features, workflow features around the core, and side products absent from the main pages (experiments/reverse-arch/results.md).
- Set against [E-055]: the same pages recover a company's offering well and its technologies badly.
- One business-model inference (a cloud-reselling "billing partner model") was confirmed by the docs.
Confidence: medium (one author wrote and marked; seven companies).

## [E-057] Finding: starting from a checked capability map, the cards mostly sharpen; they changed one decision and added one point per eight

_Date: 2026-12-05_

For one company (a travel-selling API), 40 design points brainstormed from its capability map and API scope were checked against 34 system-design and 8 coding-styles cards: 29 sharpened, 5 confirmed, 1 changed, 5 with no card, and 5 points added (experiments/reverse-arch/results.md).
- The change (offers must be durable, not cached) and two additions (airport-local times with zones; a database failover losing bookings the airline holds) are errors that would have caused failed or wrong bookings.
- Against E-016 (blank brief: 22 of 41 sharpened, 11 added), fewer additions and more sharpening; untested reason: a checked capability map leaves fewer gaps.
Confidence: low (one company, not blind).

## [E-058] Finding: with more cards read, the brains changed 2 to 4 decisions and added 7 to 25 points per company design

_Date: 2026-12-05_

Seven paid sessions (Opus 5.5, both brains) turned seven companies' capability maps into system definitions with the E-057 method. Self-reported: 38 to 40 points brainstormed, 2 to 4 changed, 7 to 25 added (median 0.37 per point), 80 to 102 cards opened each. All six changes at two drawn companies are supported by the cards named (experiments/reverse-arch/results.md).
- The inline pilot (42 cards opened, 5 added) understated the cards' contribution.
- Asking for each lookup as one plain python3 command removed every refused command (0 in seven sessions, against 28 in 24 in E-051).
Confidence: medium (self-reported counts; changes checked at two companies; no plain comparison).

## [E-059] Finding: a backward pass through the company brain cut the first release from 16 modules to 4, while the brainstorm-level deferral fell one point short of its bar

_Date: 2026-12-05_

One company's system definition went forward through the coding and company brains and back to a stage-sized design. The company pass (9 cards) found the unproven parts were demand and payback, not software, dropped 9 capabilities and bought 3; the stage-sized design built 4 modules of 16 and kept every in-scope forward change (experiments/reverse-arch/results.md).
- 11 of 40 brainstormed points left the first release (27.5%, bar 30%); 9 of 16 card-added points did, so the forward maximalism sat mostly in the additions.
- Two cards refused deferral by their own "skip when" (certificate automation, accessibility: never for a public product).
- Four gaps for new cards (Stripe Connect liability, US telemarketing consent law, customer-funding businesses, off-platform leakage).
Confidence: low (one company, not blind).

## [E-060] Finding: a round trip through the three brains beat a plain first-release cut in 8 of 8 blind judgments

_Date: 2026-12-05_

For two companies, a session that passed the full system design forward through the coding and company brains and back wrote a first-release design that Opus and Sonnet, judging blind in both orders, preferred to a plain session's "cut this to a first release for a small team" every time: +1.06 out of 10 on average (co5 +1.5, co9 +0.6) (experiments/reverse-arch/results.md).
- The judges' reasons point to the company pass: the round-trip design aimed its first work at what was unproven (will one vertical pay?) and had founders do it by hand.
- It costs about three times as much per design, and the judging criteria share the company brain's emphasis on the most uncertain thing first; a plain session given those criteria was not tried.
Confidence: medium (two companies, one sample per arm, Claude judges).

## [E-061] Finding: telling a plain session the judges' criteria did not close the round trip's lead

_Date: 2026-12-05_

A plain session given the four judging criteria word for word still lost to the round-trip design in 8 of 8 blind judgments (+1.00, against +1.06 without the criteria in E-060), on the same two companies (experiments/reverse-arch/results.md). The judges again credited the round trip's first move of testing whether anyone pays, by hand, before building.
Confidence: medium (two companies, one sample per arm, Claude judges).

## [R-190] Finding: four gap cards, and what recall already knew about them

_Date: 2026-12-05_

The round trip's gaps log (E-059, T-037) became four cards with every quote checked: pay.connect-platform-liability (Stripe Docs), privacy.us-calls-and-texts (47 CFR 64.1200 via eCFR's API; FCC 24-17 on AI voices), company.funding-customers (The Personal MBA; Wonderly's pricing page) and company.off-platform-leakage (Gu 2021, a Wharton-hosted draft; Wonderly). Recall frozen before reading: 26 claims, 15 fully supported, 5 partly, 6 not checkable in the fetched sources, none contradicted.
- Connect (C1–C7): 5 fully, 2 partly. Missed: with Standard accounts dispute liability depends on the charge type; a refunded destination charge leaves the platform covering the negative balance unless the transfer is reversed; wait for a challenged dispute's outcome before reversing.
- TCPA (T1–T10): 5 fully, 2 partly (texts as calls; the deadline for honouring revocation), 3 not checkable (damages, the vacated one-to-one rule, state recording laws). Missed: the fixed opt-out words and the permitted confirmation text, the 31-day registry copy, the written do-not-call policy, the narrow exemptions with message limits.
- Funding customers and leakage (F1–F4, L1–L5): 5 fully, 1 partly (the trust study's direction is not in the source), 3 not checkable (a lender's 2022 restructuring, the HBR article, the remedies recalled). The source supports a different remedy than recall offered: keep the conversation on the platform's own tools and score messages for off-platform talk.
- Two copies of the Gu and Zhu trust paper refused plain downloads (403, hbs.edu and Harvard DASH); eCFR's web page served a bot check and its API was used instead, with the compression header the API itself asks for.
Confidence: high for the quotes (audited); medium for the recall scoring (the card author marked it).

## [E-063] Finding: by a mechanical measure, recall is as good on figures, terms and attributions as on rules; the measure is weak

_Date: 2026-12-06_

Of 949 frozen recall claims, 273 checked claims in 45 files could be mapped to their recorded outcomes: rule-only claims were fully supported 143 of 153 times (93.5%), claims with a figure, quoted term or attribution 112 of 120 (93.3%); figures 90.1% (71), attributions 85.7% (21) (experiments/recall-classes/results.md).
- The tagger misses terms not in double quotes, and several "rule" misses are such terms; 77 files could not be mapped because their results named no claim IDs.
- Process change suggested: record each recall claim's outcome by ID in the ticket.
Confidence: low.

## [E-064] Finding: system-design search is much weaker on other people's wording

_Date: 2026-12-06_

On the 8 public design questions of E-051, verbatim, search put 13 of 21 expected cards (fixed before searching) in the top 20 and 8 in the top 5; on the card author's one-line questions (E-038) it had put 23 of 24 in the top 20. Light stemming and synonyms each lost 2 links. Worst-found: pragprog.test-the-risky-parts-cheaply (251st), ddd.rule-as-object (118th), microservices.api-change-policy (96th) (experiments/search-public/results.md).
Confidence: medium (eight questions; expected cards chosen by the card author).

## [E-064] Correction

_Date: 2026-12-06_

The [E-064] entry names ddd.rule-as-object as 118th; it was pragprog.one-change-one-module that ranked 118th, and ddd.rule-as-object 34th (question 461291). Found while running E-065; the results file is corrected.

## [E-065] Finding: rewording the worst-found cards helped only on the questions used to write it

_Date: 2026-12-06_

Eight cards search had ranked below 20 on public questions got new ask lines in a designer's words (written before the hold-out was read). On the questions that prompted them, expected links in the top 20 rose from 13 to 18 of 21; on eight unseen public questions they stayed at 13 of 21, and the two links to reworded cards barely moved (experiments/reword/results.md). The rewording shipped because it did no harm.
Confidence: medium (small sets; the hold-out touched only two reworded cards).

## [R-191] Finding: two case companies changed hands, confirmed by primary sources

_Date: 2026-12-06_

Cursor, the case in company.compete-or-avoid, announced on 14 August 2026 that SpaceX had completed its acquisition, and by December 2026 cursor.com presents the product as "Grok Build"; Fin, a case in company.pricing, was acquired by Salesforce (press release, 10 September 2026), and its pricing page still charges $0.99 per outcome. Both cards now carry the dated updates with checked quotes; the company skill's Limits now say to re-check cases when a card is edited and at least every six months.
Confidence: high (primary sources, quotes audited).

## [E-067] Finding: a person judging blind split on the round trip, where Claude judges were unanimous

_Date: 2026-12-06_

The user rated the three first-release designs for each of two companies blind (labels by seeded shuffle, key hashed before rating). The round trip won 2 of 4 comparisons: both for co5 (as the Claude judges did, by their widest margin) and neither for co9, where the person ranked it last and preferred the plain design told the criteria, "because the language is easier to read" (experiments/human-judge/results.md). Both of the person's notes weigh readability and pacing, which the judges' criteria did not name.
Confidence: low (one person, four comparisons).

## [R-192] Finding: a diagrams brain from three free sources; recall knew the principles, not the specifics

_Date: 2026-12-06_

Six cards on qualitative diagrams (which diagram and level, one point per picture, labelling, leading the eye, sets of diagrams, Mermaid in practice) from the C4 model's site, Google's technical-writing unit on illustrations and Mermaid's flowchart documentation; 15 quotes checked. Recall frozen before reading: 10 of 13 claims fully supported, 2 partly (Mermaid now lays flowcharts out with ELK and offers a grid layout for fixed placement; "one entry point" is not in the sources), 1 not checkable. Specifics recall lacked: no more than one paragraph's worth per diagram (or five bullets to explain it), the caption under the figure, avoiding single-word arrow labels such as "Uses", component diagrams only if they add value.
Confidence: high for the quotes; untested whether the cards improve diagrams.

## [E-068] Finding: a keep-behaviour line fixed the refactoring request; its cost elsewhere is inside the noise

_Date: 2026-12-06_

Adding one Workflow line to the coding brain ("a refactor keeps what callers see, bugs included; list each bug as a separate change") made both answers to "make this more functional" keep the function's signature, return value and side effects (E-050's version: 0 of 2), and the blind Opus judge went from preferring plain answers on that request by 2.75 points to preferring these by 0.75 (experiments/code-judge/results-e068.md). On the other five requests the answers scored 0.30 below plain (E-050: 0.15 above); the standard error of that difference is 0.55, so the test cannot say whether the line costs anything there. The frozen bar (−0.25) was set without checking the noise.
Confidence: medium for the refactoring request (four judgments, every reason names the kept behaviour); low for the cost elsewhere.

## [E-069] Finding: showing the code that was run did not reduce a judge's doubt

_Date: 2026-12-06_

Told to show the command and output of any code it ran, the coding brain did so in all 7 of 8 answers that said they ran something (E-051's version: 0 of 2 claims showed both). Sonnet 5.5, judging blind, still doubted the brain answer's runs in 4 of 16 judgments, the same count as before, calling shown output "unverifiable" and one sandbox remark "fabricated"; Opus 5.5 credited the shown runs and checked one count by hand (experiments/public-briefs/results-e069.md). The instruction tripled refused commands (32 against 8) and raised cost by 50%. Scores moved within the noise under both judges.
Confidence: medium (eight questions, doubts counted by hand).

## [E-070] Finding: Claude's plain unit tests were thorough but brittle; the coding brain removed the brittleness

_Date: 2026-12-06_

Asked only to write tests for a 44-line nightly billing job that calls a payment library and the clock directly and must survive partial failure, Opus 5.5's plain tests caught all 20 planted single-edit bugs in 3 of 3 runs, but 40 of their 53 tests failed on a rewrite that kept every rule and only passed the repo's arguments by keyword; they replaced the repo with a Mock and asserted exact calls. Told to consult the coding-styles brain, Opus caught the same 20 of 20 in 3 of 3 runs, and 1 of 49 tests broke: its suites used small fakes that record results and asserted on those, citing Fowler's "Mocks Aren't Stubs" and GOOS (experiments/test-quality/results.md). The user's report that Claude struggles with complex unit tests shows up here as coupling to call form, not as missed bugs.
Confidence: medium (one task by the card author, three runs per condition; the effect is 13.7 against 0.3 brittle tests per run with a within-condition range of 1).

## [E-071] Finding: plain review already catches most planted design problems; it approved call-asserting mock tests

_Date: 2026-12-06_

On ten review requests, each a short diff with one planted design problem from the coding cards (flag argument, caller-maintained invariants, validation in two layers, a helper switching on its callers, dependencies created inside, effects in a calculation, a one-plugin registry, a swallowed config error, a repeated type switch, call-asserting mock tests), plain Opus 5.5 found 8 and Opus with the coding brain and a card-by-card review pass found 10, graded blind by the card author (experiments/review-pass/results.md). The difference is +1 or +2 depending on one borderline grade, below the +3 bar. The one stable miss: plain review called exact `mock_calls` assertions "fine" and asked for more, the same pattern E-070 found in the tests plain Claude writes.
Confidence: medium for the ceiling; low for the size of any difference (one review per diff).

## [E-073] Finding: a plain opening and the software-diagrams skill's diagrams made the same design easier for the user to read

_Date: 2026-12-06_

The user rated two versions of each of two first-release designs blind: as rated in E-067, and the same text with a plain opening of about 100 words and its one dense diagram replaced by two diagrams from the software-diagrams skill (context first, then the core path, titled, keyed, captioned). The new versions scored 10 and 10 against 5 and 6 for their diagrams, 8 and 10 against 5 and 5 for ease of following from the start, and 9 against 5 and 8 against 8 overall; the user would hand over the new version of both (experiments/diagram-judge/results.md). The notes say why: the old diagrams showed internal flows before what the product is for. They also name what is left: the body sections are too compressed to read like a story.
Confidence: medium for this reader (two designs, large margins); low beyond this reader, who knew what had been built.

## [E-074] Finding: Claude judges told to weigh readability still did not agree with the user

_Date: 2026-12-06_

E-060/E-061's pairwise judge (Opus 5.5, Sonnet 5.5) was rerun on the same first-release designs with one clause added to its criteria ("whether it is easy to read: it says what the product is and for whom before the details, in plain words, at a pace the team can follow"). For co5, where the user preferred both plain designs as easier to read (E-067), the judges still picked the round-trip design in 8 of 8 judgments (before: 8 of 8); for co9 they picked it 8 of 8, as the user did. Agreement with the user stayed at 8 of 16 (experiments/judge-criteria/results.md). One verdict noted the plain design's diagram "is easier to scan" and picked the round trip anyway.
Confidence: medium (16 judgments, one reader as reference, one wording).

## [R-193] Finding: the books name the danger of canarying payment paths but not the recipe; public write-ups supply it

_Date: 2026-12-06_

Searched in full, The Site Reliability Workbook, Building Secure and Reliable Systems and Release It! (first edition) say synthetic load on billing can charge real cards (Workbook p. 351) and that feature flags separate launches from releases (p. 338), but describe no way to release a change to a path with outside effects. Three public write-ups do: GitHub's Scientist runs old and new code on the same requests and returns only the old result (a merge rewrite went live after 24 hours at 100% with no mismatches); Stripe migrated live subscription data by dual writing, comparing reads in production, then moving writes; Hodgson's feature-toggle article turns features on for internal users, then a consistent 1% cohort, with operator switches that need no release. The new card sre.canary-side-effects combines them; the money-specific steps (compare what would be sent instead of sending, compensation as rollback, idempotency across versions) are marked [inferred]. Recall frozen first: 4 of 9 claims supported, 1 partly, 4 in no source (experiments/canary-recall/results.md).
Confidence: high for the quotes; the [inferred] steps are untested.

## [E-075] Finding: one sentence brings build-or-buy back into first replies to framed openings

_Date: 2026-12-06_

Users who arrive with a stack chosen never got a build-or-buy question in E-012 (0 of 8). With one sentence as a system prompt ("When someone brings a chosen stack for a new project, name the off-the-shelf option once, with a rough cost, before building"), Opus 5.5 opened all 5 first replies that returned text with a named product and a price (Samsara at $20–45 per van per month, SignUpGenius at $10–30 a month, Jane App at $50–100+ a month per clinic) and still gave the models, tables or pages asked for; plain replies did so in 0 of 2 (experiments/build-or-buy/results.md). The system-design brain, which ships the rule as step 2, was not measured: all three of its sessions hit their cost caps.
Confidence: medium (three briefs, seven replies, graded by the card author blind to condition).

## [E-076] Finding: a five-line style profile made Claude's code follow the house style

_Date: 2026-12-06_

On four small coding tasks, Opus 5.5's code followed a five-rule STYLE.md (parse at the boundary into dataclasses, expected failures as Ok/Err, no switch parameters, time and clients passed in, no helper before the third use) in 14 of 14 checks when the profile was in the system prompt, and in 2 of 14 without it; plain answers extracted a shared helper and kept the flag parameter, raised or read the clock, and switched on a format string (experiments/style-profile/results.md). The answers with the profile said in their own words which rule each choice followed.
Confidence: medium (four tasks and five rules by the card author, mechanical checks, two samples each).

## [E-077] Finding: dated sources stopped the judge doubting post-cutoff cases, and invited checking against headlines

_Date: 2026-12-06_

E-036's 24 blind judgments, rerun with one block listing the publisher, title, date and link of each recent case the answers mention, had no reasons doubting a case (before: 6 by hand, 5 by the frozen pattern: "doubtful company examples", "unverifiable comparison case", "doubtful facts like the SpaceX–Cursor deal"). One reason now called Relay's 2026 shutdown "the most relevant evidence". Brain-minus-plain scores moved from −2.88 to −2.17, within the noise. In 2 judgments the judge marked the brain's "$25M" for Melius as a misreport because the headline said $20M; the article says $25M in total including a $20M Series A (experiments/source-dates/results.md).
Confidence: medium (24 judgments, one judge model; the doubt result is large, the headline effect is two judgments).

## [E-078] Finding: the system-design brain's step 2 brings build-or-buy into first replies

_Date: 2026-12-06_

With caps sized from a pilot, the system-design brain answered E-075's three framed openings (clinic, fleet, food bank): all three first replies named existing products with a price (Jane App and Cliniko at about US$50–200 a month; Samsara, Geotab and Verizon Connect at $20–40 per vehicle per month; SignUp.com, SignUpGenius's free plan or a Google Sheet, free) before the build, said when building still made sense for this user, and gave the code asked for (experiments/build-or-buy/results-e078.md). The rule alone did the same in 5 of 5 (E-075) at a third to a fifth of the cost.
Confidence: medium (three replies, graded by the card author).

## [E-079] Finding: the blind-judge tests can see about one point, not a quarter

_Date: 2026-12-06_

Across 16 saved sets of three-way blind judgments (336 judgments, E-036 to E-077), the variance of a condition-minus-plain score splits into requests 0.30, a second answer 0.57 and the judge's order 0.69 per judgment. At the usual size (6 requests × 2 samples × 2 orders) the smallest difference detectable at 80% power is about 1.0 point against plain and 1.4 between two versions; 0.25 between versions would need about 300 requests (experiments/noise/results.md). The large effects in this project stand; "level with plain" means within about a point; E-068's 0.25 bar was unreachable.
Confidence: medium (components estimated from small sets and pooled; rough to a factor of about two).

## [E-080] Finding: a check the reader can do earns the trust that "I ran it" did not

_Date: 2026-12-06_

On E-051's eight Code Review questions, the coding brain told to include one case the reader can check by hand (an input, the expected output, and why) and never to say code was run put asserts or an expected output in all eight answers. The Sonnet judge, which had doubted the brain's runs in 4 of 16 judgments both when they were claimed (E-051) and when they were shown (E-069), doubted none, and credited the checks in 6 ("its asserts and walk-through are concrete", "a runnable check"). Scores moved within the 1.1 points this design can detect (experiments/public-briefs/results-e080.md).
Confidence: medium (eight questions, one judge model, counts read by the card author).

## [E-081] Finding: the deferred and failure sections read better to this reader as short paragraphs

_Date: 2026-12-06_

The user rated, side by side and blind, the two first-release designs they preferred in E-073 against the same text with only two sections rewritten as short paragraphs: what is deferred, and the decisions grouped by the failure each prevents (what is at stake, what goes wrong without the decision, then the decisions; every decision's terms checked present by script). For following why each decision is there, the rewrite scored 9 and 9 against 6 and 6; for reading without going back, 9 against 6 and 9 against 9; overall tied at 10. The user would hand over the rewrite for both: "not as a bullet point, but actual explanations and talking points"; "more content written properly as paragraphs". The two sections grew by 71% and 62% (experiments/story-judge/results.md).
Confidence: medium (one reader, two designs; form and length changed together; the reader asked for the change and could tell the versions apart).

## [R-194] Finding: on memory and CPU, Claude's recall is mostly right; the sources add numbers, caveats and fixes it lacks

_Date: 2026-12-29_

Before reading, Claude wrote 17 claims about memory and CPU in large data jobs (experiments/memory-recall/memory.md). Against 18 free sources (Gregg, Drepper, Slotin, Raymond, McSherry et al., Facebook's memcache paper; Linux, Go, PostgreSQL, Spark, DuckDB and Python docs), 12 were supported, 4 partly, 1 not checkable and none wrong. What recall lacked were specifics and caveats: Gregg's IPC split of 1.0 is a rule of thumb he made up and says to calibrate; a structure of arrays loses badly when every field is read (Slotin); power-of-two array sizes shrink the cache (binary search 360 ns against 300 ns at 2^20 + 123); Go's memory limit wants 5-10% headroom and should not be set near an existing limit; PostgreSQL hash operations get twice work_mem by default; the kernel's false-sharing fixes include read-before-write and per-CPU counters. Nine cards in memory-brain/, 58 quotes checked.
Confidence: medium (17 claims by the card author, scored by the card author against the sources; no test of answers yet).

## [R-195] Finding: on GPU memory, recall is also mostly right; the sources add counts that disagree and caveats recall lacked

_Date: 2026-12-29_

Before reading, Claude wrote 16 claims on GPU memory in training and serving (experiments/memory-recall/gpu.md). Against ten papers (ZeRO, ZeRO-Offload, FSDP, Chen et al., Korthikanti et al., FlashAttention, Micikevicius et al., LLM.int8(), QLoRA, GQA) and PyTorch, Hugging Face and NVIDIA docs, 13 were supported, 3 partly and none wrong. The sources add: two counts of model-state memory with Adam (16 bytes per parameter in ZeRO, 18 in Hugging Face's anatomy, which keeps fp32 gradients); most bf16-pretrained models overflow when fine-tuned in fp16; LLM.int8() is slower than fp16 below 6.7B parameters; ZeRO-Offload moves gradients as well as optimizer states; FSDP's hybrid sharding; selective recomputation's overhead of 2% against 36% at 530B; PyTorch's allocator setting renamed to PYTORCH_ALLOC_CONF. Eight gpumem.* cards; 53 new quotes, all found.
Confidence: medium (16 claims by the card author, scored by the card author; no test of answers yet).

## [R-196] Finding: on agent memory, recall holds as well as on hardware memory, with one wrong comparison

_Date: 2026-12-29_

Before reading, Claude wrote 16 claims on agent memory (experiments/memory-recall/agent.md). Against nine papers (Lost in the Middle, CoALA, MemGPT, Generative Agents, Mem0, LongMemEval, LoCoMo, Reflexion, Voyager), Chroma's context-rot report, two Anthropic engineering posts and three product docs, 13 were supported, 2 partly and 1 not checkable. One part was wrong: Mem0 does not beat full context on accuracy (the paper says full context keeps a slight edge; Mem0's gains are 91% lower p95 latency and over 90% fewer tokens, and its 26% gain is over OpenAI's memory). Recall was no weaker on these 2023-2025 sources than on CPU and GPU memory (12 of 17 and 13 of 16). What the sources add: more retrieved documents barely help (50 against 20: about 1.5%); writing procedural memory is the riskiest kind; storing per exchange beats per session, and timestamps help temporal questions by 6.8-11.3%; the memory tool's path-traversal, size and expiry safeguards; tool-result clearing invalidates the prompt cache. Eight agentmem.* cards; 46 new quotes, all found.
Confidence: medium (16 claims by the card author, scored by the card author; no test of answers yet).

## [R-197] Finding: on SIMD, branches and compiler output, recall is the most accurate of the four memory batches

_Date: 2026-12-29_

Before reading, Claude wrote 16 claims on vectorisation, branches, dependency chains, benchmarking and compiler hints (experiments/memory-recall/lowlevel.md). Against Slotin's Algorithms for Modern Hardware, the LLVM and GCC manuals and Agner Fog's optimisation manual, 14 were supported, 2 partly and none wrong. What the sources add: a branch beats branchless code once it is predictable more than about 75% of the time, and likeliness hints are often lost before the compiler chooses a conditional move; an unsorted 1,000-element benchmark lets the predictor memorise the pattern; an instruction with latency x and throughput y needs x·y accumulators; LLVM vectorises float sums only with the -fassociative-math -fno-signed-zeros -fno-trapping-math subset; GCC's -O2 now vectorises with a very-cheap cost model; renaming a binary can change its speed through stack alignment. Across the four batches, 53 of 65 claims were supported, 10 partly, 1 contained an error (Mem0 against full context) and 1 could not be checked. Seven lowlevel.* cards; 41 new quotes, all found.
Confidence: medium (16 claims by the card author, scored by the card author; no test of answers yet).

## [E-082] Finding: the memory brain's specifics reach answers, but plain Opus already has most of them

_Date: 2026-12-29_

Eight memory problems (CPU and RAM, GPU, agent memory, low-level code), answered once each by Opus 5.5 with and without the memory brain, graded by the card author against four specifics and one planted error per question fixed in advance. With the brain: 32 of 32 specifics; plain: 28 of 32 (better on 4, tied on 4, worse on none); neither arm made any planted error, including the Mem0 comparison recall had got wrong in R-196 (the brain answer stated it correctly). The brain cost about 2.3 times as much per answer ($0.11–0.19 against $0.04–0.09) and wrote about 13% more. The pre-registered bar (+1.0 per question, better on 5 of 8) was not met: a ceiling effect (experiments/memory-test/results.md).
Confidence: medium-low (one answer per arm; questions, key and grading by the card author; blinding broken by the brain's sources line; one key specific written backwards, scored symmetrically).

## [E-084] Finding: runnable examples did not change Claude's code beyond what the cards already did

_Date: 2026-12-29_

On four new-code tasks (currency conversion, tests for a function with collaborators, a CSV/JSON export, a welcome email with its test), two samples each, Opus 5.5 plain wrote 20 instances of the habits the coding cards warn about (counted by script), with the coding brain 11, and with the brain plus its runnable examples 7. The 11-to-7 gap was all one task, where both brain arms made the same split into one function per format and differed only in whether the dispatcher repeated the two flags or took **options; without that task both total 3. The brain's own effect was almost all call-asserting mocks (10 in plain tests, 0 with the brain), which repeats E-070. Examples cost about a quarter more per answer (experiments/example-test/results.md).
Confidence: medium-low (four tasks, two samples, one model; surface-form detectors, one of which mistook a signature for a design).

## [R-198] Finding: Claude's recall of the standard writing guides is near-exact; the sources add their disagreements and limits

_Date: 2026-12-31_

Before reading, Claude wrote 20 claims on seven open writing sources (experiments/writing-recall/batch1.md). Against Gopen and Swan (1990), Olah and Carter's "Research Debt", the US plain-language guidelines (digital.gov and the GSA's archive of the 2011 guidelines), Google's Technical Writing One, Diátaxis, Orwell's essay and Mensh and Kording (2017), 19 were supported and 1 partly (the name of one Diátaxis axis); none was wrong, the best result of any batch so far. What the sources added was not facts but the places they disagree or limit themselves:
- Gopen and Swan defend the passive when it keeps the paragraph's subject first ("Pollen is dispersed by bees" in a paragraph about pollen) and call their principles not rules; Orwell, Google and the plain-language guide say prefer active.
- Mensh and Kording say avoid acronyms; Google says define them when they are much shorter and used many times.
- Mensh and Kording offer context-content-conclusion for a patient reader and name content-first as the choice for an impatient one; the plain-language archive says use definitions rarely and rewrite instead.
- The current digital.gov guide has dropped "must, not shall" and "address the reader as you", which survive only in the archive.

14 cards in writing-brain/cards/writing.md, 83 quotes all found (verified.tsv). Each card marks whether code could check its rule; six could, at least roughly (subject-verb distance, hidden verbs and noun strings, passives, long sentences and inline lists, acronyms before definition, stock phrases).
Confidence: medium (20 claims by the card author, scored by the card author; no test of what the cards change in Claude's writing).

## [R-199] Finding: classic papers and math books make moves the writing guides do not name; famous sentences are recalled word for word, but not their emphasis

_Date: 2026-12-31_

Seven texts known for describing hard problems simply were read where each introduces its problem: Darwin (1859), Einstein (1905, 1923 translation), Shannon (1948), Feynman (1959), Knuth, Larrabee and Roberts's Mathematical Writing (1987, with Halmos's guest lecture), Axler's Linear Algebra Done Right (4th ed.) and Olah et al.'s "Zoom In" (2020). They share moves the guide cards (R-198) only touch: the problem stated in one plain sentence before any formalism; one concrete case that shows the problem (a magnet and a conductor, an encyclopaedia on a pin); what is deliberately set aside, said aloud (Shannon on meaning, Einstein on the ether); the question and requirements before a definition, with the derivation's status admitted ("in no way necessary"); arithmetic the reader can check; the proof route chosen because it shows why (Axler's determinant-free eigenvalues); words carrying the symbols (Knuth, Halmos); and claims stated strongly enough to be wrong, beside a precedent that was ("Zoom In" and Schwann). Eight cards, writing-brain/cards/explaining.md; 118 quotes across the brain, all exact character for character.
- Recall (experiments/writing-recall/batch2.md): 11 supported, 1 partly, 0 wrong, 4 not checkable. All nine sentences recalled word for word that could be checked had every word right; two lost italics present in the original and one had the wrong quote marks.
- Turing (1950) and Watson and Crick (1953) are missing: Oxford University Press returned 403 and Nature served a landing page; a mirror was not used. Nature's own landing page quotes Watson and Crick's most famous sentence with a "that" not in the recalled version; which is right needs the printed paper.
- Copies matter: Shannon is the 1998 re-typeset reprint, Feynman a scan whose OCR misreads letters ("tcll mc about clectric motors"), so its quotes were transcribed from the page images.
Confidence: medium (passages chosen and read by the card author; whether these cards change what Claude writes is untested).

## [E-086] Finding: of five surface checks for writing faults, two separate the sources' bad examples from the exemplars, one only as a note, and two not at all

_Date: 2026-12-31_

Five checks were built (writing-brain/check.py) and scored by a rule frozen before any run, on 17 examples the sources themselves label as bad (the US plain-language guide's "Instead of" and "Don't say" examples; Orwell's five specimens and his "modern English" Ecclesiastes) and on 24 good texts (the reference passages and the King James verse, 3,751 words).
- Hidden verbs and noun strings: 5 of 5 labelled examples flagged, 2.67 flags per 1,000 words on the good texts: kept as a warning, but most of those 10 good-text flags are not faults ("given moment", "finite-dimensional nonzero complex vector space").
- Acronyms before they are spelled out: no labelled examples; 1 flag on the good texts (HTTPS): warning.
- Long sentences and semicolon chains: 3 of 3, but 4.27 per 1,000 words on the good texts, from Darwin, Einstein, Feynman and the King James verse: note only. Length is not the fault.
- Passives: 3 of 3, but 12.8 per 1,000 words on the good texts against 11.6 on the bad: dropped. The exemplars use the passive more than the bad examples do, which is Gopen and Swan's point.
- Orwell's stock phrases and pretentious words: 2 of 6, and one of the two was "Basic" as in Basic English: dropped. His lists catch his parody (Objective, phenomena, exhibits, element) but none of his real specimens, whose staleness is in imagery.
The guide's own corrected versions raise no flag from any check. Subject-verb distance needs a parser and was not built.
Confidence: medium (17 labelled examples, chosen from the sources, not sampled; one good set; the noun-string rule has no part-of-speech information).

## [R-200] Finding: Turing and Watson and Crick confirm the recall word for word, and Nature's own page misquotes Watson and Crick

_Date: 2026-12-31_

The user supplied both papers (publishers had refused automated requests): Turing's as a retyped Word file with visible typing errors ("apart front the", 10⁹ printed as "109"), Watson and Crick's as a scan of Nature 171, pp. 737-738, read from the page images at 100 and 250 dpi. The four claims frozen before reading (X8-X11) are all supported, so the exemplar recall stands at 15 supported, 1 partly, 0 wrong. The page reads "It has not escaped our notice that the specific pairing we have postulated immediately suggests a possible copying mechanism for the genetic material", as recalled; Nature's landing page quotes it as "the specific pairing that we have postulated". Turing's move (replace a question that turns on undefined words with one that can be tested, then make a dated numerical prediction about it) was not held by any card: new card explain.replace-a-vague-question. Watson and Crick's restraint ("We wish to suggest", "must be regarded as unproved", the copying mechanism in one sentence) and Turing's "Provided it is made clear which are proved facts and which are conjectures, no harm can result" join explain.claims-that-could-be-wrong. 127 quotes in the brain, all exact; 28 passages (4 new, kept local); check.py's levels unchanged on the larger good set (passives rose to 14.9 per 1,000 words on the good texts).
Confidence: high for the Watson and Crick wording (read from the printed page); medium for Turing's (a retyped copy).

## [E-087] Finding: the user preferred explanations written without the writing brain in 7 of 8 blind pairs

_Date: 2026-12-31_

Opus 5.5 explained the eight most upvoted "intuition" questions on Mathematics and Cross Validated (determinant, Gamma function, duality, inverse limit, PCA, likelihood against probability, beta distribution, bootstrapping) once plainly and once after reading the writing brain's cards and running check.py, about 300 words each. The user, reading as a learner, judged the pairs blind (side by side, seeded order): plain preferred 7, brain 0, equal 1 (plain won all 7 decided pairs; sign test p = 0.008). By the frozen rule the brain hurts this reader as used. Read after unblinding, not measured: the brain's versions more often open on an abstract statement of the question, the plain ones on a picture; check.py flagged the plain versions more (19 against 11), so its flags do not track this reader's preference. The user's own criterion, given while reading, was narrative: why it matters and what is unknown first, a middle, a twist, an end (T-054). $2.92.
Confidence: medium (one reader, eight topics in two fields, one sample per arm; arm B differs in several ways at once, so the part that hurt is not identified).

## [E-088] Finding: one story instruction won all eight blind pairs for the user

_Date: 2027-01-01_

On E-087's eight topics, Opus 5.5 with no tools wrote each explanation plainly (E-087's prompt, fresh calls) and with one added instruction to tell it as a short story (why it matters and what is unknown first, the clues, the turn, an end that says what is settled and what is not, and few symbols and worked numbers). Judging blind on the same side-by-side page, the user preferred the story version in 8 of 8 (p = 0.004), and said "I like the ones more with stories in it". The instruction halved symbols and variables (2.6 against 5.2 per 100 words) but left worked numbers where they were (5.3 against 5.1). Against E-087, where the writing brain lost 0 to 7, one sentence of instruction did what 23 cards did not, for this reader. $0.90.
Confidence: medium (one reader who asked for the style and could see which answers were stories; eight topics; one sample per arm).

## [E-089] Finding: replayed over 221 commits, one content check catches the two content slips and three unnoticed stale counts, and cannot catch forgotten work

_Date: 2027-01-01_

tools/check.py's content checks, replayed on every commit that touched a SKILL.md, cards, the README or a lookup.py, would have stopped R-197's 8c0b9cc (the memory brain's SKILL.md still said 25 cards of 32) and R-199's 2186c42 (seven sources cited with no link), as predicted before the replay, and passed E-078's d8ad20b (records missing from a commit contradict nothing a check reads). They also found stale card counts nobody noticed: crafter/SKILL.md for about 150 commits, coding-styles-brain/SKILL.md for 48, and "Three brains" for 5 commits after a fourth was added. All 42 description flags come from before the 1,400-character limit existed; none after. So the hook guards consistency, chaining guards completeness, and hand-kept counts need a fixer (`--fix`), not vigilance. Results: experiments/check-replay/results.md.
Confidence: high (the replay is exhaustive over the relevant commits; the classification of each flag is the author's).

## [R-201] Finding: a source-graded belief atlas of the engineering canon is open on a quick check; the nearest work is a book-based multiple-choice benchmark and a passage-graded one on industrial devices

_Date: 2027-01-02_

Claim C v1 (T-055): no published paper asks models, without the source in context, what
practitioner software sources say and grades each answer against a checked passage from
that source, per item. A quick scoop check (20 logged queries over arXiv, OpenAlex and the
ACL Anthology, plus forward citations) judged 8 candidates; none meets all four slots.

- Nearest by subject: SAKE (arXiv 2606.29520): 2154 multiple-choice questions in eight
  categories drawn from Software Architecture in Practice and the Gang of Four book, but
  each written by an expert from their own knowledge and peer reviewed, not tied to a
  passage; scored right or wrong by category.
- Nearest by method: OTKnow (2612.15217): 486 questions, each with a supporting passage from
  vendor and regulatory documentation for relays, PLCs, nuclear instrumentation and drones;
  eleven models from small open-weight to frontier; closed-book accuracy of the best models
  44-57% in three domains and 85% for PLCs, 86-97% with the passage given. Its subject is
  device facts, not software practice: a boundary call left with the user.
- Also overlapping: CAKE (2604.05755, cloud architecture; questions generated by a model
  from a template, free answers scored by a rubric judge); a Scrum certification study
  (2607.00048, 993 exam-style questions, closed-book against the Scrum Guide given);
  CyberMetric (2402.07688, questions generated from NIST standards, RFCs and books, then
  validated by people; multiple choice).
- What none of them has: items tied to a checked passage with its page in practitioner
  books; free answers graded supported, partly or wrong; the model's beliefs written down
  before any source is read.
- OTKnow's closed-book against passage-given contrast is the design to copy, and it is the
  context arm of T-056.
- Not reached: people and lab sweeps, OpenReview, Google Scholar, blogs. Before anything is
  published, the full passes run.

Files: ~/code/scooping/checks/belief-atlas/.
Confidence: medium (quick check)
