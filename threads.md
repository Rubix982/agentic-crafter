# Threads

### T-001 · Does architecture knowledge drop out when a discussion follows the user's framing?

**Status:** answered
**Parent:** — (from the closed 2026-11-27 card)
**Opened:** 2026-11-27
**Question:** The cue test asked for a full design and found plain answers
already strong. The original complaint was about discussions, where the user
opens with a framing ("I'm thinking Next.js and Supabase — how should I set up
the tables?") and the model answers at that level. Do critical rubric items go
missing there, and does a question-list skill bring them back? Reuses the same
briefs and frozen rubrics.
**Answer:** Partly (pilot, reply 1 only): build-or-buy drops out of framed openings (0/8 vs 4/4), other critical items mostly survive; the ledger skill did not help. Findings [E-012].

### T-002 · Does a design question list crowd out "should you build this at all?"

**Status:** answered
**Parent:** T-001
**Opened:** 2026-11-27
**Question:** Fleet build-vs-buy credit fell 1.0 → 0.75 → 0.5 across
conditions and food-bank card answers leaned toward a custom build (n=2 each).
The list does ask "Which part of the business is the reason to build custom
software at all?" (corrected 2026-11-27; an earlier version of this entry said
it had no such question). Noise, or does one build-or-buy question get crowded
out by 34 how-to-design questions?
**Answer:** No. All 30 test-1 answers raised it (earlier with cues); credit fell on 2 of 5 items as heading-without-analysis; the real loss is from framing (T-001). Findings [E-013].

### T-003 · Would a rubric not written by the model change the picture?

**Status:** dropped
**Parent:** —
**Opened:** 2026-11-27
**Question:** Rubrics were written by the same model family that answered, so
plain answers may be matching what the model already thinks of. A rubric from
you, or from a book's worked case study, could contain items the model never
raises unprompted.
**Dropped 2027-01-01:** the user sees no value in it; the book's rubric had already found no hidden weak spot, and later tests judged answers by other means (frozen specifics, counted habits, the user's own blind reading). **Answer:** Book version (Xu ch. 10, notify only): no hidden weak spot found; plain covered 0.75, so no branch selected (findings [E-014]). **Resume:** user writes 8–10 points a senior architect should raise for the clinic brief, before reading any answer; score the existing 6 test-1 answers and 4 framed replies against them.

### T-004 · Would engineers use a book-sourced write-up of open design questions?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-11-27
**Question:** T-001's last turn asks for a write-up of what was decided, what is
open, and what the user waved off, each pointing at verified book pages. The
first test suggests the model doesn't need the books to raise these points;
engineers reading the write-up might still want them. Only people can answer
this: show a few write-ups to 2–3 engineers and ask what they would act on.
**Answer:** Half: citations are faithful (120/120 match the index; findings [E-015]). **Resume:** send engineer/workspace/handout/handout.md to 2–3 engineers; tally which entries they would act on and which sources they would open.
**Answer (2026-12-29):** Yes, by the user's judgment as an engineer: engineers would use the write-up. No tally with other engineers was run; the citations' faithfulness (120/120, [E-015]) is the measured part.

### T-005 · Does one targeted rule bring build-or-buy back into framed openings?

**Status:** answered
**Parent:** T-001
**Opened:** 2026-11-27
**Question:** The 35-question ledger did not make first replies ask whether a
product already does the job (0/8). Would a single rule do it: "when someone
brings a chosen stack for a new project, name the off-the-shelf option once,
with a rough cost, before building"? Cheap to test: reply 1 only, the same
three briefs (clinic, fleet, food bank), and no multi-turn runs needed.
**Answer:** Yes, [E-075] and [E-078]: the one-sentence rule made 5 of 5 first replies name an existing product with a price before building (plain 0 of 2), and the system-design brain, which ships it as step 2, did so in 3 of 3, adding when building still makes sense for this user, at three to five times the cost.

### T-006 · Other "brains": coding practices, functional programming

**Status:** active
**Parent:** —
**Opened:** 2026-11-27
**Question:** The user wants several reference brains attached, not only
system design. Once the system-design lookup test (E-016) shows whether
consulting the books live changes decisions, does the same method work for
code-level books (Refactoring, Clean Code, FP texts)?
**Answer:** Partly, [E-029]: recall of SICP, Clean Code and Refactoring is 94% accurate, so the method works best as a small brain centred on where the schools disagree. First six cards built in [R-036].

### T-007 · How do you canary a path that acts on the outside world (payments, emails)?

**Status:** answered
**Parent:** R-004
**Opened:** 2026-11-27
**Question:** SRE Workbook p. 351 warns that synthetic load on a billing
system can charge real cards, and teeing interferes in stateful systems. For
the wallet ([E-016]), what does a canary of the transfer path look like: real
users on a small slice, shadow-mode ledger writes, or something else? Other
books (Release It!, BSRS) may answer this.
**Answer:** [R-193]: the books name the danger (SRE Workbook p. 351) and flags (p. 338) but give no recipe. From GitHub, Stripe and Hodgson: run old and new side by side and return only the old result where the new code can compute without acting; dual write, compare reads, then move writes for money data; flags on for internal users, then a consistent ~1% cohort, with an off switch that needs no release. [inferred]: where the new code's work is the charge or send itself, compare what it would send instead of sending; rollback is compensation. Card sre.canary-side-effects.

### T-008 · Prompts and model settings as configuration

**Status:** answered
**Parent:** R-005
**Opened:** 2026-11-27
**Question:** SRE ch. 14 says config should be compiled to plain data,
validated for meaning at commit, owned, versioned, and pushed gradually with
rollback. For an LLM feature ([E-016] B14), what does "semantic validation"
of a prompt change mean? Is it running the evaluation set on commit, and is
a prompt change canaried like a binary (ch. 16)?
**Answer:** Keep prompts, tools and agent settings in source control and release them through the pipeline like a microservice (azai.agents-as-code, Azure baseline chat architecture, 2026); pin model versions and test new ones in a shadow pipeline with evals on every change (applied.pin-models, applied.eval-from-day-one); roll out with canaries (sre.canary-*). Answered 2026-11-28 by R-026 and R-028.

### T-009 · Do earlier cards cite a page one off from where the quote sits?

**Status:** answered
**Parent:** R-018
**Opened:** 2026-11-27
**Question:** verify.py accepts a quote found on the cited page or the next or
previous one. In R-018 that hid an off-by-one cite (accelerate.change-approval
said p. 104; the quote is on p. 105). How many of the 234 earlier cards cite a
page adjacent to the one holding their quote? An exact-page check per book
text would answer it; `lookup.py page` shows the wrong page for any such card.
**Answer:** One. 244 of 246 quotes are on the cited page, 1 is there but confirmed by eye (pull-quote layout), 1 was a page off and is fixed. See [R-019] in agents/shared/findings.md.

### T-010 · The brain says how to arrange a system, not what to build it with

**Status:** answered
**Parent:** E-017
**Opened:** 2026-11-27
**Question:** In the BuildOps session the user noted the output stayed at the
level of arrangement (modules, events, rules) and named almost no
technologies. Cards are written as questions with tool names stripped, and the
books that do name tools (DDIA, Hunter, SDI) name 2017-era ones. Should the
skill add a stage-dependent technology step, mapping each decision to current
options with a date and a non-book source (vendor docs), and how would it be
kept from going stale?
**Answer:** No technology step (user, 2026-11-27). The model names current tools readily when asked, so that knowledge is not buried; the brain's job is what does not come up unprompted. Skill unchanged.

### T-011 · A fetch command for the web sources

**Status:** answered
**Parent:** T-010
**Opened:** 2026-11-28
**Question:** Should `lookup.py fetch DOC` download a web source from source-urls.tsv into the user's own sources/ folder? Deferred in E-028 because some provider pages have changed since they were cited, so a fresh copy may not contain the quote; verified.tsv says which version was checked.
**Answer:** E-066: yes; `lookup.py fetch DOC` downloads from source-urls.tsv into sources/, then reports for each citing card whether its quote is on today's copy, so a changed page shows up instead of silently replacing the checked one; a short page without the quote (a bot check) is not kept.

### T-012 · What did the `show` bug cost the earlier design sessions?

**Status:** dropped
**Parent:** T-010
**Opened:** 2026-11-28
**Question:** Before E-028, `show` dropped 18% of branch lines (88 cards, mostly web-source cards). Rerunning one E-020 design with the fixed `show` would measure how much the hidden branches changed the result.
**Answer:** Dropped 2026-12-06: the bug was fixed in E-028, every design since uses the fixed `show`, and no decision depends on what it cost before; field 6 of a card came out as 'nothing changes'.

### T-013 · Reword the cards search finds worst

**Status:** answered
**Parent:** T-010
**Opened:** 2026-11-28
**Question:** In E-024, applied.hitl-and-risk never ranked and applied.eval-from-day-one ranked 94th for design points that bear on them. Would rewording their questions in a designer's words bring them into the top 20, without a test written after seeing the answer?
**Answer:** E-065 (findings [E-065]): on unseen questions, no: 13 of 21 before and after rewording 8 cards; on the questions used to write it, 13 → 18 (fitted). The rewording shipped because it did no harm.

### T-014 · Measure code quality as the cost of the next change

**Status:** answered
**Parent:** T-006
**Opened:** 2026-11-28
**Question:** Would a benchmark that gives Claude a small task, then a scripted second requirement, and measures how much of the first solution the change touches (files, lines, tests broken), show whether the coding-styles brain produces code that is cheaper to change than Claude's default? Most code evaluations stop at first-pass correctness.
**Answer:** Parked 2026-12-06 with the pilots' answer: E-031 (pricing) hit a ceiling, and in E-033 (sync, three steps, A/P/B two samples each) every trajectory passed every acceptance test while lines changed (24 to 74 added per step) and old tests broken (10 to 36) overlapped across conditions, so no effect was detected at pilot size. A run that could separate conditions (about 36 trajectories) would cost about $40–50; it needs the user's go-ahead. E-070 found the brain's clearest coding effect in test brittleness, which a re-run could measure with its rewrite method.
**Answer (2026-12-29):** Yes, by the user's use: the user has been using the coding brain and finds it pays off. Not measured: the pilots (E-031, E-033) could not separate conditions, and the decisive run (about $40–50) was not done.

### T-015 · A project style profile and a review pass that applies the cards to a diff

**Status:** answered
**Parent:** T-006
**Opened:** 2026-11-28
**Question:** Would a small per-project file recording the chosen setting on each dial (for example: functional core, parse at the boundary, Result for domain errors, tolerate duplication until a third use), plus a review step that asks each relevant card's question of a diff, make generated code consistent and catch the niche failures (flag arguments, hybrids, scattered checks, wrong abstractions)?
**Answer:** Partly, [E-071] (the review half): on ten diffs with one planted design problem each, plain review found 8 and a card-by-card review pass 10; near the ceiling, so no effect was detected. Plain review's stable miss was approving call-asserting mock tests (as E-070). The style-profile half, [E-076]: a five-line STYLE.md took Claude's code from 2 of 14 to 14 of 14 checks on four tasks; the coding brain now says to follow a project's style file and offers to write one.

### T-016 · Worked before-and-after examples on each card

**Status:** answered
**Parent:** T-006
**Opened:** 2026-11-28
**Question:** Would a short before-and-after code pair on each card, written for this project rather than copied from the books, make the tune lines concrete enough to change what Claude writes?
**Answer:** Parked 2026-12-06 at the card's field 6, unstarted: plain Claude already recognises most of the classic design problems the cards name (E-071: 8 of 10 planted problems found without the brain), and where the cards did change behaviour (test brittleness, E-070: 40 of 53 brittle tests to 1 of 49) they did so without examples. Writing 38 example pairs and testing them (hours and about $5) has no result in hand that predicts a gain. Resume if a task turns up where plain Claude misses a card's point and the card alone does not fix it.
**Reopened 2026-12-29:** the user calls it nice to do; writing the example pairs costs nothing, testing whether they change Claude's code about $5. Not started; waits for the user to pick it.
**Answer (2026-12-29):** Built and tested, [E-083], [E-084]: 28 runnable before-and-after examples, all checks passing, behind `lookup.py example`; shown to Claude on four coding tasks they made no visible difference to its code (7 counted habits against 11, the whole gap one dispatcher's signature), while the brain itself cut plain Claude's 20 to 11. The examples serve human readers.

### T-017 · Claude's unit tests: brittle, shallow, or hard to write for complex code

**Status:** answered
**Parent:** T-014
**Opened:** 2026-11-28
**Question:** The user reports Claude often struggles to write complex unit tests. Can the change-cost benchmark measure test quality (tests that break on a change that keeps behaviour, tests that miss a seeded bug), and would cards from local sources (Growing Object-Oriented Software, Working Effectively with Legacy Code, Clean Code ch. 9, Refactoring ch. 4) or Hughes's QuickCheck work improve it?
**Answer:** [E-033] and [E-070]: not shallow (20 of 20 planted bugs caught with injected collaborators and with a library and clock called directly), but brittle: plain tests assert exact calls on mocks, so 40 of 53 broke when the code passed the same values by keyword; with the coding brain's mocks card, 1 of 49 did.

### T-018 · Stemming and synonyms for search across brains

**Status:** answered
**Parent:** T-013
**Opened:** 2026-12-03
**Question:** Would light stemming ("retry"/"retries", "isolated"/"isolation") and a small synonym list ("customer's data separate" -> tenant isolation) raise search recall on the system-design brain, measured on fresh questions written before the change (the E-034 questions were used for tuning)?
**Answer:** Not on this test (E-038): on 20 fresh questions, baseline, stemming and stemming+synonyms each found 23 of 24 expected cards in the top 20 and 20 of 24 in the top 5. The baseline was near its ceiling, likely because the questions were written by the cards' author; a fairer test is T-024.

### T-019 · Keep acquired companies' cases current

**Status:** answered
**Parent:** T-013
**Opened:** 2026-12-04
**Question:** Cursor's site now reads "Cursor is now Grok Build" (seen 2026-12-04 on cursor.com), and one secondary source says Salesforce completed buying Fin in September 2026; should company.compete-or-avoid and company.pricing be updated once a dated primary source is saved, and how often should cases be re-checked?
**Answer:** R-191 (findings [R-191]): yes, once confirmed by a primary dated source, which both were (Cursor acquired by SpaceX, 14 August 2026, now Grok Build; Fin acquired by Salesforce, 10 September 2026); re-check cases when their card is edited and at least every six months (company SKILL.md Limits).

### T-020 · Revise how the brains are used so cards inform the answer instead of filling it

**Status:** answered
**Parent:** T-013
**Opened:** 2026-12-04
**Question:** E-036 found brain answers judged worse because citations and cases displaced situation-specific advice. Does a revised workflow (answer first from the founder's situation, consult cards silently, add a card's point only where it changes what to do, sources in one closing line, never name the brain) keep the delivery gain and close the quality gap, measured with the frozen judge on the same briefs?
**Answer:** Yes, under this judge and these briefs (E-046, findings [E-046]): 7.92 against plain's 7.96, best in 14 of 24, card-only points 2.17 against 1.00; the old workflow over the same cards stayed 2.38 below plain. Shipped in company-brain/SKILL.md. Not yet tested on fresh briefs or another judge.

### T-021 · Does a judge read post-cutoff cases as unverifiable or invented?

**Status:** answered
**Parent:** T-020
**Opened:** 2026-12-04
**Question:** The blind judge called Relay and Melius (after its June 2026 cutoff) doubtful. Would giving the judge the source links, or quoting the source date, change its scores, and does the same apply to a human reader?
**Answer:** [E-077]: for the Claude judge, yes: with each recent case's publisher, title, date and link shown, doubting judgments fell from 6 of 24 to 0, and the judge used Relay's shutdown as evidence; but given only headlines, it marked a correct $25M figure wrong against a $20M headline in 2 judgments. Scores moved within the noise. A human reader is untested.

### T-022 · Does the system-design brain crowd out answers the same way?

**Status:** answered
**Parent:** T-020
**Opened:** 2026-12-04
**Question:** Its SKILL.md also asks for page-cited points; E-016's 35/41 sourced points were never judged blind against an answer written without it.
**Answer:** Yes, and the E-046 revision reverses it (E-047, findings [E-047]): the earlier workflow scored 6.00 against plain 8.46, below plain in 23 of 24; the revised one 8.58 against 7.62, best in 21 of 24, still citing the books in every answer. Shipped. Brainstorming first was not enough; citations in the body decided the loss.

### T-023 · The system-design brain's description is too long to be read where it matters

**Status:** answered
**Parent:** T-018
**Opened:** 2026-12-04
**Question:** The SKILL.md description is 5,843 characters after the R-058 to R-070 additions, and the skill listing shows only its first few hundred, so the sources named at the end (dependencies, HTTP caching, TLS, GDPR, AI Act, app stores) cannot help a model decide to open the brain. Should the description become a short list of topics, with the source list moved into the body, and does that change how often the brain is opened for those topics?
**Answer:** Yes for the first part: all three descriptions now fit in 1,400 characters with their "Use when" clauses visible (E-037, decisions.md). Whether the brains are opened more often for the new topics is untested; that needs runs.

### T-024 · Does system-design search find the right cards for questions written by someone other than the card author?

**Status:** answered
**Parent:** T-018
**Opened:** 2026-12-04
**Question:** E-038's 20 questions were written by the author of most expected cards, and the current search already found 23 of 24 in the top 20. Using questions written by the user or taken verbatim from real conversations (with expected cards fixed before searching), is recall still near the ceiling, and do stemming or synonyms then help?
**Answer:** E-064 (findings [E-064]): no; on 8 public questions search found 13 of 21 expected cards in the top 20 (author's wording: 23 of 24), and stemming or synonyms made it worse. The worst-found cards are T-013's targets.

### T-025 · Is Claude's recall of a source weaker on attributions, exact terms and figures than on its general rules?

**Status:** answered
**Parent:** none (root; arises from the frozen recall tests run before every card since R-058)
**Opened:** 2026-12-05
**Question:** In the frozen recall tests of R-111 to R-134, the general rules came back correct almost every time, while the misses clustered in who said what (the "lead bullets" line is Bill Turpin's, not Horowitz's; four-year vesting is not in Zero to One), the source's own terms (Kaufman's "Next Best Alternative", not BATNA; setup-structure-discussion, not positions and interests) and specific figures (three-decimal currencies; 16,000 zone states only on 32-bit). If each recall claim were tagged rule / attribution / term / figure before scoring, would the attribution, term and figure classes score clearly lower, and should cards then quote attributions and figures from the page rather than restating them?
**Answer:** E-063 (findings [E-063]): no clustering by a mechanical measure (93.5% vs 93.3% fully supported), but the tagger misses unquoted terms and only 30% of claims were mappable; to answer properly, record every claim's outcome by ID and tag claims blind.


### T-026 · Does the coding-styles brain's workflow crowd out code the same way?

**Status:** answered
**Parent:** T-022
**Opened:** 2026-12-05
**Question:** Both prose brains lost to plain answers when citations filled the body and won or tied when the answer came first (E-046, E-047); the coding-styles brain's output is code plus schools and tune lines, and E-030 to E-033 measured only change cost at a ceiling, so would a blind judge of code reviews or refactors find the same pattern?
**Answer:** Yes (E-050, findings [E-050]): 6.54 against plain 8.62, below in 23 of 24. The revised workflow brought it level (7.71 against 8.04), not ahead; shipped.

### T-027 · Do the revised workflows hold on briefs and judges the card author did not write?

**Status:** answered
**Parent:** T-020
**Opened:** 2026-12-05
**Question:** E-046 and E-047 used the card author's briefs and one Claude judge; briefs written by the user or taken from a public set, and a second judge (another model family or a person), would show whether the revised workflows' gains are this judge's taste.
**Answer:** E-051 (findings [E-051], experiments/public-briefs/results.md): on 24 public questions, held in 5 of 6 brain-and-judge cells (mean +0.04 against plain, level); coding under Sonnet −0.75. Both judges were Claude models; the other-family or human judge is T-029.

### T-028 · Should a refactoring answer keep behaviour and flag bugs separately?

**Status:** answered
**Parent:** T-026
**Opened:** 2026-12-05
**Question:** In E-050 the revised coding answers lost all four judgments on a "make it more functional" request because they also changed signature, return type and money type, while plain answers kept behaviour and flagged the bugs as separate changes; would a workflow line "when refactoring, keep behaviour unless asked; list bugs as separate changes" close the rest of the gap?
**Answer:** Partly, [E-068]: the line made both refactoring answers keep behaviour and won that request (+0.75, from −2.75); the other five fell to −0.30, inside the noise, so it did not ship under the frozen rule.
**Shipped 2026-12-29 by the user:** the line is now step 2 of the coding brain's Workflow; its cost on other requests stays unmeasured (E-079).

### T-029 · Does a judge outside the Claude family, or a person, rank brain answers as the Claude judges did?

**Status:** answered
**Parent:** T-027
**Opened:** 2026-12-05
**Question:** E-051's two judges are Claude models, as is the answering model; another family's model (needs an account and key) or a person's ratings (needs the user's time) would show whether "level with plain" is a Claude judge's taste. Needs the user.
**Answer:** For a person, on the round trip (E-067, findings [E-067]): only partly; the user, judging blind, agreed on one company and preferred both plain designs on the other (2 of 4), citing readability. A judge from another model family is still untested (T-038).

### T-030 · Should a coding brain session run the code, and say so?

**Status:** answered
**Parent:** T-027
**Opened:** 2026-12-05
**Question:** In E-051 brain sessions could run python3, and 5 of 8 coding answers said they ran or checked the code (plain 1 of 8); Sonnet doubted the claim in 3 losing judgments while Opus scored the same answers above plain. Whether showing the run's output helps, or the bare claim hurts, is untested.
**Answer:** [E-069]: showing the run made claims checkable (7 of 7 shown) but did not lower Sonnet's doubt (4 of 16, as before); it raised refused commands from 8 to 32 and cost 50% more; not shipped.

### T-031 · How much of a funded company's architecture can be inferred from its public pages?

**Status:** answered
**Parent:** T-027
**Opened:** 2026-12-05
**Question:** The user asked for diagrams of what VC-funded companies probably run, worked backwards from public pages; scored against companies' own post-cutoff architecture write-ups, does inference beat a generic template, and does the system-design brain help (E-052)?
**Answer:** E-055 (findings [E-055]): for technologies, little; pages 0.31 of the posted stack against a generic template's 0.48 and the name alone 0.43; the brain +0.025. Write-ups were too rare to score flows (E-052, E-053). The user then moved the question to services and business value (T-032).

### T-032 · From a funded company's public pages, what services does it sell, what is its edge, and what would we need to build to offer them?

**Status:** answered
**Parent:** T-031
**Opened:** 2026-12-05
**Question:** The user (2026-12-05): not technologies but business value, USP and the features companies sell, and the high-level capabilities we would need to develop to offer them; how to make that checkable is open.
**Answer:** E-056 (findings [E-056]): ten analyses written (local, experiments/reverse-arch/runs/business/); maps from marketing pages covered 0.72 of the companies' own docs sections, missing admin features and side products; add the docs to plan a full build.

### T-033 · What system would one define and build for each company's capabilities, using the system-design and coding brains?

**Status:** answered
**Parent:** T-032
**Opened:** 2026-12-05
**Question:** The user (2026-12-05): from the capability maps, break down the system to define and build, using both brains' cards; pilot on one company first (E-057).
**Answer:** All ten companies have a system definition (E-057 pilot, E-058 nine paid sessions; local, experiments/reverse-arch/runs/system/). The cards changed 2 to 4 decisions and added 7 to 28 points per company; every spot-checked change was supported by its card.

### T-034 · Should the company brain shape the business-level analyses?

**Status:** answered
**Parent:** T-032
**Opened:** 2026-12-05
**Question:** None of the company brain's 53 cards (compete or avoid, what not to build, pricing, distribution, first customers) were consulted in E-056's ten analyses or E-057/E-058's system definitions; the "entrant view" sections are the author's unaided judgment.
**Answer:** Yes: in the round trip the company brain decides what to build, buy, do by hand or drop (E-059), and that pass is where the round trip's blind-test edge came from (E-060).

### T-035 · Did the system definitions skip the brains' restraint steps?

**Status:** answered
**Parent:** T-033
**Opened:** 2026-12-05
**Question:** The nine sessions added 7 to 28 points each and wrote 4,000 to 7,100 words, but cited "skip when" or "not needed yet" once in total, never re-read a source page for a changed decision, and named a disagreement between sources at most once each (workflow steps 5 to 7); whether a stage-sized cut (first slice for a small team) would keep the changes and drop the maximalism is untested.
**Answer:** Partly: the round trip's backward pass applies the skip-when lines and cut one first release from 16 modules to 4 (E-059); first releases written that way beat a plain cut blind (E-060).

### T-036 · Does a forward and backward pass through the three brains make each part's output usable by the next?

**Status:** answered
**Parent:** T-033
**Opened:** 2026-12-05
**Question:** The user's proposal: forward system design → coding → company, backward company → coding → system design, so information reaches each part in terms it can use; pilot on one company (E-059).
**Answer:** E-060 (findings [E-060]): in a blind test on two companies the round trip beat a plain first-release cut in 8 of 8 judgments (+1.06); shipped in crafter/SKILL.md. E-061: also beat a plain session told the judges' criteria, 8 of 8 (+1.00). E-062: all ten companies now have a round-trip first release (local).

### T-037 · Which missing cards did the round trip expose?

**Status:** answered
**Parent:** T-036
**Opened:** 2026-12-05
**Question:** E-059's gaps log: Stripe Connect platform liability and fees; US telemarketing and recording-consent law (TCPA); businesses that fund their customers' costs; revenue leakage when customers close deals off the platform. Each is a candidate card.
**Answer:** R-190 (findings [R-190]): four cards written, every quote checked; recall fully supported on 15 of 20 checkable claims.

### T-038 · Does a judge from another model family agree with the Claude judges?

**Status:** dropped
**Parent:** T-029
**Opened:** 2026-12-06
**Question:** E-067 used a person; no model outside the Claude family has judged any of the blind comparisons. Needs the user's account and key with another provider.
**Answer:** Parked 2026-12-06 by the user: no money to OpenAI or Google. Resume if a free route without data reuse turns up (an open-weights model run locally would answer the same question: does a judge outside the Claude family track the user's ratings better than Claude judges, which agreed 8 of 16 with and without a readability clause, E-074).
**Dropped 2026-12-29 by the user:** not needed.

### T-039 · Do the Claude judges' criteria reward what readers don't value?

**Status:** answered
**Parent:** T-029
**Opened:** 2026-12-06
**Question:** In E-067 the person chose the most readable design and marked down the one that started with "the hardest things first", the behaviour a judging criterion asked for; would adding readability to the judges' criteria, or judging by a person's criteria, change the earlier blind results?
**Answer:** [E-074]: not by changing the criteria: told to weigh readability, Opus and Sonnet still picked the round trip 8 of 8 times where the user preferred the easier-to-read designs; agreement with the user stayed 8 of 16. A person stays the check for readability.

### T-040 · A diagrams brain: exceptional expertise at clear qualitative diagrams

**Status:** answered
**Parent:** T-039
**Opened:** 2026-12-06
**Question:** The user (2026-12-06): the brains' diagrams need work; a part of the brain with expertise at better qualitative diagrams (what to draw, at what level, what to leave out, how to lead the eye) would be useful. First batch R-192; a new diagrams-brain registered in crafter.
**Answer:** [E-072], [E-073]: the software-diagrams skill (templates, check.py, render.mjs) drew diagrams the user rated 10 and 10 against 5 and 6 for the originals of the same two designs, blind; the user's notes: the old ones showed internals before what the product is for.

### T-041 · Should brain outputs open gently, with a hook, before the detail?

**Status:** answered
**Parent:** T-039
**Opened:** 2026-12-06
**Question:** The user found the designs "dive in too fast", a volley of points before the reader knows what the product is. Would an opening rule (what this is and for whom, the one idea everything hangs on, then detail in the order a reader asks) make designs easier to read, judged by the user blind?
**Answer:** [E-073]: yes for this reader: a plain opening of about 100 words scored 8 and 10 against 5 and 5 for ease of following on the same text; the rule is now in the system-design brain's Output, the company brain's Workflow and crafter's round trip.

### T-042 · Can the coding judge see a quarter-point change at all?

**Status:** answered
**Parent:** T-028
**Opened:** 2026-12-06
**Question:** With two samples of six requests, the standard error of a five-request mean is about 0.4 points, so E-068's −0.25 bar could not be told from zero; should future bars be set from the measured noise, and is there a cheaper design (judging C and D side by side, more samples on fewer requests) that can see a quarter point?
**Answer:** No, [E-079]: from 336 saved judgments, 6 requests × 2 samples × 2 orders can see about 1.0 point against plain and 1.4 between two versions; a quarter point between versions would need about 300 requests. Bars now come from noise.py; smaller effects are measured by counts, which separated conditions this session where scores could not.

### T-043 · How can an answer make a check believable to a judge who cannot run it?

**Status:** answered
**Parent:** T-030
**Opened:** 2026-12-06
**Question:** In E-069 Sonnet doubted shown run output as often as bare claims, while Opus checked one result by hand; would giving the reader a check they can do themselves (a small worked case, an assert with its expected value, a hand trace) earn the credit that "I ran it" does not?
**Answer:** Yes, [E-080]: asked for one case the reader can check by hand (asserts with their values, or an expected output) and no run claims, the coding brain complied in 8 of 8, and Sonnet doubted none of the answers (claimed or shown runs: 4 of 16) and credited the checks in 6. Shipped as step 7 of the coding brain.

### T-044 · Should the body of a design read like a story, not a list?

**Status:** answered
**Parent:** T-041
**Opened:** 2026-12-06
**Question:** In E-073 the user found the deferred and failure-prevention sections ("losing capital", "trust") valuable but "written so succinctly, they don't read like a story" and "mentally taxing"; would rewriting those sections as short chains (the situation, what goes wrong, the decision that prevents it) score higher with the same reader, and at what cost in length?
**Answer:** Yes, for this reader, [E-081]: with every decision kept, the deferred and failure sections rewritten as short paragraphs (what is at stake, what goes wrong, then the decision) scored 9 and 9 against 6 and 6 for following the reasons, and the user would hand over that version of both; those sections ran about two thirds longer (+71%, +62%). Shipped in the system-design brain's Output and crafter's round trip.

### T-045 · A memory brain: RAM and CPU in large data jobs, stale data in memory, low-level layout

**Status:** answered
**Parent:** T-006
**Opened:** 2026-12-29
**Question:** The user asked for material on memory for large-scale processing problems: RAM and CPU usage, stale data held in memory, and the low-level and language-specific memory improvements that are often missed; what do the sources say that Claude's own recall misses or gets wrong, and can it be held as a brain with checked quotes?
**Answer:** Batch 1 built, [R-194]: Claude's recall was supported on 12 of 17 claims, partly on 4, wrong on none, so the sources mostly add numbers and corrections (the made-up IPC cut-off, structure of arrays losing when every field is read, Go's headroom rule, hash_mem_multiplier, false-sharing fixes); nine cards in memory-brain/, 58 quotes checked. GPU (T-046), agent memory (T-047) and SIMD (T-048) remain.

### T-046 · Memory brain, part 2: GPU memory in training and serving models

**Status:** answered
**Parent:** T-045
**Opened:** 2026-12-29
**Question:** KV cache, PagedAttention, activation checkpointing, ZeRO/FSDP sharding, quantisation and offloading, from the vLLM, ZeRO and FlashAttention papers and PyTorch and Hugging Face docs, building on the system-design brain's gpu.* cards; the user chose it second (2026-12-29).
**Answer:** Batch 2 built, [R-195]: recall supported on 13 of 16 claims, partly on 3, wrong on none; eight gpumem.* cards in memory-brain/cards/gpu.md (training memory, recomputation, sharding and offload, precision, quantisation and GQA, attention IO, compute/memory/overhead-bound, PyTorch's allocator); serving KV cache stays in the system-design brain's gpu.* cards.

### T-047 · Memory brain, part 3: agent memory

**Status:** answered
**Parent:** T-045
**Opened:** 2026-12-29
**Question:** What an agent keeps between sessions and how it finds it again (stores, summarising and forgetting, retrieval, context limits), from the MemGPT, Generative Agents and CoALA papers and Anthropic's context-engineering and memory-tool docs, building on awsai.memory-contamination; the user chose it third (2026-12-29).
**Answer:** Batch 3 built, [R-196]: recall supported on 13 of 16 claims, partly on 2, not checkable on 1, with one error (Mem0 does not beat full context on accuracy); eight agentmem.* cards in memory-brain/cards/agent.md.

### T-048 · Memory brain: SIMD, branches and reading the generated assembly

**Status:** answered
**Parent:** T-045
**Opened:** 2026-12-29
**Question:** The user named assembly-level improvements that are often missed; batch 1 covers data layout, padding and false sharing, and leaves vectorisation, branchless code and checking what the compiler produced (Slotin's Algorithms for Modern Hardware) for a second batch.
**Answer:** Batch 4 built, [R-197]: recall supported on 14 of 16 claims, partly on 2, wrong on none; seven lowlevel.* cards in memory-brain/cards/lowlevel.md (compiler output, vectorizer, hand SIMD, branches, dependency chains, benchmarks, compiler facts).

### T-049 · Does the memory brain change answers to real memory problems?

**Status:** answered
**Parent:** T-045
**Opened:** 2026-12-29
**Question:** Recall was right or partly right on all 33 claims in R-194 and R-195, so the cards add specifics rather than corrections; would answers to real memory questions (an OOM in fine-tuning, a slow Spark job, a container kill) written with the brain carry more of the checkable specifics, counted per answer as in E-070, than plain answers? Needs billed runs (roughly $3-5).
**Answer:** Partly, [E-082]: on eight problems, brain answers stated 32 of 32 frozen specifics against 28 of 32 plain (better on 4, tied 4, worse 0), no planted errors in either arm, at about 2.3x the cost; plain Opus is near the ceiling on this material, so the brain's measurable gain is small. A harder test would need questions and grading by someone other than the card author.

### T-050 · A writing brain: plain technical writing, documentation and presentation, from checked sources

**Status:** answered
**Parent:** — (raised 2026-12-31 in the epistasis writeup, after a video title read as "a specific way of AI writing")
**Opened:** 2026-12-31
**Question:** Would a brain of cards on writing for a reader new to the field (titles that state the finding, terms explained where they first appear, old information before new, one example followed through, documentation by kind) change what Claude writes, counted by plain-story's check and the user's own named faults, against Claude without it? Candidate sources: Williams's *Style*, Pinker's *The Sense of Style* (books: quotes need the user's copies to check), Gopen and Swan's "The Science of Scientific Writing", Olah and Carter's "Research Debt", the US Federal Plain Language Guidelines, Google's technical writing courses, Diátaxis, Orwell's "Politics and the English Language", and the dated faults in the user's CLAUDE.md. Pairs with patternbook's plain-story skill as diagrams-brain pairs with software-diagrams.
**Answer:** Yes, and for the worse for this reader, [E-087]: in a blind test the user preferred explanations written without the brain in 7 of 8 pairs (0 for the brain, 1 tie), so the brain is now a reference for revising a named problem and for what sources say, not a drafting recipe. Follow-on: T-054 (explanations as a story). Earlier: [R-198], [R-199]: batch 2 added 8 cards from classic papers and math books that explain hard problems simply (Darwin, Einstein, Shannon, Feynman, Knuth with Halmos, Axler, "Zoom In"); Turing and Watson and Crick added from the user's copies [R-200] (Nature's own page misquotes their famous sentence; the printed page matches the recall). [E-085]: 24 reference passages cut by code from the sources (11 published). [E-086]: check.py; of five surface checks, hidden verbs and acronyms warn, long sentences only note, passives and Orwell's stock phrases dropped. Batch 1 built (writing-brain/, 14 cards from seven open sources, 83 quotes checked); recall was 19 of 20 right, so the cards add the sources' disagreements and limits, not corrections. Still open: whether the cards change what Claude writes (needs a billed test against plain-story's check and counted faults), the six rules code could check, and Williams and Pinker (need the user's copies).

### T-051 · Distributed systems for an engineer who leads cross-team work: what the system-design brain misses

**Status:** parked
**Parent:** T-006
**Opened:** 2026-12-31
**Question:** About 40 of the 433 system-design cards (found by word search) already cover distributed-systems concepts (DDIA on partitions, clocks, failure detection, linearizability and distributed transactions; the Builders' Library on shuffle sharding, backlogs and constant work; Release It! on overload; SRE on SLOs). A word search finds nothing on the parts that sit between teams: sagas and the outbox pattern (0 cards), contract tests between services owned by different teams (0), tracing a request across services (0), the order in which several teams deploy a change, and circuit breakers (1 card). Would cards on these seams, from checked sources, add decisions a lead needs that plain Claude and the existing cards miss? First step: recall frozen before reading sources, as in R-194.
**Answer:** — Parked 2026-12-31 by the user, who is asking the tool that suggested "further distributed system concepts" what it meant. **Resume:** with that answer, freeze recall on the seam topics listed above before reading any source.

### T-052 · One check command for every brain, run before each commit

**Status:** answered
**Parent:** — (raised 2026-12-31 under the user's 30 December rule that a lesson becomes code)
**Opened:** 2026-12-31
**Question:** The SKILL.md description limit (1,400 characters) is checked by hand and failed silently twice (E-050, R-197), once letting a commit out without the change; the quote audits are five separate scripts under agents/researcher/findings/cite-audit/. Would one command (quote audits, description lengths, each lookup.py index, the coding examples), run as a pre-commit hook that names the fix, have caught both lapses? Test: replay both against it.
**Answer:** [E-089]: tools/check.py, installed as the pre-commit hook. Replayed over 221 commits it would have stopped R-197's slip (a stale count) and R-199's (missing links) but not E-078's (forgotten records), and found three stale counts nobody noticed; `--fix` now keeps counts true.

### T-053 · The README says card quotes are at most 20 words; many are longer

**Status:** answered
**Parent:** T-050
**Opened:** 2026-12-31
**Question:** README's licence section says the quotes in the cards are "at most 20 words each". A count on 2026-12-31 found 121 longer quotes: memory 63, writing 48 (24 of them from sources under copyright: Gopen and Swan 7, Shannon 4, Orwell 4, Feynman 3, Diátaxis 4, Knuth 2), company 8, coding 1, diagrams 1. Shorten the long quotes from sources under copyright to 20 words and add the limit to the audits, or restate the policy? The user decides; nothing changed yet.
**Answer:** Restated, by the user's decision (2026-12-31). The system-design brain's 433 quotes, in another format, were counted too: 22 over 20 words, longest 36; across all 863 quotes the longest is 61 words. README (four places) and agents/researcher/extraction-spec.md now say a quote is verbatim, checked against its source, and as short as its point allows: usually a sentence or less, at most a short paragraph. No quote was shortened.

### T-054 · Explanations told as a story: the mystery, why it matters, a middle, a twist, an end

**Status:** answered
**Parent:** T-050
**Opened:** 2026-12-31
**Question:** While judging E-087 the user said an explanation should read as a narrative with a proper start, middle, twist and end: it should open on why the problem matters and what is unknown, a mystery to solve as a detective would, not on "Think of an optimization problem as a search for the best possible value". The writing brain has pieces of this (explain.state-the-problem-first, explain.start-from-a-case, write.context-before-content) and plain-story has a why beat and a turn, but no card holds the arc itself: stakes, the open question, the clues, the wrong turn, the resolution. Would cards on narrative structure in science explanation, from checked sources (candidates: Dahlstrom 2014, PNAS, open access, on narrative for non-expert audiences; Cialdini on framing science as a mystery; Olson's And-But-Therefore, which needs the user's copy), plus the exemplars read again for their arc, change what Claude writes, judged by the user as in E-087? After E-087 the user added that the explanations they chose "were just easier to read without too much technical verbosity"; a count made afterwards found the brain's versions carried 1.7 times the symbols and worked numbers. So the first test is a short instruction alone (open on why it matters and what is unknown; a turn; an end; few symbols and worked numbers) against plain, blind, on the same eight topics, under $1, before any cards are built.
**Answer:** [E-088]: one instruction is enough for this reader: story preferred in 8 of 8 blind pairs; it is now the standing rule for explanations (writing-brain SKILL.md step 1). No story cards built. Open: worked numbers did not fall.

### T-055 · A belief atlas: what a model believes about the engineering canon, graded against the page

**Status:** active
**Parent:** — (root; brainstorm of 2027-01-02 on what agentic-crafter could become)
**Opened:** 2027-01-02
**Question:** The frozen recall claims (949 so far; of the 273 mapped to outcomes, 255 fully supported) are already a probe of what Claude believes before it reads, graded by checked sources. Turned into questions and run on other models, open-weight ones above all, would they give a page-cited map of where models are right, partly right and wrong on practitioner knowledge, and is such a map new? Run scoop-check first: knowledge benchmarks and editing datasets exist, mostly Wikidata-style triples or counterfactuals.
**Answer:** Partly, [R-201]: open on a quick scoop check (0 of 8 candidates meet all four slots; nearest SAKE by subject, OTKnow by method; one boundary call with the user). The atlas itself is not built.

### T-056 · Three roads for one fact: correct a checked fact in context, by retrieval and in the weights, and measure which holds and how far it travels

**Status:** open
**Parent:** T-055
**Opened:** 2027-01-02
**Question:** The manifesto moves knowledge out of the layer that must be re-fed (context, retrieval, prompts) and into the weights; this project lives in the first layer but has built the instruments to measure both. For facts an open model gets wrong in T-055, deliver each correction three ways (a card in context, a lookup.py retrieval, a knowledge edit or small fine-tune) and measure with the same graders whether it holds, whether it reaches paraphrases and neighbouring facts, and whether it makes the model's writing worse, as the writing brain did in context (E-087). Needs T-055's list of wrong facts and an open model the user can run.
**Answer:** —

### T-057 · Skill court: test any skill against its own absence, blind

**Status:** open
**Parent:** T-050
**Opened:** 2027-01-02
**Question:** Two brains have been tested against nothing: memory-brain won on specifics but missed its pre-registered bar (32 of 32 against 28 of 32, at about 2.3 times the cost), and writing-brain lost for drafting (plain preferred in 7 of 8). Would experiments/blindpair.py, made into one command that takes any SKILL.md and a topic set and returns a frozen-rule verdict and its cost, tell skill authors something `claude plugin eval` does not? Check that tool first; the difference would have to be the blind human reader and the rule frozen before the run.
**Answer:** —

### T-058 · A surrogate judge trained on the user's blind-pair picks

**Status:** open
**Parent:** T-054
**Opened:** 2027-01-02
**Question:** Every blind pair the user judges is a labelled preference (16 so far, in E-087 and E-088). At a few hundred, could a model predict the user's pick on held-out pairs well enough to run the harness unattended and ask the user only when it is unsure? Sixteen is far too few to say and taste may drift; the first step is only to keep every judged pair in one format.
**Answer:** —

### T-059 · Quote notary: the strict audit as a tool for any document that quotes its sources

**Status:** open
**Parent:** T-050
**Opened:** 2027-01-02
**Question:** The strict audit checks quotes character for character, emphasis included, against a named copy; it found Nature's own landing page quoting Watson and Crick as "the specific pairing that we have postulated" where the printed page has no "that". Given any document and its sources, could the same pipeline report which quotes are exact, which drifted and which are not in the source, for readers outside this repo? Possibly a side build rather than part of the main climb.
**Answer:** —
