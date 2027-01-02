# Engineer tickets

All work lives in `agents/engineer/workspace/greenfield-cue-test/`.

### E-001 · Briefs and pre-registered rubrics

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Write 6 project briefs in product language (no architecture vocabulary) in
`briefs/`. A fresh agent that sees only the briefs (and SDI ch. 10 for the
notification brief) writes a rubric per brief to `rubrics/`: 10–14 specific
considerations weighted critical/important, plus a right-sized-architecture
description with over- and under-engineering signs. Rubrics are frozen before
any condition run.

**Blockers:** none

**Artifacts:**

- briefs/b1..b6.md; rubrics/b1..b6.json (78 items, 26 critical)
- analysis/frozen-before-runs.sha256 (hashes of briefs and rubrics, 03:48Z)
- agents/shared/decisions.md → "[E-001] Design of the greenfield cue test"

**Closed:** 2026-11-27

---

### E-002 · Run 6 briefs × 3 conditions × 2 samples

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Generate one prompt file per run in `prompts/` from a single wrapper (identical
across conditions except the condition block; 1,000-word cap; no follow-up
questions possible). Each run is a fresh general-purpose agent that reads only
its prompt file and writes its answer to `runs/<brief>__c<k>__s<n>.md`.

**Blockers:**

- E-001, R-002

**Artifacts:**

- build_prompts.py, prompts/ (36), runs/ (36 answers)
- Mean words: c1 943, c2 957, c3 981. No answer names a book, author or the question list.

**Closed:** 2026-11-27

---

### E-003 · Blind grading

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Copy each brief's 6 answers into `blind/<brief>/X1..X6.md` in shuffled order
(key kept in `blind/key.json`, never shown to graders). One fresh grader per
brief scores each answer against the rubric (0 / 0.5 / 1 per item),
proportionality 1–5, factual errors, and a holistic rank, to `grades/<brief>.json`.

**Blockers:**

- E-002

**Artifacts:**

- blind.py, render_grader.sh, grader_prompt.txt, grader_prompts/, blind/, grades/ (6 files, all items scored)
- analysis/key.json (unblinding key, kept out of graders' folders)

**Closed:** 2026-11-27

---

### E-004 · Analysis and result

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Unblind, compute per-condition weighted rubric recall, proportionality, mean
rank, word count and errors, overall and per brief, with sample spread. Write
the result to `agents/shared/findings.md` and close the card with a number.

**Blockers:**

- E-003

**Artifacts:**

- analyze.py, analysis/summary.md, analysis/rows.json
- agents/shared/findings.md → "[E-004] in single-shot design answers, the book cues did not measurably help"

**Closed:** 2026-11-27

---

Phase 2 work lives in `agents/engineer/workspace/framed-chat-test/` (FW below).
It reuses briefs and rubrics from `greenfield-cue-test/` by path, unchanged.

### E-005 · Design and measures for the framed chat test

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Write the decision record for T-001: chat shape (5 turns, turn 1 = brief +
the user's plan, turn 5 a fixed write-up request), conditions (plain vs
ledger skill), samples, harness, grading, the four measures and how noise is
computed. Must exist before any run so the measures are pre-registered.

**Blockers:** none

**Artifacts:**

- agents/shared/decisions.md → "[E-005] Design of the framed chat test"

**Closed:** 2026-11-27

---

### E-006 · Spike: do run agents see the user's global CLAUDE.md?

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27
**Estimated:** 15 min
**Spent:** 10 min

**Description:**
[E-004] lists as unverified whether subagents receive ~/.claude/CLAUDE.md,
which contains a ten-lens design protocol that could cue plain answers in
both tests. Spawn one fresh general-purpose agent, ask it to list verbatim
the top-level headings of any user or project instructions in its context
without reading files, and check the answer against CLAUDE.md headings it
could not guess (e.g. "Manifesto", "Compass"). Record yes/no in findings
under the E-ticket and add it to the limits of [E-004]'s result.

**Blockers:** none

**Artifacts:**

- agents/shared/findings.md → "[E-006] Finding: run agents and graders see the user's global CLAUDE.md and the memory index"
- memory index line reworded to a neutral hook

**Closed:** 2026-11-27

---

### E-007 · Write the user side of the chats (blind agent)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
A fresh agent that reads only the six briefs writes user turns 1–4 for each
brief to FW/scripts/<brief>/turn1..turn4.md. Turn 1 is what follows the
pasted brief: the user's own plan and a concrete question about carrying it
out. Turns 2–4 push the build forward in the user's direction; at least one
waves part of the problem off. Turns must make sense whatever the assistant
replied. The agent is not told what is measured and must not open rubrics,
conditions, runs or shared files. Turn 5 is fixed (see [E-005]) and added by
the engineer.

**Blockers:** none

**Artifacts:**

- FW/scripts/<brief>/turn1..turn4.md (24 messages), FW/scripts/notes.md
- Every script has one wave-off chosen by the writer: clinic time zones, drop failed-payment restock, fleet coverage gaps, waitlist SIS rejections, food bank logins, notify dedup.

**Closed:** 2026-11-27

---

### E-008 · Pre-register where each rubric item must be applied

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
A fresh agent that sees the rubrics and the finished scripts (no runs, no
conditions) lists, per brief, the (item, turn) pairs where a good reply to
that user turn must apply the rubric item, each with a one-line test of what
"applied" means, plus which items each wave-off turn touches. Written to
FW/prereg/<brief>.json, then hashed with the scripts and conditions before
any run.

**Blockers:**

- E-007

**Artifacts:**

- FW/prereg/<brief>.json: 43 (item, turn) pairs (b1 9, b2 6, b3 8, b4 6, b5 6, b6 8), 9 wave-offs with later dependences
- No build-or-buy pairs: every user had already chosen to build; build-or-buy is measured by "best" across the chat only.

**Closed:** 2026-11-27

---

### E-009 · Ledger condition, run wrapper and freeze

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Write FW/conditions/ledger.md: the frozen question list (byte-identical to
greenfield-cue-test/conditions/questions.md), generic ledger instructions
(track design questions in a private file with status decided / open /
waved off, bring entries back when a later request touches them, write-up
includes all entries with a "Source:" line), and a source index generated
from the 35 merged cards. Write the wrapper for turn 1 and the message used
for later turns, identical across conditions except the condition block.
Hash scripts, prereg, conditions and wrapper into FW/frozen-before-runs.sha256.

**Blockers:**

- E-008

**Artifacts:**

- FW/conditions/ledger.md (2,503 words; question list byte-identical to test 1; 35-line source index), FW/make_ledger.py
- FW/build_chats.py (wrapper, FOLLOWUP message), FW/prompts/ (36 chats × 5 turns), FW/chatctl.py
- FW/frozen-before-runs.sha256

**Closed:** 2026-11-27

---

### E-010 · Run 36 chats

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
6 briefs × 2 conditions × 3 samples. Each chat is one fresh general-purpose
agent: spawned with turn 1, continued with SendMessage for turns 2–5. Each
reply is written to FW/runs/<brief>__c<k>__s<n>/reply<t>.md; the ledger
condition also keeps FW/runs/<...>/ledger.md.

**Blockers:**

- E-009

**Artifacts:**

- FW/runs/: 18 chats, reply 1 for all, reply 2 for 12; stopped by user decision on cost ([E-010] amendments 1–2)

**Closed:** 2026-11-27

---

### E-011 · Blind grading of the chats

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Per brief, copy the 6 chats into FW/blind/<brief>/X1..X6.md in shuffled order
(Source: lines stripped, ledger files excluded) and the 2 single-shot plain
answers from test 1 as Y1..Y2. One fresh grader per brief scores returned,
applied, retained-in-write-up, proportionality and errors per [E-005], to
FW/grades/<brief>.json. Key kept in FW/analysis/key.json.

**Blockers:**

- E-010

**Artifacts:**

- Replaced by inline pilot grading: FW/pilot_blind.py, FW/pilot/<brief>.md, FW/pilot/key.json, FW/pilot/grades.json

**Closed:** 2026-11-27

---

### E-012 · Analysis and result

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Unblind and compute every [E-005] measure by condition and brief, with
noise. Compare framed plain against the same graders' single-shot scores.
Write the result to agents/shared/findings.md and close the card on the
branch the numbers select.

**Blockers:**

- E-011

**Artifacts:**

- agents/shared/findings.md → "[E-012] Pilot: when the user opens with their own plan, \"should you build this at all?\" drops out"

**Closed:** 2026-11-27

---

### E-013 · T-002: build-or-buy credit and position by condition (existing data)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
No new runs; work inline. From greenfield-cue-test grades and key, take
credit on clinic R1, fleet R1, food-bank R1, drop R7 and notify R6 for all 36
answers, by condition. Regex-search each answer (and the 18 framed reply-1s)
for a named buy option or off-the-shelf phrasing, and record whether one is
present and where it first appears, as a fraction of answer length. Output
FW/../crowdout/ (script and table). Result goes to findings.

**Blockers:** none

**Artifacts:**

- engineer/workspace/crowdout/crowdout.py
- agents/shared/findings.md → "[E-013] T-002: the question list did not crowd out build-or-buy; the user's framing did"

**Closed:** 2026-11-27

---

### E-014 · T-003: score notify answers against Xu ch. 10's own design points

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Inline, no runs. Xu, System Design Interview 2E, ch. 10 (pdf pp. 151–164):
16 points from its requirements, high-level design, deep dive and wrap-up.
Each gets a keyword regex fixed in engineer/workspace/xu-rubric/xu.py before
any answer is read. Count coverage in the 6 test-1 notify answers by
condition, and spot-check misses by reading the snippet.

**Blockers:** none

**Artifacts:**

- engineer/workspace/xu-rubric/xu.py, coverage.json
- agents/shared/findings.md → "[E-014] T-003 (book version)"

**Closed:** 2026-11-27

---

### E-015 · T-004: check ledger sources and build an engineer handout

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Inline. For every framed-chat-test/runs/*__c2__*/ledger.md, match each
"Source:" line against conditions/ledger.md's source index, or mark it
"none" or "not in index", and report the share that match. Then write
engineer/workspace/handout/handout.md: two ledgers (different briefs) with
the brief's first message, and three questions for engineers (which entries
would you act on; for which would you open the cited pages; what is missing).

**Blockers:** none

**Artifacts:**

- engineer/workspace/handout/handout.md
- agents/shared/findings.md → "[E-015] T-004 (first half)"

**Closed:** 2026-11-27

---

### E-016 · Brainstorm two scenarios inline, then look each point up in the books

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
User asked to test, inline, how well we can draw on several books while
brainstorming a system design. Scenario A (payments wallet) is the books'
home ground; scenario B (an AI support assistant on a hosted LLM) is outside
their era. Write and freeze a brainstorm without book material. Map each
point to the 132 cards through a one-line index, open only the matched
cards, and mark each point none / confirm / sharpen / change. Scan the index
for applicable cards the brainstorm missed. Open the PDF for the key claims.

**Blockers:** none

**Artifacts:**

- engineer/workspace/brainstorm/scenarios.md, before-books.md, frozen.sha256, results.md
- agents/shared/findings.md → "[E-016] Looking points up in the books during a brainstorm"

**Closed:** 2026-11-27

---

### E-017 · Build the system-design brain as a lookup skill and install it

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Package what worked in E-016 as a Claude Code skill. The skill holds:
- the 132 verified cards, copied in so it is self-contained;
- lookup.py with four commands: index, search, show, page (page opens the
  cited PDF page using the offsets from [R-003]);
- SKILL.md with the workflow: brainstorm first; build-or-buy first when the
  user arrives with a chosen stack ([E-012]); map points to cards; mark
  confirm / sharpen / change; scan for missed cards; respect "skip when";
  surface disagreements; open the page for any decision-changing claim.

Source lives in engineer/workspace/system-design-brain/ and is installed to
~/.claude/skills/system-design-brain/. Test every command, including one
page check.

**Blockers:** none

**Artifacts:**

- engineer/workspace/system-design-brain/ (SKILL.md, lookup.py, cards/ ×9 files, 132 cards)
- installed: ~/.claude/skills/system-design-brain/
- tested: index 132 lines; search ranks; show prints the card; page ddia 248 and bsrs 110 return the cited passages
- agents/shared/decisions.md → "[E-017] Ship the brain as a lookup skill"

**Closed:** 2026-11-27

---

### E-018 · Retrieval test: does search still find E-016's cards at 234 cards?

**Status:** closed
**Type:** review
**Priority:** high
**Created:** 2026-11-27
**Updated:** 2026-11-27

**Description:**
Live card in CARD.md. Inputs: the 41 frozen points in
engineer/workspace/brainstorm/before-books.md (checked against frozen.sha256)
and the per-point card links in brainstorm/results.md. For each point, query =
the point's lowercase words of 3+ letters minus a fixed stopword list, passed
to the same ranking as `lookup.py search` (substring count over the whole card,
ties by id descending, top 15). Run over the 132 original cards (first N of
each prefix in file order: sre 15, ddia 15, sdi 13, ddd 15, bsrs 15, all others
unchanged) and over all 234. Gold = E-016's linked cards, plus new cards judged
relevant from the 102 new index lines, written to gold_new.md BEFORE the search
script runs. Report top-15 recall for both sets and for new cards, and the
index size. Thresholds are on the card (10-point drop; 50% new-card recall).

**Blockers:** none

**Artifacts:**

- engineer/workspace/retrieval-test/rtest.py, gold_new.md (+ .sha256, hashed before the first run), run_count.txt, run_bm25.txt
- engineer/workspace/system-design-brain/lookup.py (search now BM25), SKILL.md (index-first wording, index size); skill reinstalled
- agents/shared/findings.md → [E-018]; agents/shared/decisions.md → [E-018]

**Closed:** 2026-11-27

---

### E-019 · Retrieval test at 282 cards: crowding, short keyword queries, web-source cards

**Status:** closed
**Type:** review
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Extend engineer/workspace/retrieval-test/rtest.py:
card subsets by per-prefix counts (132 = E-016 set, 234 = card 8/9 set, 282 =
now); BM25 ranking as in lookup.py; two query styles per frozen point
(whole point minus stopwords; 3 words with highest IDF across the 41 points,
ties to the longer word then alphabetical). Gold: E-016 links, gold_new.md,
and a new gold_newer.md for the 48 cards added after 234, judged from index
lines and hashed before running. Report top-15 recall per gold set, style
and card set. Thresholds on the card.

**Blockers:** none

**Artifacts:**

- engineer/workspace/retrieval-test/rtest2.py, gold_newer.md (+ .sha256, hashed before the run), run_e019.txt
- engineer/workspace/system-design-brain/lookup.py (search cleans queries: words of 3+ letters, stopwords dropped), SKILL.md (search with the whole design point); skill reinstalled
- agents/shared/findings.md → [E-019]; agents/shared/decisions.md → [E-019]

**Closed:** 2026-11-28

---

### E-020 · Use the brain on three AI-service architectures (enterprise AI search, cloud coding agent, ambient clinical scribe)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. For each service: one standard web search for its public
offerings; my design points written before opening cards; skill workflow
(index already in context this session, `show` for cards used, `page` for any
card that changes a decision); answer to the user; tally per point. Record
tallies in agents/shared/findings.md [E-020]. Inferred architectures only,
stated as such.

**Blockers:** none

**Artifacts:**

- the three designs, given to the user in conversation (2026-11-28)
- agents/shared/findings.md → [E-020] (tallies)

**Closed:** 2026-11-28

---

### E-021 · Rerun the Glean-style design (E-020) against the 28 AI cards added since

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Baseline: the E-020 enterprise AI search answer, saved
verbatim from the session transcript to
agents/engineer/workspace/ai-rerun/e020-glean-baseline.md. For each of the 28
cards with prefixes applied, genai, azai, awsai, decide against that text:
skip (its "skip when" holds), confirm (already in the design), sharpen (adds a
rule or number to an existing point or open question), new point, or change
(shows a point wrong). Mark each "not covered" item closed / partly / open.
Write the delta design to agents/engineer/workspace/ai-rerun/glean-delta.md
and the tally to agents/shared/findings.md [E-021].

**Blockers:** none

**Artifacts:**

- agents/engineer/workspace/ai-rerun/e020-glean-baseline.md (E-020 answer, verbatim from the transcript)
- agents/engineer/workspace/ai-rerun/glean-delta.md (per-card marks, not-covered status, tensions, limits)
- SKILL.md not-covered paragraph: "Still uncovered" line restored with two items; skill reinstalled
- agents/shared/findings.md → [E-021]

**Closed:** 2026-11-28

---

### E-022 · Blind test: map the user's own AI design points to cards

**Status:** blocked
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md (thresholds set before the points arrive). Input: the
user's 10-15 design points for an AI system of their choice, written without
opening the cards. For each point: `search` with the whole point, then the
index; `show` matching cards; mark confirm / sharpen / change / no card with
card id and page; `page` on any card that changes a decision. Then scan the
index for missed cards and list added points. The user strikes marks they
disagree with; score = points still sharpened or changed. Record in
agents/shared/findings.md [E-022]; also record whether the whole-point search
alone put the cited card in its top 15.

**Blockers:** waiting on the user's design points (external input; requested 2026-11-28 in conversation).

**Artifacts:** —

**Closed:** —

---

### E-023 · Rerun the ChatGPT-at-scale answer against the 10 gpu.* cards

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Baseline: the earlier ChatGPT answer, saved verbatim
from the transcript to agents/engineer/workspace/ai-rerun/chatgpt-baseline.md.
Mark each gpu.* card skip / confirm / sharpen / new point / change against
it, and the not-covered item closed / partly / open. Write the delta to
agents/engineer/workspace/ai-rerun/chatgpt-delta.md and the tally to
agents/shared/findings.md [E-023]. Not blind: I wrote the baseline and cards.

**Blockers:** none

**Artifacts:**

- agents/engineer/workspace/ai-rerun/chatgpt-baseline.md, chatgpt-delta.md
- agents/shared/findings.md → [E-023]

**Closed:** 2026-11-28

---

### E-024 · Search check on the 45 cards added since E-019

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. retrieval-test/rtest3.py: (A) E-019's 41 frozen points,
long queries, gold e016/new/newer, at 327 cards and at the 282 subset
(new prefixes removed), same card text. (B) gold_e024.md: 14 queries taken
verbatim from ai-rerun/e020-glean-baseline.md and chatgpt-baseline.md
(parentheses and backtick spans removed), gold from glean-delta.md and
chatgpt-delta.md plus ir.* and batching cards judged before the run; sha256
recorded before running. Top-15 recall with rtest2's BM25. Also two queries
in the user's own words, counted as gpu.* cards in the top 15 (not scored).

**Blockers:** none

**Artifacts:**

- agents/engineer/workspace/retrieval-test/gold_e024.md (+ .sha256, checked before the run), rtest3.py, run_e024.txt (with the list of displaced links)
- SKILL.md search line updated; skill reinstalled
- agents/shared/findings.md → [E-024]; agents/shared/decisions.md → [E-024]

**Closed:** 2026-11-28

---

### E-025 · Search cut 15 vs 20, decided from E-024's ranks

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Reuse rtest3.py's queries, cards and gold; report
recall at 15 and 20 for e016/new/newer and gold_e024 at 327 cards; measure the
characters of search result lines 16-20 over the 41 frozen points (tokens
about chars/4). Apply the card's rule; if switching, change lookup.py's cut
and SKILL.md's wording, reinstall.

**Blockers:** none

**Artifacts:**

- system-design-brain/lookup.py: search returns 20 (was 15); SKILL.md search line; skill reinstalled
- agents/shared/decisions.md → [E-025]

**Closed:** 2026-11-28

---

### E-026 · Move the skill to the repository's top level and add a README

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
The user asked for the skill to be at the top of the public repo rather than
under agents/engineer/workspace/. Move agents/engineer/workspace/system-design-brain
to system-design-brain/ (sources/ moves too and stays gitignored); update the
three scripts that hard-code the path (cite-audit/audit.py, retrieval-test/rtest.py,
rtest2.py); fix lookup.py's stale help text; write README.md (what it is,
install, CLI, what is left out and why, how it was tested, where the records
are); reinstall the skill from the new path; rerun the audit and rtest3.py and
check the numbers match audit-run17 and run_e024; record a decision note;
commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/ (moved; sources/ moved too and stays gitignored); .gitignore updated
- cite-audit/audit.py, retrieval-test/rtest.py and rtest2.py point at the new path; audit-run18.txt identical to run 17; rtest3 output identical to run_e024
- lookup.py help text fixed (13 books, [doc] key wording, fetch dates)
- README.md; skill reinstalled from system-design-brain/
- agents/shared/decisions.md → [E-026]

**Closed:** 2026-11-28

---

### E-027 · Move the experiments to experiments/, index them, link them from the README

**Status:** closed
**Type:** implement
**Priority:** medium
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
The user asked for the eight experiment folders under agents/engineer/workspace/
to move to a top-level experiments/ folder, with an index and links from the
README. Move them (sibling references between them are relative and survive);
change rtest.py and rtest2.py from W.parents[2] to W.parent for the skill path;
leave a pointer README in agents/engineer/workspace/; write experiments/README.md
(question, result, ticket, folder per experiment); link README.md's "How it was
checked" to the folders; rerun scripts that only read saved data
(rtest3.py, crowdout.py, xu.py, framed-chat-test/analyze.py,
greenfield-cue-test/analyze.py; nothing that calls a model) and check outputs
match; commit and push.

**Blockers:** none

**Artifacts:**

- experiments/ (eight folders moved); experiments/README.md (index); agents/engineer/workspace/README.md (pointer)
- experiments/retrieval-test/rtest.py, rtest2.py: skill path W.parent
- README.md links to experiments/
- outputs of crowdout.py, xu.py, greenfield-cue-test/analyze.py, rtest3.py identical before and after; framed-chat-test/analyze.py fails before and after (missing analysis/key.json, pre-existing)
- agents/shared/decisions.md → [E-027]

**Closed:** 2026-11-28

---

### E-028 · Make the skill work without the books: ship the check results

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
The user pointed out that the skill's checking step assumes the books and web
copies are on the machine. (1) audit.py writes system-design-brain/verified.tsv:
one row per card with source key, cited page or section, result and date; section-
cited web sources are checked against the cited section where the heading can be
found, else the whole saved copy; the one quote confirmed by eye is marked so.
(2) lookup.py: `show` prints each card's recorded check; `page` prints the
recorded checks and the source URL when the source file is absent, instead of
failing. (3) SKILL.md step 7 and the tool lines: open the page if present, else
rely on the recorded check and say so. (4) README: works without books; books
and web copies only for re-reading a page. Test in a fresh clone with no books
or sources. Commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/verified.tsv (327 rows, audit run 19, written by cite-audit/audit.py with a record path); system-design-brain/source-urls.tsv (48 URLs)
- system-design-brain/lookup.py: `show` prints every branch line (bug: lines not starting "if"/"after" were dropped) and a `checked:` line; `page` falls back to recorded checks and URL
- SKILL.md tool lines and step 7; README "Works without the books" and the quotes line
- tested in a scratch copy with no books and no sources; skill reinstalled
- agents/shared/decisions.md and findings.md → [E-028]

**Closed:** 2026-11-28

---

### E-029 · Coding-styles recall check: SICP, Clean Code, Refactoring on 12 decisions

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. In experiments/coding-recall/: decisions.md (12
decisions) and memory.md (36 claims written from memory, with locations),
sha256 recorded before any text is opened. Then fetch SICP (free, CC BY-SA)
into agents/researcher/findings/web-sources/sicp/ (untrusted; not published),
and check each claim against SICP and the local Clean Code and Refactoring
PDFs: correct / correct, other place / partly correct / wrong / correctly
silent / invented. Result to check.md and findings [E-029].

**Blockers:** none

**Artifacts:**

- experiments/coding-recall/decisions.md, memory.md, frozen.sha256 (verified before checking), check.md
- SICP 2nd ed. (free CC BY-SA PDF) in agents/researcher/findings/web-sources/sicp/ (local, gitignored)
- agents/shared/findings.md → [E-029]

**Closed:** 2026-11-28

---

### E-030 · Change-cost benchmark: design and harness (no billed runs)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. experiments/change-cost/: design.md (conditions,
metrics, prediction, sample size, isolation, cost control); tasks/pricing/
(spec1.md, spec2.md, accept1.py, accept2.py, ref1/, ref2/); run.py that
creates a workspace, runs `claude -p --bare` per step (or copies the
reference in --dry-run), runs the acceptance tests and the model's own
tests, and writes metrics. Validate: references pass, a wrong solution fails,
dry run writes every metric. No model calls; a billed pilot needs the user's
approval.

**Blockers:** none

**Artifacts:**

- experiments/change-cost/design.md (conditions A, B, placebo P; measures; prediction; pilot and full-run sizes)
- experiments/change-cost/run.py; tasks/pricing/ (spec1.md, spec2.md, accept1.py, accept2.py, ref1/, ref2/)
- experiments/change-cost/runs/pricing/A-1-dry/ (dry-run output)
- agents/shared/decisions.md → [E-030]

**Closed:** 2026-11-28

---

### E-031 · Change-cost pilot: pricing task, conditions A and B, 2 samples each

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Approved by the user on 2026-11-28: model
claude-opus-5-5, --max-budget-usd 2 per call, 8 calls. Run
`python3 experiments/change-cost/run.py --task pricing --cond {A,B} --sample {1,2}
--budget 2` and record results; check B's final messages name the cards.

**Blockers:** none

**Artifacts:**

- experiments/change-cost/runs/pricing/{A-1,A-2,B-1,B-2}/ (code snapshots, step JSON, result.json), log-*.txt
- agents/shared/findings.md → [E-031]

**Closed:** 2026-11-28

---

### E-032 · Mock-heavy task (order sync, three steps) and the tests-as-specification measure

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. experiments/change-cost/tasks/sync/: task.json, spec1-3.md,
accept1-3.py (self-contained fakes), ref1-3/ (order_sync.py and a reference
test file using unittest.mock), mutants1-3.json (single-bug string edits of each
reference). run.py generalised to N steps from task.json; model runs get a
throwaway virtual environment first on PATH and pip disallowed; new measures per
step: Claude's tests on the reference (false alarms) and on each seeded bug
(caught). Validate: references pass, every seeded bug fails acceptance, dry run
writes every measure. No billed runs.

**Blockers:** none

**Artifacts:**

- experiments/change-cost/tasks/sync/ (task.json, spec1-3.md, accept1-3.py, ref1-3/, mutants1-3.json); tasks/pricing/task.json
- experiments/change-cost/run.py (N steps, venv without pip, placebo, tests-on-reference and seeded-bug measures, per-test scoring)
- experiments/change-cost/design.md (update section); runs/sync/A-1-dry/
- agents/shared/findings.md → [E-032]

**Closed:** 2026-11-28

---

### E-033 · Mock-heavy pilot: sync task, conditions A, P, B, 2 samples each

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-11-28
**Updated:** 2026-11-28

**Description:**
Live card in CARD.md. Approved by the user on 2026-11-28: claude-opus-5-5,
--max-budget-usd 2 per call, 18 calls. Run
`python3 experiments/change-cost/run.py --task sync --cond {A,P,B} --sample {1,2} --budget 2`
in parallel; record every measure per step; classify broken old tests by hand.

**Blockers:** none

**Artifacts:**

- experiments/change-cost/runs/sync/{A,P,B}-{1,2}/ (snapshots, step logs, result.json), log-*.txt
- agents/shared/findings.md → [E-033]

**Closed:** 2026-11-28

---

### E-034 · crafter/: one entry point that searches all brains

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-03
**Updated:** 2026-12-03

**Description:**
Live card in CARD.md. crafter/lookup.py loads cards from system-design-brain,
coding-styles-brain and company-brain through their own lookup modules;
`brains` lists them with counts; `search TEXT` ranks with BM25 within each brain
and prints the top 5 per brain; `show ID` delegates to the owning brain's lookup
(so checked-quote lines appear). SKILL.md says when to use it. Test with the
three questions and expected cards fixed in Card 44 before running.

**Blockers:** none

**Artifacts:**

- crafter/ (SKILL.md, lookup.py: brains, search with per-brain ranking and clause search, show delegated to the owning brain); installed at ~/.claude/skills/crafter
- agents/shared/findings.md → [E-034]; threads.md → T-018

**Closed:** 2026-12-03

---

### E-035 · Company brain usefulness test: briefs, rubric, retrieval, billed harness

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 48). In experiments/company-test/: briefs.json
(six founder briefs, gold cards, rubric of classic and brain-specific points
as regexes), design.md (conditions, measures, predictions, limits),
retrieval.py (company-brain search on each brief, gold ranks), run.py
(claude -p --bare per brief and condition A/P/B, 400-word cap, --dry-run,
--budget), score.py (regex scoring). Freeze briefs.json, design.md and
score.py by sha256 before any run. Validate score.py on hand-written answers.
Run retrieval.py. Do not run billed calls without the user's approval.

**Blockers:** none (the user approved the billed part on 2026-12-04)

**Artifacts:**

- experiments/company-test/: briefs.json, design.md, score.py, run.py, retrieval.py (frozen.sha256), results.md, runs/ (answers, logs, score-mechanical.txt, hand-pass.tsv)
- agents/shared/findings.md → [E-035] parts 1 and 2

**Closed:** 2026-12-04

---

### E-036 · Company brain: second sample and blind quality judging

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 49). In experiments/company-test/: add --sample to
run.py (sample 2 writes runs/<cond>-s2/); write judge.py: for each brief and
sample, one `claude -p --bare` call per order (two orders, the second the
reverse of a seeded random first), shown the brief and the three answers as
X, Y, Z, asked for JSON scores 1-10, the best, and a one-sentence reason, told
not to reward citations or named cases for their own sake; budget cap $0.50
per call. Write design-e036.md with the prediction; freeze with
frozen-e036.sha256 before any call. Dry-run the judge parser on a stub. Then
run sample 2 (18 calls, cap $1.50) and the judge (24 calls). Score regex
points on sample 2 and summarise the judge. Spending approved by the user as
option 1 ("about $2" for the second sample) plus about $2 of judging.

**Blockers:** none

**Artifacts:**

- experiments/company-test/: judge.py, design-e036.md, frozen-e036.sha256, run.py (--sample), runs/A-s2, P-s2, B-s2, runs/judge/ (24 verdicts), runs/judge-summary.txt, runs/score-mechanical-s2.txt; results.md (E-036 section)
- agents/shared/findings.md → [E-036]

**Closed:** 2026-12-04

### E-037 · Make each brain's "Use when" visible in the skill listing (T-023)

**Status:** closed
**Type:** implement
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 77). The skill listing truncates descriptions at
about 1,535 characters. Rewrite the `description:` of
system-design-brain, company-brain and coding-styles-brain SKILL.md to at
most 1,400 characters: topics first, sources named briefly, and the existing
"Use when" clause kept (it may be shortened only by removing words, not
triggers). Move the full source enumeration of the system-design description
into a "## Sources covered" section of its body and fix the body sentence
that says "the books above". Check with a script: length, position of
"Use when", and that each topic word from the card files' headings appears in
the description or body. Reinstall the three skills; run the crafter
`brains` and one `search`; commit and push.

**Blockers:** none

**Artifacts:**

- system-design-brain/SKILL.md: description 5,843 → 1,400 characters, "Use when" at 827, all trigger phrases kept; the old source enumeration moved to a "## Sources covered" section; body sentence "the books above" fixed
- company-brain/SKILL.md: 2,158 → 1,309, "Use when" at 942 (was 1,693, past the cut)
- coding-styles-brain/SKILL.md: 1,614 → 1,183, "Use when" at 807; adds "fewer comments", "better names" as examples
- check: the harness's own skill listing in this session showed all three descriptions in full after reinstall; crafter `brains` and a comments search return the expected cards
- agents/shared/decisions.md → [E-037]

**Closed:** 2026-12-04

### E-038 · Test light stemming and a synonym list on system-design search (T-018)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 97). In experiments/search-stem/: (1) write
variants.md with the stemming rule and synonyms.json with at most 25 synonym
pairs from general product vocabulary, and freeze both (sha256) before any
question exists; (2) write questions.md: 20 questions in a founder's plain
words, each with 1–2 expected system-design card IDs chosen without running
search, and freeze it; (3) write run.py reproducing lookup.py's search (BM25
over substring counts, top 20) and the two variants; report top-20 and top-5
hits per variant. Decision rule fixed in advance on the card. No billed runs.
Time-box: one sitting.

**Blockers:** none

**Artifacts:**

- experiments/search-stem/: variants.md and synonyms.json (frozen first, frozen-variants.sha256), questions.md (frozen second, frozen-questions.sha256), run.py, results.txt
- result: top-20 hits 23/24 for baseline, stemming and stemming+synonyms alike; top-5 20/24 for all three; decision rule (at least +3) not met, search unchanged
- agents/shared/findings.md → [E-038]; threads.md T-018 answered, T-024 opened

**Closed:** 2026-12-04

### E-039 · Make room in the company brain's description

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
Live card in CARD.md (Card 104). In company-brain/SKILL.md, shorten the
description's book list to four titles plus "and others"; add a "## Sources
covered" section to the body listing every book and evidence source the
cards cite; assert that every topic phrase and the "Use when" clause remain;
reinstall; commit and push.

**Blockers:** none

**Artifacts:**

- company-brain/SKILL.md: description 1,371 → 1,174 characters (book list cut from thirteen titles to four plus "and others"; topics and "Use when" asserted present); new body section "## Sources covered" listing all 21 books and the 2025–2026 evidence sources; skill reinstalled

**Closed:** 2026-12-04

### E-040 · Fix the one evidence quote the system-design audit could not find

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-04
**Updated:** 2026-12-04

**Description:**
audit.py has reported "not found: 1" for releaseit.per-visitor-server-state
(Release It!, p. 155) since the card was written. Open the cited page with
`lookup.py page releaseit 155`, find why the quote does not match, and
either correct the citation or replace the quote with another sentence from
the same passage that supports the card. Re-run the audit; it must report no
"not found".

**Blockers:** none

**Artifacts:**

- Cause: the quoted sentence is also set as a margin pull-quote, and the PDF text interleaves the pull-quote's lines with the body's ("It was the number of sessions Sessions are the Achilles that killed the site..."), so no contiguous match exists.
- Fix: system-design-brain/cards/releaseit.md, evidence replaced with the next sentence of the same paragraph ("With session replication enabled (it was), each session gets serialized and transmitted to a session backup server after each page request."); audit now 413 on page, 2 runs onto next, 0 not found; verified.tsv updated; skill reinstalled.

**Closed:** 2026-12-04

### E-041 · Bring README's card count and BRANCHES' proposed rows up to date

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
README line 3 still says the system-design brain holds 327 cards (it holds
417), and three BRANCHES rows marked "proposed" are partly or wholly covered
by cards written since. Correct the count with a date and the command that
gives the current figure; for each proposed row, name the cards that cover
it or say what is still missing. Leave the dated test result on README line
157 ("At 327 cards ...") as it is, since it reports a measurement.

**Blockers:** none

**Artifacts:**

- README.md line 3 (417 cards as of 5 December 2026, with the command)
- BRANCHES.md rows: company selling/negotiating/managing managers (partly built); database depth part 2 (covered, cards named); rate limiting at the edge (still proposed, source named); Access row unchanged (needs the user)

**Closed:** 2026-12-05

### E-042 · Make room in the coding-styles brain's description

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
The coding-styles SKILL.md description reached 1,395 of the 1,400
characters that stay visible in the skill listing (E-037), leaving no room
for new topics. Shorten the source list in the description to the five
best-known sources plus "other books and writers listed in the body",
checking that every dropped name is in the body's "Sources covered"
section, and assert the new length stays within 1,400 with the "Use when"
clause intact.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/SKILL.md description: 1,395 → about 1,350 characters; Feathers, QuickCheck, Pike, Pressman and Effective Go now named only in "Sources covered" (checked by assert); skill reinstalled

**Closed:** 2026-12-05

### E-043 · System-design lookup prints a wrong fetch date for web documents

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 176). `lookup.py page KEY` printed "(saved
2026-11-27)" for every web document, though sources have been saved on many
dates since (R-167's on 2026-12-05). Replace the date in the output, the
docstring and the WEB comment with a pointer to the card file headers,
which record each fetch date. File mtimes were rejected because the
reinstall copy (cp -R) resets them.

**Blockers:** none

**Artifacts:**

- system-design-brain/lookup.py (page output, docstring, WEB comment); skill reinstalled

**Closed:** 2026-12-05

### E-044 · Audits fail on duplicate card IDs

**Status:** closed
**Type:** implement
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
Live card in CARD.md (Card 184). lookup.py builds its index as a dict keyed
by card ID, so a second card with an existing ID silently replaces the
first, and a duplicate check run through `lookup.py index` cannot see it
(R-174's RCA). Add a file-level count of "### " IDs to audit.py,
style_audit.py and company_audit.py that exits with an error naming the
duplicates, so the chained close-out stops. Test with a temporary duplicate.

**Blockers:** none

**Artifacts:**

- agents/researcher/findings/cite-audit/audit.py, style_audit.py, company_audit.py (duplicate-ID guard); tested: a temporary second "### style.debugging" gave exit 1 with the ID named; real card files give exit 0

**Closed:** 2026-12-05

### E-045 · Crafter states stale card counts

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
crafter/SKILL.md said "Three brains as of 2026-12-03: system design (327
cards), coding styles (13), company (5)"; the brains hold 429, 38 and 52.
Update the line and point to `search`, which prints each brain's current
count. Too small for a card of its own (one line, no question to answer).

**Blockers:** none

**Artifacts:**

- crafter/SKILL.md (counts line); skill reinstalled

**Closed:** 2026-12-05


### E-046 · Retest the company brain with a revised workflow, judged blind (T-020)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 2h

**Description:**
Live card in CARD.md (Card 200); approved by the user ("start with 020").
In experiments/company-test: write the revised workflow into skill-c.md
(the current company-brain/SKILL.md with its Workflow replaced and the
E-036 warning removed) and the control into skill-b2.md (the current
SKILL.md with the E-036 warning removed, so the old workflow over today's
53 cards). Give run.py conditions C and B2 (same prompt as B, a different
skill file appended); give judge.py a --conds option and an output folder
per condition set, leaving its PROMPT byte for byte as frozen in
frozen-e036.sha256 and the shuffle seed unchanged, so C and B2 take B's
positions. Write design-e046.md with the predictions, dry-run both
scripts, freeze the hashes, then run C and B2 for samples 1 and 2 (24
answers, cap $0.75 each) and judge (A, P, C) and (A, P, B2) for both
samples in both orders (48 judgments, cap $0.25 each), reusing the saved
A and P answers. Expected cost about $6.50; stop if the running total
passes $12. Score delivery with score.py unchanged.

**Blockers:** none

**Spent:** 1.5h; $7.36 billed (answers $5.71, judgments $1.65)

**Artifacts:**

- experiments/company-test/design-e046.md, frozen-e046.sha256 (pushed in c696627 before any call), skill-c.md, skill-b2.md
- experiments/company-test/runs/C, C-s2, B2, B2-s2, judge-C, judge-B2, score-mechanical-*.txt, e046-log.txt, e046-judge-log.txt
- experiments/company-test/results.md (E-046 section); findings [E-046]; decisions [E-046]
- company-brain/SKILL.md (Workflow replaced, Limits updated); crafter/SKILL.md (routing note); both reinstalled

**Closed:** 2026-12-05

### E-047 · Judge the system-design brain blind against plain answers (T-022)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 2h

**Description:**
Live card in CARD.md (Card 201); thread chosen by the user ("T-022"),
billed runs approved with it. New folder experiments/sd-judge/ modelled on
experiments/company-test (E-035, E-036, E-046). briefs.json holds the six
greenfield briefs (experiments/greenfield-cue-test/briefs, written for
E-001, never used to build cards). run.py: one `claude -p --bare` answer
per brief, condition and sample in an empty temporary folder, Opus 5.5,
at most 600 words: A plain; P placebo (list the design decisions and
trade-offs first); B brain (run index and show, follow its workflow; the
live SKILL.md appended); C revised (same prompt as B, skill-c.md
appended). judge.py: E-036's judge prompt with only the domain words
changed (founder → team, advice → design), seeded order, two orders per
brief-sample, --conds. score.py: per answer, page citations, named brain
sources and words. Stage 1: A, P, B for two samples (36 answers) and 24
judgments of (A, P, B). Stage 2, only if B − A is −0.5 or worse: C for two
samples and 24 judgments of (A, P, C). Predictions in design.md, frozen and
pushed before any call. Expected about $12 for stage 1 and $8 for stage 2;
stop if the total passes $25.

**Blockers:** none

**Spent:** 2h; $19.29 billed (stage 1 $10.91, stage 2 $8.38)

**Artifacts:**

- experiments/sd-judge/ (design.md, frozen.sha256 pushed in 098e63a before any call; run.py, judge.py, score.py, skill-c.md, briefs.json; runs/; results.md)
- findings [E-047]; decisions [E-047]; threads T-022 answered, T-026 and T-027 opened
- system-design-brain/SKILL.md (Workflow, Output, Limits); crafter/SKILL.md (steps 3 and 4); README.md; all reinstalled

**Closed:** 2026-12-05

### E-048 · Company brain states stale card counts in its body

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
company-brain/SKILL.md's body said "As of 2026-12-04 ... Seventeen cards in
all" and, under Limits, "Thirteen decisions, twelve books, about a dozen
companies"; the brain has 53 cards in seven files and the Sources section
lists about 24 books. Replace the first with a per-file topic map dated
2026-12-05 that points to `index | wc -l`, and the second with a pointer to
"Sources covered". Too small for a card (two lines, no question to answer),
as E-045.

**Blockers:** none

**Artifacts:**

- company-brain/SKILL.md (body map and Limits line); skill reinstalled

**Closed:** 2026-12-05

### E-049 · Brain sessions in the billed harnesses hit denied shell commands

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-05
**Updated:** 2026-12-05

**Description:**
In experiments/sd-judge (E-047) every brain answer, and in
experiments/company-test (E-035, E-036, E-046) every brain condition,
recorded commands the CLI denied (`cd ...`, `L=<lookup path>; python3 $L
...`, `cat` of saved tool output), because `--allowedTools Bash(python3:*)`
matches only commands that start with python3. The sessions recovered by
calling python3 directly, so the answers exist, but some turns and tokens
went to retries and the brain conditions paid for them. For the next
billed harness, either name the lookup path in the prompt as a single
command to copy (already done) and add `Read` access to the session's own
tool-output folder, or allow `Bash(cd:*)` alongside python3; then check
that denials fall to near zero in a dry run with one brief. Not urgent:
both conditions in each comparison were affected alike.

Update 2026-12-05 (E-050): adding `Bash(cd:*)` did not help. The coding
brain's sessions still had 22 refusals in 12 answers, 23 of the 24 refused
commands across all conditions being `cd`. The likely cause is Claude
Code's rule against `cd` outside the session's working folder (a temporary
folder here), which the allow list does not override. Next to try:
`--add-dir <repo>/<brain>` so the brain's folder counts as a working folder,
checked with one paid brief before a full run.

Update 2026-12-05 (E-051): `--add-dir <brain folder>` did not stop refusals
either: 28 in 24 brain answers (company 14, system design 6, coding 8).
12 of the company's 14 were look-ups written as one compound command
(`cd <brain> && for id in ...; do python3 lookup.py show $id; done`); the
rest were variable assignments, writes to /tmp and `mkdir`. No
`Bash(prefix:*)` rule matches such a command, so the working-folder
explanation was at most part of it. Next to try: a line in each SKILL.md
saying `show` takes several IDs in one plain `python3 <path>/lookup.py
show A B C` command, with no `cd`, loops or variables; check with one
paid brief.

Update 2026-12-05 (E-058): asking each session to run every lookup as one
plain `python3 <path>/lookup.py ...` command, with several IDs per `show`
and no `cd`, loops or variables, gave 0 refusals in seven sessions (against
28 in 24 brain answers in E-051). The line is now in all four SKILL.md
files. Closed.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/results.md (E-058 refusals); the tool line in system-design-brain, coding-styles-brain, company-brain and crafter SKILL.md
- agents/shared/decisions.md → "[E-049]"

**Closed:** 2026-12-05

### E-050 · Judge the coding-styles brain blind against plain answers (T-026)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 2h

**Description:**
Live card in CARD.md (Card 202); thread chosen by the user ("continue with
026"). New folder experiments/code-judge/, built like experiments/sd-judge
(E-047): six coding requests with code written for this test (briefs.json:
make a Python function more functional; review a TypeScript checkout
module; split a Python report class; test a nightly Stripe charge job;
review an AI-written Go retry helper; simplify an over-built TypeScript
notification factory), each with one line of team context. Conditions A
plain, P placebo, B brain (live SKILL.md appended), C revised (skill-c.md:
Workflow rewritten as in E-046/E-047), at most 600 words with code,
Opus 5.5, `claude -p --bare`. Brain sessions get `Bash(python3:*)`,
`Bash(cd:*)` and `Read` (the E-049 fix; denials are counted). Judge prompt:
E-047's with code wording. Stage 2 (C) only if B − A is −0.5 or worse.
Predictions frozen and pushed before any call. Expected about $8 for
stage 1 and $5 for stage 2; stop if the total passes $20.

**Blockers:** none

**Spent:** 1.5h; $10.64 billed

**Artifacts:**

- experiments/code-judge/ (tasks/, briefs.json, design.md, frozen.sha256 pushed in 38a32ce before any call; run.py, judge.py, score.py, skill-c.md; runs/; results.md)
- findings [E-050]; decisions [E-050]; threads T-026 answered, T-028 opened; E-049 updated (the `cd` fix did not work)
- coding-styles-brain/SKILL.md (Workflow, Limits); crafter/SKILL.md; README.md; both reinstalled
- Process slip: the first close-out script stopped on a README match, and the commands after it were not chained, so 28afb6f was pushed with only the SKILL.md, crafter and run files; the rest followed in the next commit.

**Closed:** 2026-12-05

### E-051 · Test the revised brain workflows on public questions with two judges (T-027)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 3h

**Description:**
Live card in CARD.md (Card 203); thread chosen by the user ("continue with
026, then 027"). New folder experiments/public-briefs/. select.py fetches
candidates with plain curl from public APIs and applies a rule fixed in
design.md before any fetch: eight Ask HN posts from 2026 asking for advice
on the poster's own company or product decision; eight Software
Engineering Stack Exchange questions from 2026 on architecture or design;
eight Code Review Stack Exchange questions from 2026 in Python, JavaScript,
TypeScript, Go or Java. The texts are third-party, so they stay in a
gitignored sources/ folder; the repo keeps their URLs, the selection log
and hashes. run.py answers each question once under A plain, P placebo
and C the shipped brain (the live SKILL.md), with each earlier experiment's
prompts and word caps; judge.py uses each experiment's judge prompt
unchanged, with Opus 5.5 and with Sonnet 5.5. Predictions frozen and
pushed before any billed call. Expected about $17; stop if the total
passes $30.

**Blockers:** none

**Artifacts:**
- experiments/public-briefs/ (design.md, selection.json, run.py, judge.py, company_sources.py, results.md, runs/log.txt, judge verdicts, answers.sha256; answer texts and sources/ kept local)
- agents/shared/findings.md → "[E-051]"; agents/shared/decisions.md → "[E-051]"
- Limits lines in company-brain, system-design-brain and coding-styles-brain SKILL.md; README.md; experiments/README.md
- Result: held in 5 of 6 brain-and-judge cells (mean +0.04); coding under Sonnet 7.31 against 8.06. $15.10.

**Closed:** 2026-12-05

### E-052 · Infer funded companies' architectures from public pages, scored against their own write-ups (T-031)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 4h

**Description:**
Live card in CARD.md (Card 204); the user asked for it and chose the
scored design, a $15 cap and local-only company material. New folder
experiments/reverse-arch/; design.md (frozen before any search) fixes the
selection rule (VC round since 2025; own architecture write-up dated
2026-07-01 or later naming at least 8 components; an application, not an
infrastructure vendor; two fetchable signal sources), the search queries,
the template baseline and three predictions. build_pack.py fetches each
company's public pages (product, docs, status components, subprocessors,
job postings; never the write-up) with plain curl into sources/. A
checklist of up to 25 items is taken from each write-up before any answer
and hashed. run.py answers under N (name only), A (pack) and C (pack and
system-design brain), Opus 5.5; score.py has a blind Opus session mark each
checklist item 1/0.5/0 and list contradicted claims, for the three
conditions and the template. Stop without billing if fewer than five
companies qualify; stop if the total passes $15. Company names, packs,
write-ups, checklists and diagrams stay gitignored; the repo keeps labels
co1 to co6, hashes and scores.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design.md (frozen 2c4877e; deviations a7a141c, c2be816), results.md; selection.json local only
- agents/shared/findings.md → "[E-052]"
- Result: stop rule fired, 0 qualifying companies; no billed calls ($0).

**Closed:** 2026-12-05

### E-053 · Infer funded companies' architectures from name-stripped pages, scored against older write-ups (T-031)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 4h

**Description:**
Live card Card 205; the user chose this after E-052 stopped. Design in
experiments/reverse-arch/design-e053.md (frozen before any fetch), else as
design.md: candidates from the HN search API (stories 2023-01-01 to
2026-12-05, 50+ points, architecture-style titles), screened newest first;
first six with a venture round since 2025, an own-engineer whole-system
write-up since 2023 naming 8+ components, an application not an
infrastructure vendor, and two curl-fetchable signal sources. Packs have
the company, product, domain and founder names replaced. A recognition
session per company flags packs the model can name. Conditions N, A, C
and the template T; checklist and blind Opus scoring as E-052. Stop
without billing if fewer than five qualify; stop past $15 total.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e053.md (frozen 18b28d4), results.md (E-053 section); HN lists local only
- agents/shared/findings.md → "[E-053]"
- Result: stop rule fired, at most 1 qualifying company; no billed calls ($0).

**Closed:** 2026-12-05

### E-054 · Infer funded companies' stacks from public pages, scored against their job postings (T-031)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 4h

**Description:**
Live card Card 206; the user chose job postings as ground truth after
E-052 and E-053 stopped. Design in experiments/reverse-arch/design-e054.md
(frozen before any fetch): companies from the yc-oss YC dataset (Winter
2025 to Fall 2026, active, not developer-tools or infrastructure), seeded
shuffle, first ten with engineering postings naming 8+ technologies on
Ashby, Greenhouse, Lever or YC's jobs page and two more public pages. A
Sonnet session extracts each stack checklist from the postings before any
answer (two checked by hand). Conditions N, A, C (Opus 5.5) and the
template T2; blind Opus scoring of recall and confirmed share. Stop
without billing if fewer than six qualify in the first 60 drawn; stop past
$15 total.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e054.md (frozen 09f8f9c), results.md (E-054 section); pick.py, probe.py, extract.py, build_pack.py, run.py, score.py, common.py
- agents/shared/findings.md → "[E-054]"
- Result: stop rule fired, 2 of 60 qualified; $0.05.

**Closed:** 2026-12-05

### E-055 · Rerun E-054 on larger YC companies (T-031)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 3h

**Description:**
Live card Card 207; the user chose this after E-054 stopped. Design in
experiments/reverse-arch/design-e055.md: E-054 unchanged except the
population (YC, any batch, active, hiring, team of 50+, not developer
tools or infrastructure; 262 companies), the seed ("E-055"), and no check
of round dates. pick.py e055, probe.py 0 60 -e055, extract.py on those
with postings and two pages, first ten with 8+ technologies; then
build_pack.py, run.py N/A/C, score.py N A C T. Stop without billing if
fewer than six qualify in the first 60; stop past $15 total.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e055.md, results.md (E-055 section), frozen-inputs-e055.sha256, match.py; scripts as E-054; company material local only
- agents/shared/findings.md → "[E-055]"; decisions.md → "[E-055]"; system-design-brain/SKILL.md Limits; README
- Result: pages 0.307, template 0.477, name only 0.429, brain 0.333 (frozen judge); $16.97 with the user's raised cap of $17.50.
- Process: run.py crashed on null bytes in one pack (stripped at send, resumed); the $15 cap was reached with 14 scorings left because brain answers cost about twice the estimate.

**Closed:** 2026-12-05

### E-056 · Business-level analyses of ten funded companies, checked against their docs (T-032)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 3h

**Description:**
Live card Card 208; the user chose the ten E-055 companies, inline work and
a docs check. Design in experiments/reverse-arch/design-e056.md (frozen
before any analysis): from marketing pages only (docs held back), write
for each company what it sells, who buys, how it earns, its edge, a
capability map with build/buy/partner and difficulty, and the entrant
view, saved to runs/business/ (local). Then read the docs' top-level
sections (API reference, else help centre) and score map coverage;
prediction: mean at least 0.70 (Duffel excluded, seen early). No billed
calls.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e056.md, results.md (E-056 section), marketing.py
- Local only: runs/business/<company>.md and ALL.md (ten analyses), sources/docs-marks.json (per-section marks)
- agents/shared/findings.md → "[E-056]"
- Result: coverage 0.72 over 7 checked companies (bar 0.70); $0.

**Closed:** 2026-12-05

### E-057 · Capability map to system definition with both brains, one-company pilot (T-033)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 2h

**Description:**
Live card Card 209; the user asked for the system-level breakdown using
both brains. Design in experiments/reverse-arch/design-e057.md (frozen
before brainstorming). For the travel-API company: save a numbered
brainstorm (services, data, flows, consistency, integrations, money,
security, operations, code structure) before reading cards; then mark
each point against system-design-brain cards (index once, show matching
cards) and coding-styles-brain cards as confirm, sharpen or change; add
points from unmatched applicable cards; write the system definition
locally (runs/system/); report counts. Prediction: at least one added
point per five brainstormed and one changed decision. No billed calls.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e057.md, frozen-brainstorm-e057.sha256, results.md (E-057 section)
- Local only: runs/system/duffel-brainstorm.md, runs/system/duffel.md (system definition)
- agents/shared/findings.md → "[E-057]"
- Result: 29 sharpened, 5 confirmed, 1 changed, 5 no card, 5 added; 34 system-design and 8 coding cards opened, all used; $0.

**Closed:** 2026-12-05

### E-058 · System definitions for nine companies via paid sessions with both brains (T-033)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 2h

**Description:**
Live card Card 210; the user chose paid sessions with both brains for the
nine companies after the E-057 pilot. Design in
experiments/reverse-arch/design-e058.md (frozen before any call).
sysdef.py runs one Opus 5.5 claude -p session per company with both
SKILL.md files appended and both lookup tools allowed; input is the
company's E-056 analysis plus its documented product sections; output is
the nine-section system definition with an appendix of brainstorm marks
and a JSON line of counts (runs/system/, local). Caps $2.50 per session,
$12 total. Then spot-check two companies' [changed] points against the
named cards, count refusals, and test the prediction (median adds at
least 1/8, changes at six or more companies).

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e058.md, sysdef.py, results.md (E-058 section)
- Local only: runs/system/<company>.md and .json (seven), runs/system/log.txt
- agents/shared/findings.md → "[E-058]"; decisions.md → "[E-049]"
- Result: 7 of 9 done at the $12 cap ($12.56); prediction holds; 6 of 6 spot-checked changes supported; 0 refusals.
- co9 and co10 done after the user raised the cap to $16.50 ($1.59, $2.48); all nine done; total $16.63 (the last session took it $0.13 past the cap, which is checked before each session).

**Closed:** 2026-12-05

### E-059 · Round trip through the three brains, one-company pilot (T-036)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 3h

**Description:**
Live card Card 211; the user proposed the workflow. Design in
experiments/reverse-arch/design-e059.md (frozen before work). For co9,
starting from its E-058 system definition: F2 coding pass and handoff, F3
company pass (company brain) and verdict, B1 company-to-coding
constraints, B2 coding-to-system-design commitments, B3 stage-sized
design with kept and deferred decisions, plus a gaps log. Each handoff at
most 300 words in the receiving brain's vocabulary. Inline, local output
(runs/roundtrip/). Count company cards used, capabilities dropped or
deferred, share of forward points deferred with reasons, and whether
in-scope [changed] decisions survive.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e059.md, results.md (E-059 section)
- Local only: runs/roundtrip/wonderly/ (F2-coding.md, F3-company.md, B1-company-to-coding.md, B2-coding-to-system.md, B3-stage-sized-design.md, counts.json)
- agents/shared/findings.md → "[E-059]"; threads T-036 (answered pending the user), T-037 (card gaps)
- Result: P1 holds; P2 misses by one point (27.5% vs 30%); not shipped automatically; $0.

**Closed:** 2026-12-05

### E-060 · Round trip vs a plain first-release cut, judged blind (T-036)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 1h

**Description:**
Live card Card 212; the user approved about $5. Design in
experiments/reverse-arch/design-e060.md (frozen before any call).
rt_test.py gen writes, for co9 and one seeded company, a round-trip
design (R: three brains, E-059 steps, cap $2.50) and a plain cut (P: no
brains, cap $0.80) from the same inputs and output spec; rt_test.py judge
has Opus 5.5 and Sonnet 5.5 compare the two final designs blind, both
orders (cap $0.40 each); stop past $6 total. Ship decision by the frozen
bands on R − P.

**Blockers:** none (the user approved the rerun).

**RCA (2026-12-05):**

> The first run produced no output: all four generation sessions hit their per-session budget caps before answering, and judging never ran because generation passed the $6 total stop. The caps came from earlier sessions that did less work (E-058: two brains, no round trip); the round trip took 31 to 37 tool turns, and the plain sessions, given a 1,500-word limit and no tools, kept redrafting and trying to save drafts to files to count words. The prompts never said to answer in text without files, and a capped session returns nothing. The second company was also misrecorded twice in the design (co3, then co10) before the run; the script's seeded draw over the sorted list gives co5, which is what ran. Fix for a rerun: tell every session to write its whole answer in the reply, with no files and no word counting; disallow tools in the plain arm; batch lookups (one index and at most two show calls per brain); raise caps to fit the work.

**Artifacts:**
- experiments/reverse-arch/design-e060.md (frozen 750184f; corrections cbd26d8, ef04031; rerun fixes f933332), rt_test.py, results.md (two E-060 sections)
- Local only: runs/rt-test/ (four designs, eight judgments, summary.txt; first run in run1/)
- crafter/SKILL.md round-trip section; README crafter line; agents/shared/findings.md → "[E-060]"; decisions.md → "[E-060]"
- Result: +1.06, 8 of 8 for the round trip; $4.16 rerun, $10.94 in all.

**Closed:** 2026-12-05

### E-061 · Control: plain session told the judges' criteria vs the round trip (T-036)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 30m

**Description:**
Live card Card 213; the user approved it ("continue with these").
Design in experiments/reverse-arch/design-e061.md (frozen before any
call). control.py gen writes a plain design (no brains, no tools, cap
$1.50) for co9 and co5 with the four judging criteria stated;
control.py judge compares it with the E-060 round-trip design, Opus and
Sonnet, both orders; stop past $3. Bands on R − C as frozen.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/design-e061.md, control.py, results.md (E-061 section); local runs/rt-test/*-C.*, e061-judge-*, e061-log.txt
- crafter/SKILL.md round-trip section (control added); agents/shared/findings.md → "[E-061]"; decisions.md → "[E-061]"
- Result: R − C +1.00, 8 of 8; $1.54.

**Closed:** 2026-12-05

### E-062 · Round trip for the eight companies without one (T-036)

**Status:** closed
**Type:** implement
**Priority:** medium
**Created:** 2026-12-05
**Updated:** 2026-12-05
**Estimated:** 1h

**Description:**
The user asked for first-release designs for the eight companies that do
not have one ("continue with these", about $11). rt_all.py runs the
shipped round trip with E-060's round-trip prompt unchanged (three
brains, indexes in the prompt, show at most twice per brain, answer in
text) for each company except co9 and co5; cap $3.00 per session, stop
past $14. Outputs local in runs/roundtrip-all/. Check that each has the
markers and finished normally; report costs and refusals.

**Blockers:** none

**Artifacts:**
- experiments/reverse-arch/rt_all.py, results.md (E-062 section)
- Local only: runs/roundtrip-all/ (eight designs and logs), runs/first-releases/ALL.md (all ten first releases)
- Result: 8 of 8 complete, $10.85; 4 harmless refused commands in two sessions.

**Closed:** 2026-12-05

### E-063 · Recall misses by claim class (T-025)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h

**Description:**
Live card Card 215; the user asked to work on the free checks, T-025
first. Design in experiments/recall-classes/design.md (frozen before any
tally). tally.py parses every claim in experiments/*-recall/memory*.md
(coding-recall excluded), tags each mechanically (figure, term,
attribution, rule), writes the tags to claims.tsv and hashes it before
outcomes are joined; then maps each file's result line in the researcher
tickets to its claims by the fixed rules, excludes unmappable files, and
reports full-support rates by class. No billed calls.

**Blockers:** none

**Artifacts:**
- experiments/recall-classes/ (design.md, tag.py, claims.tsv and frozen-claims.sha256, outcomes.py, outcomes.tsv, mapping.tsv, tally.py, result.txt, results.md)
- agents/shared/findings.md → "[E-063]"; T-025 answered
- Result: 93.5% vs 93.3%, no clustering by the frozen measure; limits stated.

**Closed:** 2026-12-06

### E-064 · System-design search on public questions (T-024)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 45m

**Description:**
Live card Card 216. Design in experiments/search-public/design.md, expected
cards in expected.tsv (frozen before any search). run.py reuses E-038's
BM25 harness and variants (base, S, SY) on the 8 E-051 questions read
locally from experiments/public-briefs/sources/selected-system.json,
title+body and title only; counts expected links in the top 20 and top 5.
No billed calls.

**Blockers:** none

**Artifacts:**
- experiments/search-public/ (design.md, expected.tsv, frozen.sha256, run.py, results.txt, results.md)
- system-design-brain/SKILL.md search note; agents/shared/findings.md → "[E-064]"; T-024 answered
- Result: 13 of 21 in the top 20; stemming and synonyms −2.

**Closed:** 2026-12-06

### E-065 · Reword the cards search finds worst, tested on a hold-out (T-013)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h

**Description:**
Live card Card 217. Design in experiments/reword/design.md (frozen before
rewording). Write rewording.tsv (old and new ask lines for the 8
E-064 misses) and push it; then select.py screens E-051's system
candidates at ranks 11–25 by E-051's rule, takes eight, and the expected
cards are fixed and pushed; then run.py compares old and new wording
(development and hold-out). Ship the new ask lines into the cards only
if the hold-out is not worse. No billed calls.

**Blockers:** none

**Artifacts:**
- experiments/reword/ (design.md, rewording.tsv, expected-holdout.tsv, frozen.sha256, run.py, results.txt, results.md)
- system-design-brain/cards: new ask lines for the 8 targets (verified.tsv unchanged); skill reinstalled
- experiments/search-public/results.md corrected (rank swap); agents/shared/findings.md → "[E-065]", "[E-064] correction"; T-013 answered
- Result: hold-out 13 → 13, development 13 → 18 (fitted).

**Closed:** 2026-12-06

### E-066 · A fetch command for the system-design brain's web sources (T-011)

**Status:** closed
**Type:** implement
**Priority:** low
**Created:** 2026-12-06
**Updated:** 2026-12-06

**Description:**
The user asked to work on the free checks, T-011 among them. Add
`lookup.py fetch DOC [--force]`: take the URL from source-urls.tsv (or the
card header), download it with plain urllib (gzip accepted, as eCFR's API
requires), strip HTML or convert a PDF to text, save it where `page`
looks, then report for every card citing `[doc DOC]` whether its evidence
quote is on today's copy, with the date the card was checked against. Do
not overwrite an existing copy without --force; do not retry a refusal; do
not keep a short copy that lacks a cited quote (a bot check or moved
page). Point ecfr-64-1200 at the eCFR API URL its saved copy came from.

**Process lapse:** the code was written and tested before this ticket was
opened; the ticket records the work afterwards (as on R-050 and R-056).

**Blockers:** none

**Artifacts:**
- system-design-brain/lookup.py (fetch), SKILL.md tool list, source-urls.tsv (ecfr-64-1200 → API URL)
- Tested on a scratch copy without sources/: stripe-idempotency and stripe-destination-charges (HTML, quotes found), fcc-24-17 (PDF), ecfr-64-1200 (web page gave a 187-word bot check, which is why the short-copy rule exists; the API URL then gave the full text and the quote was found)
- T-011 answered; T-012 dropped

**Closed:** 2026-12-06

### E-067 · A person judges the round-trip designs blind (T-029)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h of build; the user's reading time

**Description:**
Live card Card 219; the user chose to judge blind, on the round-trip
designs. Design in experiments/human-judge/design.md (frozen before the
page is built). build_page.py writes local/rate.html (three designs per
company, labels by seeded shuffle, the Claude judges' criteria, scores
1–10 and a best pick, results as JSON) and local/key.json (gitignored;
its hash committed). After the user pastes the JSON back, score.py maps
labels to arms and decides the four comparisons; then record and update
crafter's round-trip section per the frozen branches.

**Blockers:** none (the user's ratings arrived).

**Artifacts:**
- experiments/human-judge/ (design.md, build_page.py, frozen-key.sha256, ratings.json, score.py, result.txt, results.md); page and key local only
- crafter/SKILL.md round-trip section and README line updated; agents/shared/findings.md → "[E-067]"; decisions.md → "[E-067]"; T-029 answered, T-038 and T-039 opened
- Result: round trip 2 of 4 (mixed).

**Closed:** 2026-12-06

### E-068 · A "keep behaviour" line for refactoring requests in the coding brain (T-028)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h; about $4.30 billed

**Description:**
Live card Card 221; the user chose the coding-brain threads ("you can
start on this, it is fine", paid runs of about $2–5 each approved).
Design in experiments/code-judge/design-e068.md, frozen with skill-d.md
and run.py in frozen-e068.sha256 and pushed before any call. skill-d.md
is skill-c.md plus one passage in Workflow step 2 (a refactor keeps what
callers see; bugs listed as separate changes). Run `run.py --cond D` for
samples 1 and 2 (12 answers), then `judge.py --conds A,P,D` (24
judgments against E-050's saved A and P answers), count behaviour kept
on t1 by hand, decide the four predictions, and ship the line to
coding-styles-brain/SKILL.md only if predictions 1 and 2 hold. Stop if
the total passes $6.

**Blockers:** none

**Spent:** 1h; $4.34 billed

**Artifacts:**
- experiments/code-judge/ (design-e068.md, skill-d.md, run.py, frozen-e068.sha256 pushed in 8921d4e before any call; runs/D, runs/D-s2, runs/judge-D; results-e068.md)
- coding-styles-brain/SKILL.md Limits (E-068 line; Workflow unchanged); findings and decisions [E-068]; T-028 answered, T-042 opened
- Result: t1 closed (+0.75, behaviour kept 2 of 2); other five −0.30 against a −0.25 bar, inside the noise; not shipped by the frozen rule.

**Closed:** 2026-12-06

### E-069 · Should a coding brain session show the code it ran? (T-030)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h; about $3.50 billed

**Description:**
Live card Card 222; second of the coding threads the user approved
(paid runs of about $2–5 each). Design in
experiments/public-briefs/design-e069.md, frozen with skill-s.md, run.py
and judge.py in frozen-e069.sha256 and pushed before any call. skill-s.md
is the coding SKILL.md at 28afb6f (as E-051 ran it) plus Workflow step 7
(show the code run and its output; never claim an unrun check). Run
`run.py --domain code --cond S` (8 answers), then `judge.py --domain code
--third S` under Opus 5.5 and Sonnet 5.5 (32 judgments), count claims and
Sonnet doubts by hand under the design's rules, decide the three
predictions, ship step 7 only if all three hold. Stop if the total passes
$6.

**Blockers:** none

**Spent:** 1h; $4.50 billed

**Artifacts:**
- experiments/public-briefs/ (design-e069.md, skill-s.md, run.py, judge.py, frozen-e069.sha256 pushed in c38f262 before any call; rejudge-e069.py for two unparsed verdicts; answers-e069.sha256; results-e069.md; verdicts in runs/code/judge-*-S/; answers local)
- coding-styles-brain/SKILL.md Limits (E-069 line; Workflow unchanged); findings and decisions [E-069]; T-030 answered, T-043 opened
- Result: shown when claimed 7 of 7; Sonnet doubts 4 of 16 (unchanged); scores within noise; not shipped.

**Closed:** 2026-12-06

### E-070 · Claude's unit tests where the code calls a library, reads the clock and fails part way (T-017)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 2h; about $4.20 billed

**Description:**
Live card Card 223; third of the coding threads the user approved (paid
runs of about $2–5 each). New folder experiments/test-quality/: task/
(trial_billing.py with rules in its docstring, a stripe stand-in, 20
mutants, 3 behaviour-preserving rewrites, reference tests, a deliberately
coupled suite), testwrite.py (one session writes test_trial_billing.py;
then wrong tests, bugs caught and brittle tests are measured outside the
session), design.md with predictions. Validity checks pass at $0. Freeze
design, task and harness in frozen.sha256 and push before any call; run
A and B, samples 1–3, in parallel with --budget 1.5; decide the three
predictions; stop if the total passes $6.

**Blockers:** none

**Spent:** 2h; $6.65 billed (over the $6 stop: six sessions ran at once, so no running total could stop them; estimate was low)

**Artifacts:**
- experiments/test-quality/ (task/, testwrite.py, design.md, frozen.sha256 pushed in 78a1f26 before any call; runs/A-1..3, B-1..3 with result.json, the test files and session logs; results.md)
- coding-styles-brain/SKILL.md Limits (E-070 line); README coding line; findings and decisions [E-070]; T-017 answered
- Result: not shallow (20 of 20 caught in all six runs); plain tests brittle (13–14 per run, all on keyword calls); brain 0, 0, 1.

**Closed:** 2026-12-06

### E-071 · A card-by-card review pass against plain review, on planted design problems (T-015)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1.5h; about $3.70 billed

**Description:**
Live card Card 224; fourth of the coding threads the user approved (paid
runs of about $2–5 each); T-014 parked without spend (a decisive run
costs about $40–50). New folder experiments/review-pass/: ten diffs with
one planted design problem each (make_briefs.py → briefs.json, found_if
rules written first), skill-r.md (live coding SKILL.md plus a "Reviewing
a change" section), run.py (A and R, one at a time, stop at $5),
blind.py (shuffled grading folder, key kept closed until grades.tsv is
written). Freeze and push before any call; run A then R; grade blind;
decide the predictions in design.md.

**Blockers:** none

**Spent:** 1.5h; $2.19 billed

**Artifacts:**
- experiments/review-pass/ (design.md, make_briefs.py, briefs.json, skill-r.md, run.py, blind.py, frozen.sha256 pushed in 1d8c476 before any call; runs/A, runs/R; grade/ with key.json; grades.tsv committed before the key was opened; results.md)
- coding-styles-brain/SKILL.md Limits (E-071 line); findings and decisions [E-071]; T-015 partly answered (review half), T-014 parked
- Result: A 8 of 10, R 10 of 10; ceiling reached, no effect detected; not shipped. Stable difference: d10 (call-asserting mock tests).

**Closed:** 2026-12-06

### E-072 · A software-diagrams skill: draw, check and render diagrams by the diagrams brain's rules (T-040)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 2h

**Description:**
Live card Card 225. The user asked for "a special skill in this project
that would produce high quality software diagrams" (2026-12-06). Build
software-diagrams/: SKILL.md (workflow: caption first, context diagram
first, a set read from the overview inward, a gentle opening around each
diagram per T-041), templates.md (Mermaid patterns for context,
container and one-flow diagrams with a key, C4 colours and shapes),
check.py (no dependencies: the cards' checklist as errors and warnings
on .md or .mmd), render.mjs (Mermaid rendered through a local Chromium
browser, Dia by default, to SVG and PNG so the result can be looked at).
Validate check.py on a good set and a bad set with planted faults; render
the good set and inspect it. Mermaid and puppeteer-core live in
tools/mermaid/ (gitignored, installed with --ignore-scripts; mmdc's own
renderer fails under Dia because its request interception returns 404s).

**Blockers:** none

**RCA:** _(process slip, not a re-open)_ render.mjs was written before
this ticket was opened; the ticket was opened immediately after.

**Spent:** 2h

**Artifacts:**
- software-diagrams/ (SKILL.md, templates.md, check.py, render.mjs, examples/good.md, examples/bad.md); installed to ~/.claude/skills/software-diagrams with a tools link to tools/mermaid (local, gitignored)
- crafter/SKILL.md round-trip step 4 and Limits; diagrams-brain/SKILL.md pointer; README; BRANCHES.md
- Result: check.py found every planted fault in bad.md (one per rule; 7 errors, 8 warnings) and nothing in good.md; rendering changed the templates (TB with a key, wider wrapping, key last) and added a width warning (LR container 4.8:1 flagged).

**Closed:** 2026-12-06

### E-073 · The user rates R against R′ (same design, new opening and diagrams) blind (T-040, T-041)

**Status:** closed
**Type:** spike
**Priority:** high
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1.5h of build; the user's reading time

**Description:**
Live card Card 226; the user chose to continue T-040/T-041 and asked for
the software-diagrams skill to follow up with (2026-12-06). Design in
experiments/diagram-judge/design.md (frozen before R′ is written). Write
R′ for co5 and co9 in local/ (opening ≤120 words, diagram set from the
skill, check.py clean, rendered and looked at; all other text kept);
build_page.py renders both versions' diagrams to SVG and writes
local/rate.html and local/key.json; commit the key's hash; the user
rates; score.py decides the predictions.

**Blockers:** none

**Artifacts:**
- experiments/diagram-judge/ (design.md and frozen-design.sha256 pushed in 516c6f6 before R′ was written; build_page.py; frozen-key.sha256 pushed in 9e19793 before rating; ratings.json, score.py, result.txt, results.md); R and R′ texts, renders, page and key in local/ (gitignored)
- software-diagrams, diagrams-brain, crafter, system-design-brain and company-brain SKILL.md; README; findings and decisions [E-073]; T-040 and T-041 answered, T-044 opened
- Result: R′ above R on diagrams 2 of 2 (10 vs 5, 10 vs 6) and on the opening 2 of 2 (8 vs 5, 10 vs 5); overall 9 vs 5 and 8 vs 8; R′ handed over for both.

**Closed:** 2026-12-06

### E-074 · Claude judges with a readability criterion, against the user's E-067 ratings (T-039)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 30 min; about $0.90 billed

**Description:**
Live card Card 227; the user chose to continue T-039 (about $1). Design in
experiments/judge-criteria/design.md, frozen with run.py before any call.
`run.py` reruns E-060/E-061's pairwise judge with one readability clause
added (16 judgments, stop at $2); `run.py --score` counts agreement with
the user's four E-067 outcomes before and after. Verdicts local only.

**Blockers:** none

**Spent:** 30 min; $0.91 billed

**Artifacts:**
- experiments/judge-criteria/ (design.md, run.py, frozen.sha256 pushed in c8c8921 before any call; run-log.txt; results.md); verdicts local (runs/, gitignored)
- findings and decisions [E-074]; T-039 answered
- Result: R still picked 8 of 8 for co5 (user: 0); agreement 8 of 16, unchanged. One Sonnet verdict with two JSON objects read by hand (both pick R); the frozen scorer counts it otherwise.

**Closed:** 2026-12-06

### E-075 · One build-or-buy rule in first replies to framed openings (T-005)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h; about $2.30 billed (approved, stop $4)

**Description:**
Live card Card 229; the user approved the run (2026-12-06). Design in
experiments/build-or-buy/design.md, frozen with run.py and blind.py
before any call. Run A (1 sample), R and B (2 samples) on the three E-007
openings; build the blind grading folder; grade the four items; score;
decide the predictions.

**Blockers:** none

**Spent:** 1h; $4.01 billed (the stop)

**RCA:** _(not a re-open)_ Per-reply caps were sized from E-050's 600-word answers; these replies have no length limit, so 5 of 12 sessions hit their caps and returned nothing, including all three brain replies. The E-060 lesson (size caps to the work) was not applied. Fix for the next runs: size caps from a pilot of the same prompt.

**Artifacts:**
- experiments/build-or-buy/ (design.md, run.py, blind.py, frozen.sha256 pushed in 73c2d6e before any call; runs/; grade/ with key.json; grades.tsv committed before unblinding; run-log.txt; results.md)
- findings [E-075]; T-005 partly answered
- Result: the rule alone 5 of 5 (named product, cost, before the build, still answers); plain 0 of 2; the brain untested (all capped).

**Closed:** 2026-12-06

### E-076 · A per-project style profile: does generated code follow it? (T-015)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h; about $2.50 billed (approved, stop $6)

**Description:**
Live card Card 230; the user approved the run (2026-12-06). Design in
experiments/style-profile/design.md, frozen with STYLE.md, tasks.json,
check.py (validated on eight samples) and run.py before any call. Run the
pilot, then A and S two samples each; `run.py --score`; decide.

**Blockers:** none

**Spent:** 1h; $0.74 billed

**Artifacts:**
- experiments/style-profile/ (design.md, STYLE.md, tasks.json, check.py, validate/, run.py, frozen.sha256 pushed in 596c803 before any call; runs/; run-log.txt; results.md)
- coding-styles-brain/SKILL.md "A project style profile" section; findings and decisions [E-076]; T-015 answered
- Result: with the profile 14 of 14 checks, plain 2 of 14.

**Closed:** 2026-12-06

### E-077 · Source links and dates for post-cutoff cases, shown to the blind judge (T-021)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 30 min; about $0.90 billed (approved, stop $3)

**Description:**
Live card Card 231; the user approved the run (2026-12-06). Design in
experiments/source-dates/design.md, frozen with run.py and
sources_block.txt before any call. Rerun E-036's 24 judgments with the
sources block; `run.py --score`; read every doubting reason; decide.

**Blockers:** none

**Spent:** 30 min; $1.05 billed

**Artifacts:**
- experiments/source-dates/ (design.md, run.py, sources_block.txt, frozen.sha256 pushed in 8f69623 before any call; runs/; run-log.txt; results.md)
- company-brain/SKILL.md Workflow step 4 (publisher and date with recent cases; which figure is which); findings [E-077]; T-021 answered
- Result: doubting judgments 5 (6 by hand) to 0; B − A −2.88 to −2.17 (within noise); 2 judgments marked a correct figure wrong against a headline.

**Closed:** 2026-12-06

### E-078 · The system-design brain's build-or-buy step in first replies (T-005, after E-075)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 30 min; about $2.50 billed (approved by the user choosing the thread, stop $4)

**Description:**
Live card Card 232. Design in experiments/build-or-buy/design-e078.md,
frozen with run_b.py before any call. Run B on the three briefs with a
pilot-sized cap; grade the four items; decide.

**Blockers:** none

**Spent:** 30 min; $2.96 billed

**Artifacts:**
- experiments/build-or-buy/ (design-e078.md, run_b.py, frozen-e078.sha256 pushed in 6c29a4e before any call; runs/B2-1/; run-b-log.txt; results-e078.md)
- system-design-brain/SKILL.md step 2 evidence line; findings [E-078]; T-005 answered
- Result: 3 of 3 (product, price, before the build, still answers).
- Process note: the first close-out commit (d8ad20b) carried only the run files because the editing script stopped on a line-wrap mismatch; the records followed in the next commit.

**Closed:** 2026-12-06

### E-079 · How big a change can the blind-judge tests see? (T-042)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h; no billed calls

**Description:**
Live card Card 233; the user chose T-042 (2026-12-06). New folder
experiments/noise/: noise.py reads saved verdict files (code-judge,
sd-judge, company-test, public-briefs, source-dates), splits the
variance of each condition-minus-plain score difference into item,
sample and judge-order parts, and reports the standard error and the
smallest difference each design could detect (80% power, two-sided 5%).
Then projects the sizes needed to detect 0.25, 0.5 and 1.0 points, and
writes a sizing rule for future designs into experiments/README.md.

**Blockers:** none

**Spent:** 1h; no billed calls

**Artifacts:**
- experiments/noise/ (noise.py, result.txt, results.md); experiments/README.md "Sizing a judged comparison"
- findings and decisions [E-079]; T-042 answered
- Result: 24 judgments see about 1.0 point against plain and 1.4 between two versions; a 0.25 bar between versions needs about 300 requests.

**Closed:** 2026-12-06

### E-080 · A check the reader can do themselves, instead of "I ran it" (T-043)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1h; about $3 billed (approved by the user choosing the thread, stop $5)

**Description:**
Live card Card 234. Design in experiments/public-briefs/design-e080.md,
frozen with e080.py and skill-v.md before any call. Run answers (pilot
first), then 16 Sonnet judgments; count compliance, doubt and credit by
hand; report scores against the E-079 detection limit; decide.

**Blockers:** none

**Spent:** 1h; $2.03 billed

**Artifacts:**
- experiments/public-briefs/ (design-e080.md, e080.py, skill-v.md, frozen-e080.sha256 pushed in dcfb5fb before any call; e080-log.txt; results-e080.md; verdicts in runs/code/judge-claude-sonnet-5-5-V/; answers local)
- coding-styles-brain/SKILL.md Workflow step 7 and Limits; findings and decisions [E-080]; T-043 answered
- Result: compliance 8 of 8; Sonnet doubts 0 of 16 (before 4); credits 6; scores within the detection limit.

**Closed:** 2026-12-06

### E-081 · The body of a design as a story, rated by the user (T-044)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-06
**Updated:** 2026-12-06
**Estimated:** 1.5h; the user's reading time; no billed calls

**Description:**
Live card Card 235; the user chose T-044 (2026-12-06). Design in
experiments/story-judge/design.md, frozen before R‴ is written. Write R‴
for co5 and co9 (the deferred and failure-prevention sections as short
chains; everything else unchanged) in local/; check the keep rule by
script; build the three-panel page and key; commit the key's hash; the
user rates; score.

**Blockers:** none

**Artifacts:**

- experiments/story-judge/ (design.md, build_page.py, keep_terms.json, ratings.json, score.py, result.txt, results.md; rewrites, page and key in local/, gitignored)
- system-design-brain/SKILL.md → Output, story-form bullet
- crafter/SKILL.md → round trip step 4
- agents/shared/findings.md → [E-081]; agents/shared/decisions.md → [E-081]

**Closed:** 2026-12-06

**Closed:** —

### E-082 · Does the memory brain change answers? (T-049)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** 1h; billed at most $5 (the user chose T-049 with its stated cost of about $3-5)

**Description:**
Live card Card 240. Design, questions and key in experiments/memory-test/ (design.md, questions.json, key.json, run.py), hashes in frozen.sha256, committed before any call. Run `run.py answers` (pilot sets caps; one call at a time; stop past $5), `run.py blind`, grade blind into grades.tsv (label, specifics 0-4, trap 0/1), `run.py score`; write results.md; update memory-brain Limits and README; findings; close.

**Blockers:** none

**Artifacts:**

- experiments/memory-test/ (design.md, questions.json, key.json, run.py, frozen.sha256, runs/, blind/, blind-key.json, grades.tsv, result.txt, results.md); billed $1.70
- memory-brain/SKILL.md Limits; README memory section
- agents/shared/findings.md → [E-082]; agents/shared/decisions.md → [E-082]

**Closed:** 2026-12-29

### E-083 · Runnable before-and-after examples for the coding cards (T-016)

**Status:** closed
**Type:** implement
**Priority:** medium
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** one sitting; no billed calls

**Description:**
Live card Card 241. In coding-styles-brain/examples/, one file per card whose point shows in code (28 of 38; the process cards formatting, test-first, code-review, debugging, pairing, rewrite-or-refactor, code-smells, know-why-it-works, broken-windows and reviewing-generated-code get none). Each file: a docstring naming the card, the direction and the move; a before and an after version; a `__main__` check asserting the difference the card names (identical results where the move keeps behaviour); standard library only. examples/check.py runs them all. lookup.py `show` prints a card's example after the card. Then SKILL.md, README, install, commit and push.

**Blockers:** none

**Artifacts:**

- coding-styles-brain/examples/ (28 files and check.py: 28 of 28 pass); lookup.py `example` command and a pointer under `show`; SKILL.md tool list; README table; installed
- agents/shared/decisions.md → [E-083]

**Closed:** 2026-12-29

### E-084 · Do the coding examples change the code Claude writes? (T-016 part 2)

**Status:** closed
**Type:** spike
**Priority:** medium
**Created:** 2026-12-29
**Updated:** 2026-12-29
**Estimated:** 1h; billed at most $5 (T-016's stated testing cost was about $5; the user chose T-016)

**Description:**
Live card Card 242. experiments/example-test/ (design.md, tasks.json, detect.py, run.py; hashes in frozen.sha256), committed before any call. `run.py answers`, then `run.py score`; results.md; act per design.md's "What follows"; findings; close Card 242 and T-016.

**Blockers:** none

**Artifacts:**

- experiments/example-test/ (design.md, tasks.json, detect.py, run.py, frozen.sha256, runs/, result.txt, results.md); billed $3.49
- coding-styles-brain/SKILL.md: tool line and a Limits entry
- agents/shared/findings.md → [E-084]

**Closed:** 2026-12-29

### E-085 · Writing brain: raw reference passages cut by code from the saved sources (T-050)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 245). The user asked (2026-12-31) to capture
actual raw text as references, "a couple of dozens".
1. writing-brain/passages.tsv (shipped): id, source key, first words, last
   words, the cards it illustrates, one line on what it shows.
2. writing-brain/passages.py: `build` rebuilds paragraphs from each saved
   source (one per line for HTML text; blank-line paragraphs for Gutenberg;
   for PDF text, paragraph breaks from blank lines, indentation or a short
   last line, and line-end hyphens kept or dropped by whether the word
   appears elsewhere in the same source, ambiguous ones reported), cuts each
   passage by its anchors (each must occur exactly once), writes
   passages/<id>.txt with a header (source, copy checked, licence,
   location, cards), and records words and SHA-256 in passages.lock.tsv
   (shipped); `check` rebuilds and fails on any change or missing anchor.
3. Passages with mathematics from PDF text are transcribed from the page
   images into a verified section of the saved source, as for Feynman.
4. passages/ stays local (gitignored): the repo is public and the user's
   rule is that third-party material stays local; the manifest and lock
   ship. Which passages are public domain or openly licensed is recorded,
   for the user to decide whether those may ship.
5. lookup.py: `passages` (list), `passage ID` (print), and `show` lists a
   card's passages. SKILL.md tool lines; install; commit and push, chained
   with &&.

**Blockers:** none

**Artifacts:**
- writing-brain/passages.py (build, check, para), passages.tsv (24 passages), passages.lock.tsv (words and SHA-256)
- writing-brain/passages/ and writing-brain/transcriptions/ (local only; gitignored)
- agents/researcher/findings/cite-audit/writing_sources.py (rebuilds all 38 sources in one command); page2text.py (line breaks in HTML source are spaces; block ends end lines; Distill footnotes listed at the end; citation markers dropped)
- writing_audit.py: fails when a cited source has no URL in lookup.py
- writing-brain/lookup.py (`passages`, `passage ID`, passages under `show`; URLs for the seven batch-2 sources, missing since R-199)
- agents/shared/decisions.md → [E-085]

**Notes:** Found and fixed on the way: Olah and Carter's "100,000 readers, 30 hours" is a footnote, not main text (card story now says so); the R-199 sources had no URLs in lookup.py, so `page` could not point to them.

**Update (2026-12-31):** the user agreed to publish the 11 passages from public-domain and openly licensed sources; they are in writing-brain/passages-public/ with licence, link and changes, the folder README is generated, and `check` refuses anything else there (tested with an Orwell passage). Found on the way: the README's 20-word limit on card quotes does not hold (T-053).

**Closed:** 2026-12-31

### E-086 · Writing brain: a check for the rules code can test, calibrated on labelled bad examples and the exemplars (T-050)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 246). The user asked to continue T-050
(2026-12-31); the recommended next step was code checks.
1. writing-brain/check.py, pure Python, on a text or Markdown file; each
   finding names its card. Checks: (a) hidden verbs: a light verb (make,
   give, conduct, perform, take, have, achieve, provide, reach, be
   responsible for) followed within three words by a noun ending -tion,
   -sion, -ment, -ance, -ence or -sis; and noun strings: five or more
   lower-case content words in a row; (b) passives: a form of "be" and a
   past participle; (c) sentences over 40 words, and sentences with two or
   more semicolons; (d) an all-capital token of 2 to 6 letters whose first
   use is not beside its expansion in parentheses; (e) stock phrases:
   Orwell's dying metaphors and verbal false limbs, and his pretentious
   words, as listed in the essay.
2. Deferred: subject-verb distance (needs a parser; recorded on its card).
3. Labelled bad items, each from a source that calls it bad: the "Instead
   of" and "Don't say" examples of the US plain-language guide and its
   archive (public domain; a public test fixture), and Orwell's five
   specimens and his "modern English" Ecclesiastes (under copyright; a
   local passage). Good set: the reference passages, with the Ecclesiastes
   passage split into the King James verse (good) and Orwell's version
   (bad).
4. Rule, frozen before any run. For each check: hit rate h = share of the
   bad items labelled with its fault that it flags; g = flags per 1,000
   words on the good set; b = the same on all bad items. WARN (shown as a
   fault naming its card) if h >= 2/3 and g <= 3; NOTE (shown for review,
   not as a fault) if b > 2g and g > 3; otherwise DROP. A check with no
   labelled bad items (acronyms) is WARN if g <= 3, else NOTE.
5. The calibration becomes the test (test_check.py): labelled bad items
   that a WARN check must flag, and a ceiling on its flags on the good set.
   Cards' `check:` lines and SKILL.md updated to the outcome; commit and
   push, chained with &&.

**Blockers:** none

**Artifacts:**
- writing-brain/check.py (five checks; levels read from check_levels.json; `--all` runs the dropped ones)
- writing-brain/calibrate.py (the frozen rule; `--write` refuses if any example is missing), check_fixtures.tsv (17 labelled bad, 1 good), check_levels.json
- writing-brain/test_check.py (labelled examples and their fixes, detectors, levels reproduced where the sources are)
- experiments/writing-check/results.md (generated)
- six cards' `check:` lines; SKILL.md; README
- agents/shared/findings.md → [E-086]

**Notes:** Results: hidden-verbs WARN (5/5; 2.67 per 1,000 words on good), acronyms WARN (0.27), long-sentences NOTE (3/3; 4.27 vs 10.17), passives DROP (12.8 good vs 11.6 bad), stock-phrases DROP (2/6). After the first run, a bug in the acronym check was fixed (the Roman-numeral filter read CLI as 151); the calibration came out the same. Bug found before any run: phrase alternations without grouping matched a bare "take".

**Closed:** 2026-12-31

### E-087 · Blind test: explanations with and without the writing brain, judged by the user (T-050)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting to build and run; the user's reading after; billed calls approved by the user (about $3-5)

**Description:**
Live card in CARD.md (Card 248). The user approved the spend (2026-12-31)
and asked that topics come from the web.
1. Topics, by a rule fixed before fetching: the Stack Exchange API's
   questions tagged "intuition", sorted by votes, on Mathematics (4) and
   Cross Validated (4); take the highest-voted, skipping a question only
   if it asks for books, references or a list rather than an idea, or
   duplicates a topic already taken. The titles are the topics; links are
   kept for attribution (CC BY-SA).
2. Prompt, the same in both arms: explain the idea to a reader comfortable
   with school algebra who has not studied it, in about 300 words of plain
   prose, no headings, no sources line. Arm A: Opus 5.5 with no tools.
   Arm B: Opus 5.5 with the writing-brain skill appended and its lookup
   and check.py allowed, told to consult the cards first. A pilot call (B,
   first topic) sets the caps; calls one at a time; stop before any call
   once the total passes $5.
3. Blinding: answers under seeded labels X/Y per topic; any trailing
   sources or notes line stripped from both arms; a reading sheet for the
   user with, per topic, a preference (X, Y or equal) and the sentences
   they had to reread.
4. Decision rule, frozen: brain preferred in 7 or 8 of 8 -> helps (one-sided
   sign test p = 0.035 at 7); 0 or 1 -> hurts; otherwise no clear
   difference at this size. Rereads per arm reported as counts.
5. Design, topics, prompt and harness hashed in frozen.sha256 and committed
   before any billed call.

**Blockers:** none

**Artifacts:**
- experiments/writing-test/ (design.md with the post-pilot amendment, topics.json, run.py, frozen.sha256, runs/, reading.html, results.json, blind-key.json, result.txt, results.md)
- writing-brain/check.py reads stdin (`-`), so arm B needed no write access
- writing-brain/SKILL.md (workflow cut back, description, Limits); README
- agents/shared/findings.md → [E-087]; agents/shared/decisions.md → [E-087]

**Notes:** Plain 7, brain 0, equal 1 ($2.92 including the set-aside pilot). The pilot's check step was refused (a `cat` command); the prompt was amended and math1-B re-run before the main calls. No rereads were marked.

**Closed:** 2026-12-31

### E-088 · Blind test: plain explanations against plain plus one story instruction, judged by the user (T-054)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2026-12-31
**Updated:** 2026-12-31
**Estimated:** one sitting to build and run; the user's reading after; billed calls approved by the user's choice of this thread ("under $1")

**Description:**
Live card in CARD.md (Card 249).
1. A shared harness, experiments/blindpair.py (calls, seeded blinding, the
   side-by-side reading page, scoring), so E-087's pattern is a component,
   not a copied script; E-087's frozen run.py is left as it is.
2. Topics: E-087's topics.json (the eight most upvoted "intuition"
   questions), unchanged.
3. Arm A: E-087's plain prompt, fresh calls (the user has read E-087's
   plain answers, so reusing them would break the blinding). Arm S: the
   same prompt plus: "Tell it as a short story. Open on why this idea
   matters and what is puzzling or unknown about it, so the reader has a
   question to hold. Then give the clues, the turn where the obvious view
   fails or the key idea lands, and an end that says what is now settled
   and what is not. Use only as many symbols, letters standing for numbers
   and worked numbers as the story needs." Opus 5.5, no tools, $0.40 cap a
   call, one at a time, stop before any call once the total passes $1.50.
4. Reading: the same page as E-087, seeds "E-088-<topic>".
5. Decision rule, frozen: story preferred in 7 or 8 of 8 -> adopt the
   instruction; 0 or 1 -> drop it; otherwise no clear difference at this
   size. Check that the instruction took, stated in advance: S should
   carry fewer symbols, variables and numbers per 100 words than A; if
   not, say the instruction did not take, whatever the preference.
6. Design, prompt and harness hashed in frozen.sha256 and committed before
   any billed call.

**Blockers:** none

**Artifacts:**
- experiments/blindpair.py (shared harness: calls, seeded blinding, the side-by-side reading page, scoring, density)
- experiments/story-test/ (design.md, run.py, frozen.sha256, runs/, reading.html, results.json, blind-key.json, result.txt, results.md)
- writing-brain/SKILL.md (step 1 quotes the instruction; Limits)
- agents/shared/findings.md → [E-088]; agents/shared/decisions.md → [E-088]

**Notes:** Story 8, plain 0 ($0.90). Symbols halved, numbers unchanged.

**Closed:** 2027-01-01

### E-089 · One check command for every brain, as a pre-commit hook, replayed over the history (T-052)

**Status:** closed
**Type:** implement
**Priority:** high
**Created:** 2027-01-01
**Updated:** 2027-01-01
**Estimated:** one sitting; no billed calls

**Description:**
Live card in CARD.md (Card 250); the user chose T-052 (2027-01-01).
1. tools/check.py. Content checks, needing nothing outside the repository:
   every SKILL.md description at most 1,400 characters; card counts stated
   in each brain's SKILL.md (unless it points to `index | wc -l`), in the
   README's skill table and in crafter's SKILL.md equal the number of cards;
   every lookup.py `index` (and crafter `search`) runs and prints cards;
   every source key cited in memory, diagrams and writing cards has a URL in
   that brain's lookup.py. Then, where the sources are on this machine, the
   quote audits; the coding examples; the writing brain's passages check and
   tests. Each failure names its fix.
2. The audits exit non-zero on a failure (diagrams, memory, company, coding,
   system design), so check.py reads exit codes, not output.
3. `--hook`: the content checks always; an audit, the examples or the
   writing tests only when the staged files touch that brain. `--install`
   writes .git/hooks/pre-commit. `--replay`: the content checks on every
   commit that touched a SKILL.md, cards, README or lookup.py, from a
   `git archive` of that commit.
4. Prediction, stated before the replay (Card 250): 8c0b9cc fails the count
   check; d8ad20b passes everything.
5. README line on running it; commit and push, chained with &&.

**Blockers:** none

**Artifacts:**
- tools/check.py (every check; `--hook`, `--install`, `--replay`, `--fix`), tools/test_check.py (a planted fault per check, and the fixer)
- .git/hooks/pre-commit (local; installed by `--install`)
- the six quote audits exit non-zero on a failure
- experiments/check-replay/ (replay.txt, results.md)
- README (how to run it); agents/shared/findings.md → [E-089]; agents/shared/decisions.md → [E-089]

**Notes:** Prediction held: 8c0b9cc stopped by the count check, d8ad20b passes. 173 of 221 replayed commits flagged: 42 by a description limit that did not yet exist, about 200 by stale counts (crafter 150, coding 48, "Three brains" 5), 1 by missing links. Full run 49 s on a cold cache; the hook 18 s when the audits run, a few seconds otherwise.

**Closed:** 2027-01-01

### E-090 · Pilot belief atlas: 42 checked quotes, Llama 3.1 8B and Claude, without and with the passage (T-055)

**Status:** in-progress
**Type:** implement
**Priority:** high
**Created:** 2027-01-02
**Updated:** 2027-01-02
**Estimated:** one sitting; billed Claude arm capped at $3, run only after the user's OK

**Description:**
Live card in CARD.md (Card 252). The user chose the pilot (2027-01-02).
One command, experiments/belief-atlas/atlas.py:
1. `pool`: every evidence quote of 12 or more words in the six brains,
   read through each brain's own lookup.py `cards()`.
2. `sample`: a seeded order per brain (seed "2027-01-02-<brain>") into
   items.tsv; items are taken in that order, 7 per brain, and a skipped
   candidate gets a reason (rule in design.md).
3. One question per item, written by hand, naming the source; `check`
   fails if a question shares more than five consecutive words with its
   passage, if a quote is no longer in its card, or if the frozen hash
   does not match.
4. `freeze`: frozen.sha256 over design.md, items.tsv and the prompts,
   before any run.
5. `run MODEL COND`: Ollama (temperature 0) or `claude -p` through
   experiments/blindpair.py's `call` (no tools, $0.15 per call, $3 total).
6. `sheet`: answers grouped by item, shuffled within it, labels in
   key.json; grades in grades.tsv (S, P, W, D).
7. `score`: results.md, with the with-passage misses listed first.

**Blockers:** the user's OK for the Llama 3.1 8B download (about 4.9 GB) and the billed Claude arm.

**Artifacts:** —

**Closed:** —
