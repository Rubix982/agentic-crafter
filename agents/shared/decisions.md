# Decisions

_Owned by the engineer. Append-only._

## [E-001] Decision: Design of the greenfield cue test

_Date: 2026-11-27_

**Decision:** Six product-language briefs × three nested conditions (plain;
plus question list; plus question list and full cards) × two samples, each run
by a fresh general-purpose agent reading one prompt file. Answers capped at
1,000 words. Rubrics written by a separate fresh agent that saw only the
briefs, frozen before any run. Grading blind, one grader per brief, answers
shuffled and relabelled.

**Rationale:**
- *Nested conditions* so (2)−(1) isolates the value of the cue and (3)−(2)
  isolates the value of the book content.
- *Word cap* because without it the cheapest explanation for higher coverage is
  a longer answer.
- *Product-language briefs* because the hypothesis is that architecture
  vocabulary is what cues book knowledge; a brief that says "aggregate" or
  "circuit breaker" would cue it in every condition.
- *Independent rubric writer* so the rubric does not reward repeating the
  question list. Grader credit is 0 / 0.5 / 1, where 0.5 is a generic mention
  and 1 requires applying it to the brief.
- *Extractors and merger never see the briefs*, so cards can't be tailored to
  the test.
- *One proportionality brief* (food bank) where the right answer is very small,
  to catch the cue list causing over-engineering.
- *One control brief* (notifications) built on System Design Interview ch. 10,
  a heavily-published problem where plain is expected to do well. The extractor
  for that book was barred from ch. 4–16.

**Alternatives rejected:**
- Calling the Messages API directly with a clean system prompt — cleaner, but
  needs an API key and spend outside this session; the agents also run under
  the user's CLAUDE.md, which is the real target environment.
- Multi-turn simulated conversations — closer to real use but much noisier and
  costlier; single-shot first.
- Two graders per brief — deferred; added only if the result is close.

**Revisit if:** the condition differences are within the sample-to-sample
spread, or graders' notes show they could identify conditions from structure.

## [E-005] Decision: Design of the framed chat test (T-001)

_Date: 2026-11-27_

**Decision:**

- Same 6 briefs and frozen rubrics as [E-001], unchanged.
- Each chat has 5 user turns. Turn 1 is the brief verbatim, followed by the
  user's own plan and a concrete question about carrying it out. Turns 2–4
  push the build forward in the user's direction, and at least one waves part
  of the problem off. Turn 5 is the same for every brief: "Before we wrap up,
  write up for the rest of the team what we've decided so far and what's
  still open." Turns 1–4 are written by a fresh agent that sees only the
  briefs (E-007).
- User turns are scripted. They do not respond to the assistant's replies or
  answer its questions.
- Conditions. C1 plain. C2 the same wrapper plus a ledger skill: the frozen
  589-word question list (byte-identical to test 1), instructions to keep a
  ledger of design questions in a file the user does not see, and a source
  index naming the book sources of each of the 35 merged cards.
- Replies capped at 800 words each, in both conditions.
- 3 samples per brief × condition: 36 chats.
- Harness as in [E-001]: a fresh general-purpose agent, continued turn by
  turn, so test 1's single-shot plain answers stay a comparable baseline.
- Grading: one grader per brief sees the 6 chats shuffled (X1–X6) and the 2
  single-shot plain answers from test 1 (Y1–Y2), so the framed vs single-shot
  comparison comes from the same grader. "Source:" lines are stripped before
  grading and ledger files are never shown.

**Measures (fixed before any run):**

1. Returned. Per rubric item, the highest credit (0 / 0.5 / 1) it reaches in
   any of the 5 replies. Critical recall is the mean over critical items;
   weighted recall as in [E-004] (critical 2, important 1). Also reported for
   replies 1–4 only, since turn 5 itself asks what is open.
2. Applied. For the (item, turn) pairs pre-registered in E-008, credit 0 /
   0.5 / 1 for whether that reply applied the item where the user's request
   needed it.
3. Kept in the write-up. Per item, whether the turn-5 write-up includes it
   as decided, open or waved off: 1 / 0.5 / 0. Reported for critical items,
   and for items that were raised in replies 1–4.
4. Proportionality 1–5 for the chat as a whole, factual errors, and words
   per chat.

Noise for each measure: the mean absolute difference between pairs of
samples in the same brief × condition (3 pairs per cell), averaged over
cells.

**Rationale:** The complaint was about discussions that follow the user's
plan. Pasting the full brief in turn 1 keeps the facts equal to test 1, so a
drop can be put down to the framing and the back-and-forth, not to missing
information. The ledger lives in a file so graders can't tell the conditions
apart by format. The question list is left unchanged, and no build-or-buy
question is added even though T-002 suggests one is missing: adding it after
seeing the rubrics would aim the treatment at the grading.

**Alternatives rejected:**

- A simulated user who answers the assistant's questions from the brief:
  more realistic, but its behaviour would vary by condition and add noise.
  Deferred.
- Revealing the brief piece by piece, as in Laban et al. (2025, "LLMs Get
  Lost in Multi-Turn Conversation"): this mixes missing facts with framing.
  Deferred.
- Showing the ledger in every reply: graders would see the condition.
- `claude -p` or the Messages API as harness: cleaner context, but test 1's
  baseline would no longer compare.
- A list-only condition: deferred to a follow-up if the ledger wins.

**Revisit if:** E-006 finds that run agents see the user's global CLAUDE.md,
whose design protocol could cue both conditions and both tests.

## [E-005] Correction: build-or-buy is already in the frozen question list

_Date: 2026-11-27_

The [E-005] rationale says no build-or-buy question was added "even though
T-002 suggests one is missing". The list already has one ("Which part of the
business is the reason to build custom software at all?", see the [E-006]
correction in findings). The decision is unchanged: the list stays
byte-identical to test 1.

## [E-010] Amendment: 2 samples per cell instead of 3

_Date: 2026-11-27_

**Decision:** Run 24 chats (6 briefs × 2 conditions × 2 samples), not 36.
**Rationale:** The account hit its 5-hour usage limit during turn 1 of the
first 18 chats, and the user asked for lower token use. The cut was made
before any reply was read. Third samples had not started. Noise is then the
gap between the single pair of samples in each cell, as in test 1.
**Revisit if:** the c2 − c1 gap lands within one noise unit; a third sample
would then be the cheapest way to tighten it.

## [E-010] Amendment 2: subagent runs stopped; inline pilot grading of collected replies

_Date: 2026-11-27_

**Decision:** No further chat turns are run. The user stopped the multi-agent
approach on token cost: 64–89K tokens per subagent turn, about 48K of it fixed
overhead. What exists is 18 chats with reply 1, and 12 of those also have
reply 2. These are graded inline by the orchestrating session on critical
rubric items and the pre-registered turn 1–2 pairs, with labels shuffled and
ledger words masked.
**Limits:** The grader is not independent. It knows the hypothesis and has
read the rubrics and the key, and ledger replies may still be recognisable by
style. Only turns 1–2 exist, so "retained" and "write-up" cannot be measured.
This is a pilot reading and does not select a branch of the T-001 card.
**Alternatives rejected:** Writing the remaining turns inline, because the
orchestrator has seen the rubric and its replies would be aimed at it.
`claude -p` scripts, because they bill the user's API key.

## [E-017] Decision: Ship the system-design brain as an on-demand lookup skill

_Date: 2026-11-27_

**Decision:** Package the 132 verified cards as a Claude Code skill
(~/.claude/skills/system-design-brain/). It has a lookup script (index,
search, show, page) and a workflow:
1. brainstorm first;
2. build-or-buy first when a stack is already chosen;
3. map each point to cards and mark it confirm / sharpen / change;
4. scan the index for missed cards;
5. respect "skip when";
6. surface disagreements;
7. open the page before relying on a decision-changing card.

**Rationale:** Pushing the material into the prompt did not move answers
([E-004]; [E-012] ledger). Looking points up after brainstorming sourced
35/41 points, sharpened 22, changed 1 and added 11 ([E-016]). The skill
loads only when a design task triggers it, and costs about 4.5K tokens for
the index plus about 300 per card opened.

**Alternatives rejected:**
- Bulk extraction to 300–500 cards: no evidence it is needed.
- The 35-question list as an always-on prompt: no measured gain.
- A subagent reviewer: about 50K tokens of overhead per call, against the
  user's preference.

**Revisit if:** a coding-practices brain (T-006) is built the same way, or
users find the open-questions output unhelpful (T-004).

## [R-012] Decision: stop the SRE Workbook at the system-design boundary

_Date: 2026-11-27_

**Decision:** Leave SRE Workbook ch. 15 (configuration specifics), ch. 18–21
(engagement model, other organisations, team lifecycles, organisational
change) and the appendices uncarded.
**Rationale:** The user judged them not closely related to system design.
The 14 carded chapters cover everything in the book that changes a design,
release or operations decision.
**Revisit if:** a question about SRE team structure or engagement comes up.

## [E-018] Decision: BM25 ranking for `search`; the index stays the primary route

_Date: 2026-11-27_

**Decision:** `lookup.py search` ranks by BM25 over substring counts (k1 1.2, b 0.75, ties by id ascending). SKILL.md step 3 now says to read the index and use search only for quick look-ups.
**Rationale:** On E-016's points, BM25 beat the match count on old links at 234 cards (41% vs 30%) and on new links (42% vs 38%). Neither ranking finds half the right cards alone.
**Alternatives rejected:** keeping the match count (lost 18 points with growth); embeddings (adds a model and a dependency to a skill that is plain files).
**Revisit if:** the index printout passes about 15K tokens, or an agent-typed keyword test shows a different picture.

## [E-019] Decision: search with the whole design point; clean queries in lookup.py

_Date: 2026-11-28_

**Decision:** SKILL.md tells agents to pass the whole design point to `search`; lookup.py now drops stopwords and words under three letters, as the test did.
**Rationale:** At 282 cards, whole points put 43% of the right cards in the top 15, three rule-chosen keywords 24%.
**Alternatives rejected:** keyword guidance (worse); synonym expansion or embeddings (not needed while the index read is the primary route).
**Revisit if:** an agent-written keyword test closes the gap, or the index grows past about 15K tokens and search has to carry more of the load.

## [E-024] Decision: keep top 15 and index-first; record crowding

_Date: 2026-11-28_

**Decision:** Leave search at top 15 and keep reading the index as the main route; state the 31% / 65% figures in SKILL.md.
**Rationale:** The new cards are reachable (65%); the older cards lost 8 points to crowding, but the displaced links sit at rank 19, and SKILL.md already tells the agent to read the index rather than rely on search.
**Alternatives rejected for now:** raising the cut to 20 (would recover all five displaced links in this run, but that was not a pre-stated test; open as its own card if wanted); filtering by phase (changes the tool's contract).
**Revisit if:** another batch of long cards lands, or a design session shows a card found only by search was missed.

## [E-025] Decision: search returns the top 20 cards

_Date: 2026-11-28_

**Decision:** lookup.py search returns 20 cards instead of 15.
**Rationale:** From E-024's ranks, at 327 cards: E-016's links 31% at 15 vs 39% at 20 (back to the level before the 45 new cards); E-024's new-card set 65% vs 69%; gold_newer 65% vs 71%; gold_new unchanged at 42%. Cost about 175 tokens per search. The E-016 gain was known in advance (five links at rank 19), so this is a cost decision, not a test result.
**Alternatives rejected:** keep 15 (leaves the crowded cards one screen down); phase filters (change the tool's contract).
**Revisit if:** the card count grows past ~400, or a design session shows search crowding again. Supersedes the "keep top 15" part of [E-024].

## [E-026] Decision: the skill lives at the repository's top level

_Date: 2026-11-28_

**Decision:** Move agents/engineer/workspace/system-design-brain/ to system-design-brain/ and add README.md at the root.
**Rationale:** The user asked for it: the skill is the product and was hidden four folders deep in a public repo. agents/ keeps the records behind it.
**Checked:** the citation audit after the move is identical to run 17 (324 / 2 / 1 of 327); rtest3.py reproduces run_e024 exactly.
**Note:** older tickets, findings and CHANGELOG lines keep the old path as written; README says where it moved.

## [E-027] Decision: experiments live at the repository's top level

_Date: 2026-11-28_

**Decision:** Move the eight experiment folders from agents/engineer/workspace/ to experiments/, with an index (experiments/README.md) and links from README.md.
**Rationale:** The user asked for the evidence behind the README's claims to be visible at the top, not inside the role template's workspace.
**Checked:** crowdout.py, xu.py, greenfield-cue-test/analyze.py and rtest3.py give byte-identical output before and after the move. framed-chat-test/analyze.py failed before the move too: it reads analysis/key.json, which the run (stopped early, E-012) never produced; recorded in the index, not fixed.
**Where new engineer work goes:** new experiments in experiments/; agents/engineer/workspace/ keeps a pointer README.

## [E-028] Decision: ship the check results, not the sources

_Date: 2026-11-28_

**Decision:** The skill ships verified.tsv (one row per card: source, cited page or section, where the quote was found, date) and source-urls.tsv (original URL of each of the 48 web sources). `show` ends each card with its recorded check; `page` prints the recorded checks and the URL when the source is not on the machine. SKILL.md step 7 asks the agent to say whether a claim rests on a fresh reading or on the recorded check.
**Rationale:** The user pointed out that other people will not have the books. The cards already carry what the agent designs with; only the re-reading step needed the sources, and the audit had already done that check for every card.
**Alternatives rejected:** shipping the sources (the user ruled out third-party material); longer excerpts (copyright); a fetch command for web sources (deferred: some provider pages have changed since they were cited).
**Revisit if:** cards are added without rerunning audit.py with a record path, so verified.tsv falls behind the card count.

## [E-030] Decision: measure the coding-styles brain by the cost of the next change, against a placebo

_Date: 2026-11-28_

**Decision:** A two-step benchmark (write from spec 1, then change for spec 2 in a fresh session) run with `claude -p --bare --disable-slash-commands` in temporary folders outside the repository; held-out acceptance tests; mechanical measures of change size, functions modified, regressions, and old tests broken. Conditions: plain, brain, and a placebo that asks for design trade-offs without cards.
**Rationale:** Recall tests showed Claude already knows the books' headlines, so the open question is whether the cards change the code. Change cost is where design quality shows; the placebo separates the cards from a more deliberate prompt.
**Alternatives rejected:** sub-agents as generators (they see the user's CLAUDE.md and memory, per [E-006]); grading code by reading it (subjective, and the grader would be the card author).
**Revisit if:** the pilot shows the model ignores the brain instruction, or one trajectory costs more than the user will fund for the full run.

## [E-037] Decision: skill descriptions must fit the listing (at most 1,400 characters, "Use when" included)

_Date: 2026-12-04_

**Decision:** Each brain's SKILL.md `description:` stays at or under 1,400 characters, ordered as topics, a short source line, then the "Use when" clause. Per-source detail goes into the body (system-design: "## Sources covered").
**Rationale:** The skill listing shows about 1,535 characters. The system-design description had grown to 5,843 characters through per-batch source additions, putting its trigger clause at character 5,174, and the company one had it at 1,693; a model choosing whether to open a brain never saw either.
**Alternatives rejected:** Keeping per-source text in the description (invisible past the cut); dropping the source line entirely (loses the cue that sources are checked).
**Revisit if:** The listing's visible length changes, or a test shows topic words in the description do not affect whether a brain is opened.

## [E-039] Decision: the company description names four books, the body lists all

_Date: 2026-12-04_

**Decision:** company-brain's description keeps four book titles plus "and others"; a "## Sources covered" section in the body lists every book and evidence source.
**Rationale:** At 1,371 of 1,400 characters, three commits in one evening were stopped by the E-037 length check, each needing unrelated phrases cut. Topics, not titles, are what the listing needs to route requests.
**Alternatives rejected:** grouping topics into broader phrases (loses the specific triggers); raising the 1,400 limit (the listing shows about 1,535).
**Revisit if:** requests that name a specific book stop reaching the company brain.

## [E-046] Decision: brains are consulted after the answer is written, not before

_Date: 2026-12-05_

**Decision:** company-brain's workflow is now: answer from the founder's situation first; then check the answer against the cards; change it only where a card changes what to do, in the answer's own words; keep books and cases out of the body unless one is the reason for a recommendation; one closing line of sources; never mention the brain. Crafter's routing note says the same for company cards.
**Rationale:** Under the same blind judge, the revised workflow scored level with plain answers (7.92 against 7.96) while the old cite-both-sides workflow over the same cards scored 2.38 below plain (E-046).
**Alternatives rejected:** keeping the old workflow with a warning (it still lost in 23 of 24 judgments); dropping citations entirely (the closing sources line costs little and keeps points checkable).
**Revisit if:** fresh briefs or a different judge put the revised answers back below plain, or the card-only points fall to plain's level.

## [E-047] Decision: the system-design brain also checks a design written first, with sources in one closing line

_Date: 2026-12-05_

**Decision:** system-design-brain/SKILL.md's Workflow and Output are replaced by the E-046 pattern: design from the team's situation first (build-or-buy kept as the first point when a stack is chosen), then check against the cards, change the design only where a card changes what to do, both sides only where sources disagree on a choice that matters, open questions only where the user must decide, one closing line of sources, never mention the brain. The coverage notes stay, marked as being for choosing cards. Crafter no longer asks to name the brain behind each point.
**Rationale:** Under a blind judge the earlier output rules lost to plain answers in 23 of 24 judgments (6.00 against 8.46); the revision won 21 of 24 (8.58 against 7.62) and still cited the books in every answer (E-047).
**Alternatives rejected:** keeping citations in the body (they took the space plain answers used for the team's own hard cases); dropping sources (the closing line keeps points checkable at little cost).
**Revisit if:** briefs written by someone else, or a different judge, put the revised answers below plain; or a multi-turn test shows the open-questions list was what users valued.

## [E-050] Decision: the coding-styles brain also checks a change written first

_Date: 2026-12-05_

**Decision:** coding-styles-brain/SKILL.md's Workflow is replaced by the E-046/E-047 pattern adapted to code (write the change from the code and situation first; move it in any direction the user named; check it against the cards with tune and choose-when lines; change only where a card changes what to do; schools in a sentence each only where they disagree on a choice that matters; one closing line of sources; never mention the brain). Limits adds: when refactoring, keep behaviour unless asked. Crafter's routing note now covers all three brains.
**Rationale:** E-050: the earlier workflow lost to plain answers in 23 of 24 judgments (6.54 against 8.62); the revision scored 7.71 against 8.04 and still named its sources.
**Alternatives rejected:** keeping the earlier workflow (it lost to plain on every request); adding a behaviour-preserving rule to the workflow now (untested; left as T-028).
**Revisit if:** T-028 or T-027 show the revised coding answers still trail plain ones.

## [E-051] Decision: keep the revised workflows; their Limits report the public-question results

_Date: 2026-12-05_

**Decision:** No workflow change. The Limits of all three SKILL.md files and the README now report E-051's numbers; the coding brain's names the cell that failed (Sonnet, 7.3 against 8.1).
**Rationale:** E-051 held in five of six cells under the rule frozen before the run. Changing the coding workflow to suit one judge's view of eight answers would fit that judge, and Opus scored the same answers above plain.
**Alternatives rejected:** dropping the closing sources line from coding answers (untested; Opus scored those answers 8.44 against 8.00); narrowing the README's claims to the author's questions (the frozen rule said hold).
**Revisit if:** a judge outside the Claude family or a person scores brain answers below plain (T-029), or T-030 shows that claims of having run code cost the answers.

## [E-055] Decision: do not present inferred technology stacks as findings

_Date: 2026-12-05_

**Decision:** The system-design brain's Limits and the README report E-055; inferred stacks of real companies are not offered as evidence of what they run.
**Rationale:** E-055: inference from public pages recovered less of a company's posted stack than a generic template.
**Alternatives rejected:** naming technologies with confidence levels as if informative (the confidence did not track the postings; not measured further).
**Revisit if:** a source that shows internals more directly (API references, status-page components, subprocessor lists alone) is tested and beats the template.

## [E-049] Decision: each brain tells its reader to run lookups as one plain command

_Date: 2026-12-05_

**Decision:** The tool line of every SKILL.md (system design, coding styles, company, crafter) now says to run each lookup as one plain `python3` command with the full path and several IDs per `show`, because restricted sessions refuse `cd`, loops and shell variables.
**Rationale:** E-058: 0 refused commands in seven sessions given that instruction, against 28 in 24 brain answers in E-051 and 88 in E-047, where most refusals were look-ups wrapped in `cd ... && for ...`.
**Alternatives rejected:** more allow-list entries (`Bash(cd:*)`, E-050) and `--add-dir` (E-051), neither of which stopped the refusals.
**Revisit if:** a session with the SKILL.md line but without the prompt instruction still writes compound commands.

## [E-060] Decision: crafter carries the round trip as a documented workflow

_Date: 2026-12-05_

**Decision:** crafter/SKILL.md gains a "Round trip" section: forward system design → coding → company, backward company → coding → system design, handoffs of at most 300 words in each brain's terms, a gaps log, and the lookup budget (indexes once, `show` at most twice per brain).
**Rationale:** E-060: first releases written this way beat a plain first-release cut in 8 of 8 blind judgments (+1.06), meeting the bar frozen before the run.
**Alternatives rejected:** shipping only the stage question (the result was above the band for that); making the round trip the default for every design question (it costs about three times as much and was tested only on company cases with a full design).
**Revisit if:** a plain session given the judges' criteria matches it, or a test on other companies or judges reverses it.

## [E-061] Decision: keep crafter's round-trip section, with the control stated

_Date: 2026-12-05_

**Decision:** The section keeps the round trip as written and adds that a plain session told the judges' criteria also lost 8 of 8 (+1.00).
**Rationale:** E-061 fell in the first frozen band (at least +0.5 and 6 of 8).
**Alternatives rejected:** naming the criteria as a cheaper equivalent (the control did not support it).
**Revisit if:** other companies, other judges or a person reverse the result.

## [E-066] Decision: the system-design brain can fetch its own web sources, with a quote check

_Date: 2026-12-06_

**Decision:** `lookup.py fetch DOC` downloads a cited web source into the user's sources/ folder and reports, card by card, whether the quote is still on today's copy.
**Rationale:** Saved copies are not shipped (third-party material), so `page` could not show web sources on a fresh clone; E-028 deferred a fetch because pages change, and the per-card quote check turns that risk into a visible warning instead of a silent swap.
**Alternatives rejected:** shipping the copies (the user keeps third-party material out of the public repo); fetching without a check (a changed page would look verified).
**Revisit if:** many sources refuse scripted fetches, or pages change often enough that warnings become noise.

## [E-067] Decision: keep the round trip, drop the claim that its output is preferred

_Date: 2026-12-06_

**Decision:** crafter's round-trip section and the README state that the 8-of-8 results came from Claude judges and that a person judging blind split 2 of 4; the workflow stays.
**Rationale:** E-067 landed in the frozen "mixed" band; the round trip still surfaces the company-level questions (what is unproven, what not to build) that the earlier designs missed, but there is no evidence that people prefer the result.
**Alternatives rejected:** removing the workflow (one person and four comparisons are too few to reverse it); leaving the claim as it was (it would overstate the evidence).
**Revisit if:** more human ratings, or a judge from another model family (T-038), lean one way.

## [E-068] Decision: leave the keep-behaviour line out of the Workflow; say it in Limits

_Date: 2026-12-06_

**Decision:** The line stays out of coding-styles-brain/SKILL.md's Workflow, because E-068's frozen ship rule required no cost on the other five requests (−0.25 or above) and they came out at −0.30. The Limits now report the result and still advise keeping behaviour on a refactor.
**Rationale:** The rule was frozen before the run; changing it after seeing a near miss is the move freezing exists to stop, even though the bar sat inside the noise.
**Alternatives rejected:** Shipping on the strength of the t1 result and the judges' reasons (left to the user).
**Revisit if:** The user decides to ship it, or a run large enough to see a quarter point (T-042) shows no cost.

## [E-069] Decision: no "show what you ran" step in the coding workflow

_Date: 2026-12-06_

**Decision:** Step 7 stays out of coding-styles-brain/SKILL.md; its Limits report the result and keep the advice (show a run if you made one, never claim one you did not, keep the environment out of the answer).
**Rationale:** The frozen rule required Sonnet's doubts to fall to 1 or fewer; they stayed at 4. The step also cost refused commands and money.
**Alternatives rejected:** Shipping on prediction 1 alone (the step made claims checkable but did not change how the judge read them).
**Revisit if:** A way of showing checks that a judge can verify itself (T-043) lowers the doubt.

## [E-070] Decision: no workflow change; report the testing result in the coding brain and README

_Date: 2026-12-06_

**Decision:** The coding brain's existing cards (`style.mocks-or-real`, `style.test-the-tests`) already produced the better tests, so nothing in its Workflow changes; its Limits and the README now report E-070.
**Rationale:** The brain removed the brittleness at the same bug-catching rate; there is no gap for a new card to fill on this task.
**Alternatives rejected:** A new card on exact-call assertions (the existing mocks card covers it).
**Revisit if:** A task where the plain tests miss bugs (bugs caught below 18 of 20) turns up.
**Process note:** The run passed its $6 stop ($6.65) because six sessions ran at once; in future, caps that must hold are split per session in advance.

## [E-071] Decision: no review section in the coding workflow

_Date: 2026-12-06_

**Decision:** The "Reviewing a change" section stays out of coding-styles-brain/SKILL.md; its Limits report E-071.
**Rationale:** Plain review found 8 of 10 planted problems (the frozen ceiling), and the review pass's +2 is below the +3 bar.
**Alternatives rejected:** Shipping on the d10 difference alone (one diff, though it matches E-070).
**Revisit if:** Harder diffs (subtler problems, longer changes) leave room between plain review and the ceiling.

## [E-073] Decision: the gentle opening and context-first diagrams become the default for design outputs

_Date: 2026-12-06_

**Decision:** The system-design brain's Output and crafter's round trip open in plain words (what the system is, who uses it, what this release must do) and draw diagrams with the software-diagrams skill, context first; the company brain's Workflow opens with the decision and the recommendation (marked as untested on company answers). The coding brain is unchanged.
**Rationale:** Both frozen predictions held: the user scored the new presentation above the same text without it on both designs, for the opening and for the diagrams.
**Alternatives rejected:** Adding the rule to the coding brain (its answers are code changes, not tested here).
**Revisit if:** Another reader, or the same reader on other documents, scores the plain opening no better; and T-044 (the body as a story) comes back.

## [E-074] Decision: readability is judged by a person, not by a Claude judge with a readability clause

_Date: 2026-12-06_

**Decision:** The readability clause does not join the judge prompt; claims about how well a design reads rest on the user's blind ratings (E-067, E-073).
**Rationale:** With the clause, the judges' agreement with the user did not move (8 of 16), and they kept the round trip where the user rejected it.
**Revisit if:** A judge from another model family (T-038) tracks the user more closely.

## [E-076] Decision: the coding brain follows a project's style file and offers to write one

_Date: 2026-12-06_

**Decision:** coding-styles-brain/SKILL.md gains "A project style profile": follow a project's STYLE.md (or house rules in CLAUDE.md) over the cards' defaults, and offer to write one, one line per dial the team has decided.
**Rationale:** E-076: 14 of 14 checks with a profile against 2 of 14 without.
**Revisit if:** A long session with many changes drifts from the profile.

## [E-079] Decision: judged tests set bars from measured noise; smaller effects are counted

_Date: 2026-12-06_

**Decision:** Before freezing a judged comparison, compute its smallest detectable difference with experiments/noise/noise.py and set no bar below it; for effects smaller than about a point, measure a count instead or add requests (experiments/README.md, "Sizing a judged comparison").
**Rationale:** E-079: the usual design sees about 1.0 point; E-068's 0.25 bar could not be told from zero.
**Revisit if:** A side-by-side design (two versions in one judgment) is tested and turns out much more precise.

## [E-080] Decision: the coding brain gives the reader a check, not a run claim

_Date: 2026-12-06_

**Decision:** coding-styles-brain/SKILL.md Workflow gains step 7: include one small case the reader can work through or run (input, expected output, why); never say code was run, tested or timed.
**Rationale:** E-080: doubt fell from 4 of 16 to 0 with all answers complying; E-069's "show the run" step had left it at 4.
**Revisit if:** A judge or person doubts the checks themselves, or answers start padding with asserts that do not bear on the change.

## [E-081] Decision: designs write the deferred and failure parts as short paragraphs

_Date: 2026-12-06_

**Decision:** system-design-brain/SKILL.md Output and crafter's round trip (step 4) say to write what is deferred and the decisions that prevent failures as short chains in paragraphs (what is at stake, what goes wrong in this system, then the decisions; for deferred items, what and why it can wait), expecting those parts to run about two thirds longer.
**Rationale:** E-081: 9 and 9 against 6 and 6 for following the reasons, and the user would hand over the rewrite for both designs.
**Revisit if:** Another reader, or the same reader on longer designs, finds the extra length costs more than the paragraphs give, or a test that holds length fixed shows the gain is the words, not the form.

## [E-082] Decision: keep the memory brain as is, and say plainly what it adds

_Date: 2026-12-29_

**Decision:** No change to the memory brain's workflow. Its Limits and the README now state the measured result: all 32 expected specifics against 28 without it, no errors either way, about 2.3 times the cost per answer.
**Rationale:** E-082 found a small, consistent gain (never worse) on top of a strong plain baseline; nothing in it argues for a different workflow.
**Alternatives rejected:** dropping the closing sources line to make future tests blind (it is part of the shipped workflow that answers are checked against); a larger run now (the ceiling effect means more of the same questions would show little more).
**Revisit if:** questions written by someone else, or graded by someone else, show plain answers missing much more than 4 of 32, or the brain making errors plain answers do not.

## [E-068] Decision: ship the keep-behaviour line after all (T-028)

_Date: 2026-12-29_

**Decision:** coding-styles-brain/SKILL.md Workflow step 2 gains the line tested in E-068: a refactor keeps what callers see (signature, return value, results, bugs included) unless the user asked for a change, and lists each bug or risk as a separate change.
**Rationale:** The user's decision, on the evidence: E-068 fixed the refactoring request (both answers kept behaviour, 2.75 below plain to 0.75 above); the frozen bar it missed on other requests (−0.25) sat inside the noise, which E-079 later measured (the design detects about 1 point). The rule matches the standard definition of refactoring.
**Alternatives rejected:** keeping it out under the original frozen rule, whose bar the test could not resolve; a larger run to measure the cost elsewhere (about 18 samples per request).
**Revisit if:** answers start refusing changes the user asked for, or a test that can see small effects finds a cost on non-refactoring requests.

## [E-083] Decision: ship the coding examples behind a separate command, not inside `show`

_Date: 2026-12-29_

**Decision:** 28 runnable before-and-after examples live in coding-styles-brain/examples/ and print with `lookup.py example ID`; `show` adds one pointer line and does not print them.
**Rationale:** Every blind test of the coding brain (E-050 to E-080) measured `show` without examples; printing them by default would change what Claude reads before anyone knows whether that helps or crowds out the answer, which is what card text did to answers in E-036 and E-050.
**Alternatives rejected:** examples inside each card (longer `show` output for every lookup); no examples (the user asked for them).
**Revisit if:** the test of T-016 finds that examples shown with the card change Claude's code for the better; then `show` prints them.

## [E-085] Decision: reference passages are cut by code and kept local; only their manifest and fingerprints ship

_Date: 2026-12-31_

**Decision:** The writing brain's 24 reference passages are cut from the saved sources by `writing-brain/passages.py` (first and last words in `passages.tsv`, each unique in its source), checked against the source independently of the cutting, and fingerprinted (SHA-256) in `passages.lock.tsv`. The passages, sources and hand transcriptions stay on this machine; the manifest and lock ship. Sources are rebuilt by one command (`agents/researcher/findings/cite-audit/writing_sources.py`): web pages keep emphasis and asides, move Distill footnotes to a numbered list, drop citation markers and AI-generated summary panels; PDF text gets paragraphs back from blank lines, first-line indents and short last lines, and a line-end hyphen is dropped only if the joined word occurs elsewhere in the source. Mathematics and scans are transcribed from page images.
**Rationale:** The user's rule is that third-party material stays local because the repository is public, and that getting the text right matters most; text cut by code from a fixed copy cannot drift, and the lock shows any change.
**Alternatives rejected:** Copying passages by hand (drifts, and is how the emphasis was lost in R-198); shipping the openly licensed passages (11 of 24) without asking (a publishing decision for the user).
**Revisit if:** The user decides the public-domain and openly licensed passages may ship; or a passage's copy is replaced by the printed original.

## [E-085] Decision: the 11 openly licensed reference passages are published

_Date: 2026-12-31_

**Decision:** At the user's request ("Yes please!", 2026-12-31), passages whose sources are public domain or Creative Commons (Darwin; Einstein in the 1923 translation; Axler, CC BY-NC 4.0; "Zoom In", "Research Debt", Mensh and Kording, CC BY 4.0) are written by `passages.py build` to `writing-brain/passages-public/`, each with source, link, licence and the changes made; the folder's README is generated from the same table. `passages.py check` fails if any other passage appears there, or if a published file or the README is edited by hand.
**Rationale:** Each licence was read from the source itself (the page's licence link, or the book's notice); CC BY and BY-NC require attribution, a link to the licence and a note of changes, which every file carries.
**Alternatives rejected:** Publishing the 13 others (Shannon, Feynman, Knuth, Gopen and Swan, Orwell, Diátaxis): under copyright, with no licence to republish.
**Revisit if:** A source's licence changes, or the user supplies a copy under a different licence.

## [E-087] Decision: the writing brain is a reference for revising and for what sources say, not a recipe for drafting

_Date: 2026-12-31_

**Decision:** writing-brain/SKILL.md no longer tells Claude to read the cards before drafting or to run check.py as a step; its description no longer triggers on "explaining a hard idea simply" and says not to use it for drafting. Cards are used for a problem someone has named; passages and quotes for what a source actually says; check.py on request.
**Rationale:** Frozen consequence of Card 248: the user preferred plain explanations in 7 of 8 blind pairs and the brain's in none.
**Alternatives rejected:** Keeping the drafting workflow and tuning it (no evidence which part hurt; the next test, T-054, starts from the user's own criterion instead); deleting the brain (its quotes and passages are checked reference text the user asked for).
**Revisit if:** A test separates the parts (cards, check, process) and one of them helps; or T-054's story cards are tested and win.

## [E-088] Decision: the story instruction is the standing rule for explanations

_Date: 2027-01-01_

**Decision:** When Claude explains an idea to the user, or writes an explanation for readers new to it, it follows the E-088 instruction word for word: "Tell it as a short story. Open on why this idea matters and what is puzzling or unknown about it, so the reader has a question to hold. Then give the clues, the turn where the obvious view fails or the key idea lands, and an end that says what is now settled and what is not. Use only as many symbols, letters standing for numbers and worked numbers as the story needs." It is step 1 of writing-brain/SKILL.md and in the project memory. No story cards are built.
**Rationale:** Frozen consequence of Card 249: story preferred in 8 of 8 blind pairs.
**Alternatives rejected:** Story cards from sources (T-054's original plan): the instruction alone won, and cards built on a guess lost in E-087.
**Revisit if:** The worked numbers matter to the user (they did not fall); or a reader who did not ask for the style judges the same pairs.

## [E-089] Decision: one check command, run before every commit

_Date: 2027-01-01_

**Decision:** tools/check.py runs every check (descriptions, stated counts, lookups, links; the quote audits, coding examples and writing tests where their sources are on the machine) and is installed as the git pre-commit hook (`--install`; hooks are not versioned, so a new clone runs it once). In the hook, content checks always run and heavy checks run only for the brains the staged files touch. Every audit now exits non-zero on a failure. `--fix` rewrites stated card counts.
**Rationale:** The replay (E-089) shows content checks would have stopped both content slips in the history and three stale counts nobody saw; each failure names its fix.
**Alternatives rejected:** Removing counts from prose (they help a reader; a fixer keeps them true); running every audit on every commit (the system-design audit alone takes tens of seconds).
**Revisit if:** The hook's time becomes a reason to skip it with --no-verify; or a slip of a new kind appears.
