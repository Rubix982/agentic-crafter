# CARD

## Template

1. **WHERE WE ARE** — the last thing established, as a number or a fact.
2. **WHAT WE ARE DOING** — one action a second person could carry out.
3. **WHY** — what is not known now that will be known after.
4. **WHAT IS AFFECTED** — claims, files or numbers that change either way.
5. **CONCLUSION IF WE DO IT** — both branches, in advance.
6. **CONSEQUENCE OF NOT DOING IT** — what stays unknown or stalls.

---

## Live card

### Card 252 · Pilot belief atlas: 42 checked quotes, two models, without and with the passage (E-090, T-055) · 2027-01-02

1. **WHERE WE ARE.** A source-graded atlas is open on a quick scoop check
   (R-201). Claude's frozen recall was fully supported in 255 of 273 mapped
   claims, but those were claims Claude chose to make.
2. **WHAT WE ARE DOING.** Run the pilot in experiments/belief-atlas/: 42
   checked quotes drawn from the six brains (7 each, in a seeded order),
   one question per quote naming its source, answered by Llama 3.1 8B
   Instruct (Ollama, on this Mac) and Claude Opus 5.5 without and then
   with the passage, each answer graded supported, partly, wrong or
   "don't know" against the passage, blind to model and condition.
3. **WHY.** It is not known how much of Claude's 93% came from choosing what
   it knows, nor how far a small open model falls below it on the same
   checked items; the pilot is the atlas's first row and the list of wrong
   facts T-056 would try to correct.
4. **WHAT IS AFFECTED.** experiments/belief-atlas/ (new), T-055, T-056,
   findings.md; nothing in the brains. Billed: the Claude arm, 84 calls,
   capped at $3.
5. **CONCLUSION IF WE DO IT.** Predictions are frozen in design.md before
   any run. If Claude answers at least 85% of the closed-book items
   supported, the recall figure was not inflated by choice, and the
   atlas's use is mapping smaller models. If 75% or fewer, the 93% was
   partly choice, and the atlas measures what the brains' recall checks
   could not. Any item a model misses with the passage in front of it is
   listed and reviewed before a closed-book number is read.
6. **CONSEQUENCE OF NOT DOING IT.** T-055 stays a claim about novelty with
   no data, and T-056 has no wrong facts to correct.

## Closed cards

### Card 251 · Is a belief atlas of the engineering canon already done? Quick scoop check (R-201, T-055) · 2027-01-02

1. **WHERE WE ARE.** Of 949 frozen recall claims across the brains, 273 can
   be matched to a graded outcome, and 255 of those were fully supported;
   every outcome was graded against a checked passage from a named copy.
2. **WHAT WE ARE DOING.** A quick scoop check (scoop-check skill, slug
   belief-atlas, folder ~/code/scooping/checks/belief-atlas/): write the
   claim as four slots, run 12-20 logged queries over arXiv, OpenAlex and
   the ACL Anthology plus forward citations of the nearest one or two
   papers, and judge the close candidates from their methods sections.
3. **WHY.** It is not known whether a published benchmark already asks
   models, without the source in context, what practitioner software
   sources say, and grades each answer against a checked passage.
4. **WHAT IS AFFECTED.** T-055 and T-056 (new contribution, restated claim,
   or built on someone's dataset); threads.md; nothing in the brains.
5. **CONCLUSION IF WE DO IT.** If a candidate meets all four slots, T-055 is
   restated around what that paper cannot do, or dropped, and its data
   becomes a baseline. If none does, the claim is open on a quick check
   only, and the next card designs the question set; the full coverage
   passes come before anything is published.
6. **CONSEQUENCE OF NOT DOING IT.** The atlas would be built on a guess
   about novelty, and a week could go into repeating someone's benchmark.

   **Closed 2027-01-02.** Of 8 candidates judged, 0 meet all four slots of
   claim C v1, on a quick check (20 logged queries; people, OpenReview,
   Google Scholar and blogs not reached). Nearest by subject: SAKE
   (2606.29520), multiple-choice questions on Software Architecture in
   Practice and the Gang of Four book, written by experts rather than
   tied to passages. Nearest by method: OTKnow (2612.15217), 486 questions
   each with a passage from vendor documentation, eleven models,
   closed-book against passage given, but about industrial device facts.
   One boundary call is with the user: if device documentation counts as a
   practitioner software source, OTKnow meets all four slots. Files:
   ~/code/scooping/checks/belief-atlas/.

### Card 250 · One check command for every brain, run before each commit (E-089, T-052) · 2027-01-01

1. **WHERE WE ARE.** Each brain's checks are separate scripts run by hand;
   twice a commit went out incomplete because an unchained step failed
   (E-078's d8ad20b, R-197's 8c0b9cc), and R-199 shipped cited sources with
   no link in lookup.py.
2. **WHAT WE ARE DOING.** Build tools/check.py (description lengths, stated
   card counts against actual, every lookup runs, every cited source has a
   link, the quote audits where sources exist, the coding examples, the
   writing tests), install it as a pre-commit hook, and replay its
   content checks over the repository's history.
3. **WHY.** It is not known which past slips a content check would have
   stopped; a commit missing a change looks valid unless something it
   states no longer matches.
4. **WHAT IS AFFECTED.** tools/, the audits' exit codes, .git/hooks (local),
   README; nothing in the cards.
5. **CONCLUSION IF WE DO IT.** Predicted before the replay: R-197's commit
   fails the count check (the memory brain's SKILL.md still stated the old
   number of cards) and E-078's passes every check (its missing records
   contradict nothing a check reads). If so, the hook catches inconsistent
   content but not forgotten work, and chaining stays necessary; if R-197
   passes too, the hook would not have caught either slip and is only a
   guard for the future.
6. **CONSEQUENCE OF NOT DOING IT.** Checks keep depending on being
   remembered, which is how three slips got through.

   **Result.** As predicted: the replay stops 8c0b9cc (stale count) and
   passes d8ad20b (forgotten records), so the hook guards consistency and
   chaining still guards completeness. It also found stale counts nobody
   noticed (crafter for about 150 commits, coding for 48, "Three brains"
   for 5); all description flags predate the limit. Installed as the
   pre-commit hook, with --fix for counts.


### Card 249 · Does one story instruction make Claude's explanations easier for the user to read? (E-088, T-054) · 2026-12-31

1. **WHERE WE ARE.** The user preferred plain explanations to the writing
   brain's in 7 of 8 blind pairs (E-087), saying the ones chosen "were
   just easier to read without too much technical verbosity", and asked
   for explanations told as a story (why it matters, a mystery, a turn, an
   end). The brain's versions carried 1.7 times the symbols and numbers.
2. **WHAT WE ARE DOING.** Explain the same eight topics twice with no tools:
   plain, and plain plus one short story instruction; the user judges the
   pairs blind on the same reading page.
3. **WHY.** It is not known whether the user's criterion can be met by an
   instruction alone, or whether it needs cards, examples or something
   else.
4. **WHAT IS AFFECTED.** writing-brain SKILL.md workflow step 1; the saved
   preference on explaining; T-054.
5. **CONCLUSION IF WE DO IT.** Story preferred in 7 or 8 of 8: the
   instruction becomes the standing rule for explanations, and no story
   cards are built yet. In 0 or 1: the instruction hurts and is dropped.
   Otherwise: no clear difference at this size; cards from sources are
   the next step only if the user still wants the arc.
6. **CONSEQUENCE OF NOT DOING IT.** Story cards would be built on a guess
   about what this reader wants, after cards built on a guess just lost
   7 to 0.

   **Result.** Story preferred in 8 of 8 blind pairs (p = 0.004): the
   instruction is the standing rule for explanations; no story cards are
   built. It halved symbols but not worked numbers. $0.90.


### Card 248 · Does the writing brain make Claude's explanations easier for the user to learn from? (E-087, T-050) · 2026-12-31

1. **WHERE WE ARE.** The writing brain has 23 cards, 28 passages and a
   calibrated check; nothing has measured whether it changes what Claude
   writes for a reader. Claude judges disagreed with the user on
   readability before (E-074), so the user is the judge.
2. **WHAT WE ARE DOING.** Take eight hard ideas by a fixed rule from Stack
   Exchange's most upvoted "intuition" questions, have Opus explain each
   once plainly and once with the brain, and have the user judge the
   pairs blind: which they would rather learn from, and which sentences
   they had to reread.
3. **WHY.** It is not known whether the brain's moves reach a reader, or
   only make prose that looks better to its author.
4. **WHAT IS AFFECTED.** writing-brain SKILL.md Limits and README (a tested
   or an untested claim); T-050's answer.
5. **CONCLUSION IF WE DO IT.** If the user prefers the brain's version in 7
   or 8 of 8, the brain helps this reader and the skill says so; if in 0
   or 1, it hurts and the workflow is cut back; anything between is no
   clear difference at this size, said as such.
6. **CONSEQUENCE OF NOT DOING IT.** The brain stays a reference whose
   effect on writing is a guess, after three batches of building.

   **Result.** Plain preferred in 7 of 8 blind pairs, the brain in 0, one
   tie: the brain hurts this reader as used (frozen rule). The workflow is
   cut back: the brain is a reference for a named problem and for what the
   sources say, not read before drafting. The user's criterion, given while
   reading, is narrative (T-054). $2.92.


### Card 247 · Turing (1950) and Watson and Crick (1953) into the writing brain (R-200, T-050) · 2026-12-31

1. **WHERE WE ARE.** Recall claims X8-X11 (Turing; Watson and Crick) were
   frozen on 2026-12-31 and could not be checked: the publishers refused
   automated requests. The user has now supplied both papers.
2. **WHAT WE ARE DOING.** Score X8-X11 against the user's copies, settle
   whether Watson and Crick wrote "the specific pairing we have postulated"
   or "...that we have postulated" from the page image, and add both papers'
   moves to the explain cards with quotes and passages checked.
3. **WHY.** Four recall claims are unscored, and one famous sentence has two
   versions in circulation (recall against Nature's own landing page).
4. **WHAT IS AFFECTED.** experiments/writing-recall/batch2.md (scores);
   writing-brain cards, passages, sources; SKILL.md Limits.
5. **CONCLUSION IF WE DO IT.** Whichever version the scan shows is quoted,
   and the other is recorded as a misquotation; Turing's replacement of a
   question by a test becomes a card if no existing card holds it.
6. **CONSEQUENCE OF NOT DOING IT.** Four claims stay unscored and the
   brain quotes neither paper.

   **Result.** X8-X11 all supported (exemplar recall now 15 supported, 1
   partly, 0 wrong). The printed page has "the specific pairing we have
   postulated"; Nature's landing page adds a "that". Turing's replacement
   of a question became explain.replace-a-vague-question; Watson and
   Crick's restraint joined explain.claims-that-could-be-wrong. 127 quotes
   exact, 28 passages, check levels unchanged.


### Card 246 · Which writing rules can code check? (E-086, T-050) · 2026-12-31

1. **WHERE WE ARE.** The writing brain has 22 cards and 24 reference
   passages; six cards mark their rule as checkable by code, at least
   roughly. No check exists, and none has been tried on good writing.
2. **WHAT WE ARE DOING.** Build writing-brain/check.py with five checks
   (hidden verbs and noun strings; passives; long sentences and semicolon
   chains; acronyms used before they are spelled out; stock phrases) and
   score each on bad examples the sources label as bad and on the
   exemplar passages, by the rule frozen in E-086.
3. **WHY.** It is not known whether surface rules separate the sources' bad
   examples from Darwin, Einstein, Shannon and the rest, or only fire on
   both.
4. **WHAT IS AFFECTED.** writing-brain/ (check.py, its test, SKILL.md, the
   `check:` lines of six cards); T-050.
5. **CONCLUSION IF WE DO IT.** A check that catches the labelled faults and
   stays quiet on the exemplars becomes a warning naming its card; one that
   fires on both is demoted to a note or dropped, and its card's `check:`
   line says so.
6. **CONSEQUENCE OF NOT DOING IT.** The cards stay notes, which the user's
   rule of 2026-12-30 says get read once and forgotten; and "checkable by
   code" stays a guess on six cards.

   **Result.** By the frozen rule: hidden verbs and noun strings WARN (5 of
   5 labelled, 2.67 flags per 1,000 words on the exemplars, mostly not
   faults), acronyms WARN, long sentences NOTE (also Darwin, Einstein,
   Feynman, the King James Bible), passives DROP (more in the exemplars
   than in the bad examples), Orwell's stock phrases DROP (none of his five
   specimens caught). Subject-verb distance not built (needs a parser).


### Card 245 · Raw reference passages for the writing brain (E-085, T-050) · 2026-12-31

1. **WHERE WE ARE.** The writing brain's 22 cards carry 118 short quotes,
   all exact; the longer passages they come from exist only inside the
   saved sources, unlabelled.
2. **WHAT WE ARE DOING.** Cut about two dozen passages (a paragraph or a
   few each) from the saved sources by a manifest of start and end words,
   with one command that builds and checks them, records a fingerprint of
   each, and lets lookup.py print them and show them under their cards.
3. **WHY.** It is not known whether whole passages can be cut exactly from
   these copies (PDF line breaks, hyphens, paragraph breaks, lost math);
   the build will say which ones cannot, and those are transcribed from the
   page images instead.
4. **WHAT IS AFFECTED.** writing-brain/ (passages.tsv, passages.py,
   passages/ kept local, lookup.py, SKILL.md); .gitignore.
5. **CONCLUSION IF WE DO IT.** If every passage cuts cleanly or is
   transcribed and checked, the brain carries reference text the user can
   read and Claude can open; any passage that cannot be made exact is
   dropped and named.
6. **CONSEQUENCE OF NOT DOING IT.** The examples stay one sentence long,
   and reading the move in context means opening a 50-page source.

   **Result.** All 24 passages cut cleanly and pass an independent check
   against their sources; none needed dropping. Shannon's requirements and
   Axler's eigenvalue proof were transcribed from the page images (the PDF
   text loses subscripts and superscripts). Found on the way: a Research
   Debt footnote had been read as main text, and seven sources had no link
   in lookup.py; both fixed, the second now checked by the audit. 11 of 24
   passages are public domain or openly licensed; all stay local for now.


### Card 244 · Hard problems described simply: exemplar papers and math books (R-199, T-050) · 2026-12-31

1. **WHERE WE ARE.** The writing brain has 14 cards from writing guides
   (R-198); its quotes now pass a character-exact check. It has no cards
   drawn from texts that actually describe hard problems well.
2. **WHAT WE ARE DOING.** Freeze recall (X1-X16, with famous sentences word
   for word) on nine exemplar texts, fetch them, read the passages where
   each introduces its hard problem, and write cards on the moves those
   passages make, every quote checked character for character.
3. **WHY.** It is not known whether the moves these texts make (a concrete
   case first, a question replaced by one that can be answered, what is set
   aside, requirements before a definition, restraint in the claim) are
   already in the guide cards, or how exactly Claude remembers famous text.
4. **WHAT IS AFFECTED.** writing-brain/ (a new cards file, SKILL.md, Limits,
   counts); crafter and README counts; T-050.
5. **CONCLUSION IF WE DO IT.** If the passages show moves the guides lack,
   they become cards with the passage as the story; if they only illustrate
   existing cards, they are added as stories and evidence there. Word-for-word
   recall scored exact, differing or wrong either way.
6. **CONSEQUENCE OF NOT DOING IT.** The brain stays advice about writing,
   with no worked examples of hard material written simply, which is what
   the user wants it for.

   **Result.** The texts make moves the guides only touch (the problem in
   one sentence, a concrete case first, what is set aside, requirements
   before a definition, checkable arithmetic, the route that shows why,
   words around symbols, claims strong enough to be wrong): 8 explain.*
   cards, 118 quotes in the brain all exact. Recall 11 supported, 1 partly,
   0 wrong, 4 not checkable; nine famous sentences right word for word, two
   missing the original's italics. Turing and Watson and Crick not fetched
   (publishers refused). No billed calls.


### Card 243 · A writing brain, batch 1 from open sources (R-198, T-050) · 2026-12-31

1. **WHERE WE ARE.** Four writing skills exist (plain-story, research-writing,
   research-legibility, interp-writeup), built from the user's named faults;
   none is backed by checked sources, and none covers sentence order (old
   information before new), documentation by kind, or titles that state the
   finding.
2. **WHAT WE ARE DOING.** Freeze recall on seven open sources (W1-W20), fetch
   them, write cards for a writing-brain with every quote checked, and score
   the recall.
3. **WHY.** It is not known how much of this Claude already holds correctly
   (past batches: 12-14 of 16 right), or which rules are checkable by code and
   so belong in a check rather than a card.
4. **WHAT IS AFFECTED.** New writing-brain/; crafter's brain list and counts;
   README; T-050. No existing skill changes in this card.
5. **CONCLUSION IF WE DO IT.** If recall is mostly right, the cards add
   specifics and the next card is a check for the rules code can test, then a
   billed test; if recall has errors on rules Claude would apply, the cards
   correct it and the test matters more.
6. **CONSEQUENCE OF NOT DOING IT.** Writing advice stays the user's own named
   faults; documentation by kind and sentence order stay uncovered, and
   nothing says whether Claude's writing habits match the sources.

   **Result.** 19 of 20 recalled claims supported, 1 partly, 0 wrong: the
   best recall of any batch, so the cards add the sources' wording, stories
   and disagreements (passive voice, acronyms, point first or context
   first) rather than corrections. 14 cards, 83 quotes all found. Six rules
   could be checked by code, at least roughly; none is built. No billed
   calls.


### Card 242 · Do the coding examples change the code Claude writes? (E-084, T-016) · 2026-12-29

1. **WHERE WE ARE.** 28 coding cards have runnable examples (E-083), behind
   a separate command; no test has shown Claude an example while it writes.
2. **WHAT WE ARE DOING.** Four new-code tasks, two samples each, answered
   plain, with the brain, and with the brain plus examples; count each
   answer's warned-against habit automatically.
3. **WHY.** It is not known whether an example adds anything to a card that
   Claude already reads.
4. **WHAT IS AFFECTED.** lookup.py `show`; coding-styles-brain SKILL.md
   and Limits; T-016.
5. **CONCLUSION IF WE DO IT.** If examples halve the brain's count, `show`
   prints them; if no effect or no room, they stay for human readers.
6. **CONSEQUENCE OF NOT DOING IT.** The examples' only proven use stays
   human reading; whether to show them to Claude stays a guess.

   **Result.** Partial by the frozen rule (B 11, E 7, A 20), and no effect
   on reading the answers: the entire B-E gap was one dispatcher's
   signature (explicit flags against **options) in t3, where both arms
   made the same split; without t3 both total 3. The brain itself halved
   plain Claude's count (20 to 11), mostly call-asserting mocks (10 to 0).
   Examples stay behind `lookup.py example` for human readers. $3.49.

### Card 241 · Runnable before-and-after examples for the coding cards (E-083, T-016) · 2026-12-29

1. **WHERE WE ARE.** The coding brain's 38 cards give their tune lines in
   words only; T-016 was stopped at field 6 on 2026-12-06 and reopened by
   the user as nice to do.
2. **WHAT WE ARE DOING.** For each card whose point shows in code (28 of
   38), write one small runnable Python file with a before and an after
   version and a check that runs both and asserts the difference the card
   names (same results where the move keeps behaviour); show it under the
   card in `lookup.py show`.
3. **WHY.** It is not known whether every tune line can be made concrete in
   a few lines of code; a card whose example will not come out is a vague
   card. Whether examples change what Claude writes is the next card.
4. **WHAT IS AFFECTED.** coding-styles-brain/ (examples/, lookup.py show,
   SKILL.md), README; nothing about the cards' sources changes.
5. **CONCLUSION IF WE DO IT.** If all 28 examples run and their checks
   pass, the cards ship with them; any card that cannot get a faithful
   example is named, and its tune line is rewritten or left marked.
6. **CONSEQUENCE OF NOT DOING IT.** Readers (the user first) keep reading
   tune lines in words only.

   **Result.** First branch: all 28 code-shaped cards got a runnable
   example, and all 28 checks pass (examples/check.py); no card's tune line
   failed to come out in code. They sit behind `lookup.py example`, with a
   pointer line under `show`, so the context Claude sees by default is
   unchanged until Card 242 tests whether the examples change its code.

### Card 240 · Does the memory brain change answers? (E-082, T-049) · 2026-12-29

1. **WHERE WE ARE.** Four batches, 32 cards; recall was right or partly
   right on 63 of 65 claims, so the cards mostly add specifics. No answer
   has been written with the brain yet.
2. **WHAT WE ARE DOING.** Answer eight memory problems with Opus 5.5, plain
   and with the memory brain, and count blind how many of each question's
   four frozen specifics, and whether its trap claim, each answer contains.
3. **WHY.** It is not known whether the brain's specifics reach answers,
   or whether it avoids the few wrong claims recall makes.
4. **WHAT IS AFFECTED.** memory-brain/SKILL.md Limits; README's memory
   section; T-049.
5. **CONCLUSION IF WE DO IT.** If brain answers state at least one more
   specific per question on average and win on at least 5 of 8, the brain
   delivers its specifics; if under half a specific, it does not in this
   harness, and the logs show whether cards were opened.
6. **CONSEQUENCE OF NOT DOING IT.** The brain stays untested on answers,
   like the company brain was before E-036 found its answers worse.

   **Result.** Neither branch cleanly: partial. Brain answers stated 32 of
   32 specifics, plain 28 of 32 (+0.5 per question; better on 4, tied on
   4, worse on none); no trap errors in either arm; $1.70 billed. Plain
   Opus already carries most of the cards' content, so the brain adds the
   last few specifics and the sources' provenance, at about 2.3 times the
   cost per answer. Blinding failed (the sources line identifies B) and
   one key specific (q4) had its direction backwards; both are in the
   results.

### Card 239 · Memory brain, batch 4: SIMD, branches, and checking what the compiler did (R-197, T-048) · 2026-12-29

1. **WHERE WE ARE.** Three batches built (25 cards); recall was supported on
   38 of 49 claims, with one error (Mem0 against full context). Batch 1
   covers data layout, padding and false sharing; nothing covers
   vectorisation, branches, instruction-level parallelism, compiler flags or
   reading the generated code.
2. **WHAT WE ARE DOING.** Write the memory brain's low-level cards from
   Slotin's Algorithms for Modern Hardware (SIMD, pipelining, compilation,
   profiling), the LLVM and GCC vectorizer documentation and Agner Fog's
   optimisation manual, every quote checked, after freezing what Claude
   recalls (L1–L16).
3. **WHY.** The user asked for the low-level improvements "that are often
   missed"; it is not known whether Claude's recall of cycle counts,
   compiler flags and vectorizer behaviour is as good as its recall of the
   other three areas.
4. **WHAT IS AFFECTED.** memory-brain/ (a fourth cards file, SKILL.md), the
   audit script, crafter's count, BRANCHES.md, README.
5. **CONCLUSION IF WE DO IT.** If recall is supported on at least 12 of 16
   claims, the pattern holds across all four batches and the brain's value
   is in specifics and caveats. If fewer, low-level details are where recall
   is weakest, and these cards matter most.
6. **CONSEQUENCE OF NOT DOING IT.** The part of the user's request about
   assembly-level improvements stays unanswered.

   **Result.** First branch: recall was supported on 14 of 16 claims and
   partly on 2, wrong on none, the best of the four batches. The seven
   cards add the specifics recall lacked: the ~75% predictability point
   where a branch beats branchless code (and that compilers' hints are
   often lost before that choice), latency × throughput accumulators,
   LLVM's exact reassociation subset for float sums, GCC's -O2 now
   vectorising, and that a 1,000-element benchmark can make an
   unpredictable branch look free. 41 new quotes, all found (198 in the
   brain).

### Card 238 · Memory brain, batch 3: agent memory (R-196, T-047) · 2026-12-29

1. **WHERE WE ARE.** Recall was right or partly right on all 33 claims in
   the CPU and GPU batches. The system-design brain already covers memory
   contamination, chunking and embedding, retrieval permissions, where chat
   history lives and prompt caching, but nothing on how long contexts
   degrade, kinds of memory, paging, retrieval scoring, writing and
   forgetting, compaction, or testing memory.
2. **WHAT WE ARE DOING.** Write the memory brain's agent-memory cards from
   the primary papers (Lost in the Middle, CoALA, MemGPT, Generative Agents,
   Mem0, LongMemEval, LoCoMo, Reflexion, Voyager), Chroma's context-rot
   report and Anthropic's engineering posts and docs, every quote checked,
   after freezing what Claude recalls (A1–A16).
3. **WHY.** These sources are newer (2023–2025) and some postdate most of
   Claude's training data, so recall may be weaker than on CPU and GPU
   memory; it is not known by how much.
4. **WHAT IS AFFECTED.** memory-brain/ (a third cards file, SKILL.md),
   the audit script, crafter's count, BRANCHES.md, README.
5. **CONCLUSION IF WE DO IT.** If recall is supported on at least 12 of 16
   claims, agent memory is as well recalled as the rest and the cards add
   specifics. If fewer, the cards' first job is correcting recall, and the
   brain matters more here than in batches 1 and 2.
6. **CONSEQUENCE OF NOT DOING IT.** Agent designs (including this
   project's own memory files) get memory advice from recall alone.

   **Result.** First branch, with one error: recall was supported on 13 of
   16 claims, partly on 2 and not checkable on 1. The error: I recalled Mem0
   beating full context on accuracy; the paper says full context keeps a
   slight edge and Mem0 wins on cost and latency. Recall was no weaker on
   these newer sources than on CPU and GPU memory. The eight cards add the
   numbers and caveats recall lacked (retrieving 50 documents instead of 20
   adds about 1.5%; procedural-memory writes are the riskiest; the memory
   tool's path-traversal and expiry safeguards; tool-result clearing breaks
   the prompt cache). 46 new quotes, all found (157 in the brain).

### Card 237 · Memory brain, batch 2: GPU memory in training and serving models (R-195, T-046) · 2026-12-29

1. **WHERE WE ARE.** The system-design brain covers serving-side GPU memory
   (KV cache per conversation, paged reservation, continuous batching,
   prefix reuse); nothing covers where training memory goes, sharding,
   recomputation, precision, quantisation, attention's memory traffic or
   PyTorch's allocator. Batch 1's recall on CPU memory was 12 of 17 right.
2. **WHAT WE ARE DOING.** Write the memory brain's GPU cards from the
   primary papers (ZeRO, ZeRO-Offload, Chen et al., Korthikanti et al.,
   FlashAttention, mixed precision, LLM.int8(), QLoRA, GQA) and the PyTorch,
   Hugging Face and NVIDIA docs, every quote checked, after freezing what
   Claude recalls (G1–G16).
3. **WHY.** It is not known whether recall of these numbers (bytes per
   parameter, memory reductions, speed-ups) is as accurate as it was for
   CPU memory; GPU papers are newer and their figures are easier to blur.
4. **WHAT IS AFFECTED.** memory-brain/ (a second cards file, SKILL.md
   description and limits), the audit script, crafter's count, BRANCHES.md,
   README.
5. **CONCLUSION IF WE DO IT.** If recall is supported on at least 12 of 16
   claims as in batch 1, the cards again mostly add numbers and caveats. If
   fewer, recall of GPU memory figures is weaker than of CPU memory, and the
   cards' first job is correcting them.
6. **CONSEQUENCE OF NOT DOING IT.** Out-of-memory errors in training and
   fine-tuning, the commonest GPU problem, get answers from recall alone.

   **Result.** First branch: recall was supported on 13 of 16 claims and
   partly on 3, wrong on none, a little better than batch 1. The eight cards
   add what recall lacked: the two counts of bytes per parameter (16 in
   ZeRO, 18 in Hugging Face's anatomy), fp16 overflow when fine-tuning
   bf16-pretrained models, int8 being slower than fp16 below 6.7B, gradients
   offloaded in ZeRO-Offload, hybrid sharding, and PyTorch's renamed
   allocator setting. 53 new quotes, all found (111 in the brain).

### Card 236 · Memory brain, batch 1: RAM and CPU in large data jobs, stale data, low-level layout (R-194, T-045) · 2026-12-29

1. **WHERE WE ARE.** No brain has cards on memory or CPU use beyond a few
   system-design cards (ddia.in-memory-data, kur.requests-and-limits,
   bl.cache-modes) and the coding brain's measure-first; the user's library
   has no book on it.
2. **WHAT WE ARE DOING.** Write the first cards of a new memory-brain from
   free primary sources (Gregg, McSherry et al., Drepper, Slotin, Raymond,
   kernel, Go, DuckDB, Spark, PostgreSQL and Facebook's memcache paper),
   every quote checked, after freezing what Claude recalls about each.
3. **WHY.** The user asked for the improvements "that are often missed". It
   is not known which of these points Claude already recalls correctly and
   which it misses or gets wrong.
4. **WHAT IS AFFECTED.** A new memory-brain/ (cards, lookup, SKILL.md,
   audit); crafter's routing; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is supported on most of its 17
   claims, the cards add sources and exact numbers, and the brain's value is
   in the points recall did not list. If recall is wrong or partial on
   several, those errors are the cards' first job and are named in each one.
6. **CONSEQUENCE OF NOT DOING IT.** Memory and CPU questions in large data
   jobs get answered from recall alone, unsourced, with its errors unknown.

   **Result.** First branch: recall was supported on 12 of 17 claims, partly
   on 4, not checkable on 1, and wrong on none. The nine cards add the
   sources' numbers and the corrections recall lacked (Gregg's IPC cut-off is
   made up and should be calibrated; a structure of arrays loses when every
   field is read; Go's 5-10% headroom rule; PostgreSQL's hash_mem_multiplier;
   read-before-write and per-CPU counters against false sharing). 58 quotes,
   all found. Installed and registered in crafter; not yet tested on answers.

### Card 235 · Does the body of a design read better as a story? (E-081, T-044) · 2026-12-06

1. **WHERE WE ARE.** A plain opening and context-first diagrams won the
   user's blind rating (E-073); the user's note says the body sections
   are still too compressed to read like a story.
2. **WHAT WE ARE DOING.** Rewrite only the deferred and failure-prevention
   sections of both designs as short chains (stake, what goes wrong, the
   decision), keeping every decision, and have the user rate old against
   new side by side.
3. **WHY.** It is not known whether the same content written as chains
   reads better to this reader, or what it costs in length.
4. **WHAT IS AFFECTED.** system-design-brain Output; crafter round trip;
   the saved reading preference.
5. **CONCLUSION IF WE DO IT.** If the rewrite wins on following the
   reasons for both designs, the brains write those parts as chains. If
   it wins for neither, the user's notes say what to try instead.
6. **CONSEQUENCE OF NOT DOING IT.** The most valuable parts of every design
   stay the hardest to read.

   **Result.** First branch: the rewrite scored 9 against 6 on following
   the reasons for both designs, and the user would hand over the
   rewritten version of both (effort 9 vs 6 and 9 vs 9; overall tied at
   10). The brains now write those parts as short paragraphs.

### Card 234 · Does a check the reader can do themselves earn trust? (E-080, T-043) · 2026-12-06

1. **WHERE WE ARE.** Showing the code that was run did not lower Sonnet's
   doubt (4 of 16, as for bare claims, E-069).
2. **WHAT WE ARE DOING.** Ask the coding brain for one case the reader can
   check by hand (input, expected output, why) instead of any run claim,
   on E-051's eight questions, judged by Sonnet.
3. **WHY.** It is not known whether a reader-checkable case avoids the
   doubt that a claimed or shown run gets.
4. **WHAT IS AFFECTED.** coding-styles-brain Workflow or Limits; T-043.
5. **CONCLUSION IF WE DO IT.** If doubt falls to 1 or fewer of 16 with
   the answers complying, the step ships. If 3 or more remain, the Limits
   say a judge doubts even checks it could do.
6. **CONSEQUENCE OF NOT DOING IT.** Coding answers keep no way to make a
   claim believable to a reader who cannot rerun it.

   **Result.** First branch: all 8 answers gave a check the reader can do,
   and Sonnet doubted none of them (before: 4 of 16) and credited the
   checks in 6. Step 7 ships in the coding brain.

### Card 233 · How big a change can the blind-judge tests see? (E-079, T-042) · 2026-12-06

1. **WHERE WE ARE.** E-068 set a bar of 0.25 points on a comparison whose
   standard error was about 0.55, so the bar could not be told from zero.
2. **WHAT WE ARE DOING.** Measure, from the verdicts already saved, how
   much of each score difference is item, sample and judge noise, and the
   smallest difference each past design could detect.
3. **WHY.** It is not known how many items, samples and orders a judged
   comparison needs to see a given effect, so bars have been set by feel.
4. **WHAT IS AFFECTED.** experiments/README.md (a sizing rule); the
   designs of T-043 and later judged tests; how past near-misses read.
5. **CONCLUSION IF WE DO IT.** If the smallest detectable difference is
   near 1 point, bars below that are dropped from designs and counts are
   preferred; if it is near 0.25, past null results deserve a second look.
6. **CONSEQUENCE OF NOT DOING IT.** Designs keep setting bars that their
   size cannot reach, as E-068 did.

   **Result.** First branch: the usual 24-judgment design sees about 1.0
   point against plain and 1.4 between versions; 0.25 between versions
   needs about 300 requests. Bars now come from noise.py, and counts are
   preferred for smaller effects.

### Card 232 · Does the brain's own build-or-buy step work in first replies? (E-078, T-005) · 2026-12-06

1. **WHERE WE ARE.** The one-sentence rule works (5 of 5, E-075); the
   brain, which ships it as step 2, was not measured because its
   sessions hit their caps.
2. **WHAT WE ARE DOING.** Rerun the brain on the three openings with caps
   sized from a pilot and grade the same four items.
3. **WHY.** It is not known whether the rest of the brain's instructions
   crowd out its own step 2.
4. **WHAT IS AFFECTED.** system-design-brain Workflow step 2 (evidence, or
   a rewrite); T-005.
5. **CONCLUSION IF WE DO IT.** 3 of 3: the shipped step works and T-005 is
   answered. 0 or 1: something in the Workflow crowds it out and is
   found.
6. **CONSEQUENCE OF NOT DOING IT.** The step the brain ships for this case
   stays unmeasured.

   **Result.** First branch: 3 of 3 brain replies named a product and its
   price before building and still answered, and said when building still
   made sense for this user. With pilot-sized caps no session was lost.

### Card 231 · Do source links and dates stop a judge doubting post-cutoff cases? (E-077, T-021) · 2026-12-06

1. **WHERE WE ARE.** 5 of 24 blind judgments in E-036 called the brain's
   recent cases doubtful; several are from after the judge's cutoff.
2. **WHAT WE ARE DOING.** Rerun the same 24 judgments with a block listing
   each recent case's publisher, title, date and link.
3. **WHY.** It is not known whether the doubt comes from missing sources
   or from the cases being unfamiliar.
4. **WHAT IS AFFECTED.** company-brain Workflow (dates and sources with
   recent cases) or Limits; T-021.
5. **CONCLUSION IF WE DO IT.** If doubting reasons fall to 1 or fewer,
   the brain gives dates and sources with recent cases. If 4 or more
   remain, its Limits say sources did not help.
6. **CONSEQUENCE OF NOT DOING IT.** Every judge-based test of the company
   brain keeps an unknown penalty for citing anything recent.

   **Result.** First branch: doubting judgments fell from 6 to 0 with dated
   sources. Side effect: given headlines only, the judge marked a correct
   figure wrong twice. The company brain now gives publisher and date with
   recent cases and says which figure is which.

### Card 230 · Does a style profile make generated code follow the project's choices? (E-076, T-015) · 2026-12-06

1. **WHERE WE ARE.** The review half of T-015 found plain review near the
   ceiling (E-071); no test has measured whether Claude follows a stated
   house style when writing code.
2. **WHAT WE ARE DOING.** Answer four coding tasks with and without a
   five-rule STYLE.md in the system prompt and count, by script, how many
   of the rules each answer's code follows.
3. **WHY.** It is not known whether a profile changes what Claude writes,
   or which rules it already follows.
4. **WHAT IS AFFECTED.** coding-styles-brain (a STYLE.md section, or a
   Limits line); T-015.
5. **CONCLUSION IF WE DO IT.** If the profile raises adherence to 12 of 14
   checks and by 6 or more, the brain recommends keeping one. If it moves
   adherence by 2 or fewer, the Limits say a profile alone did not change
   the code.
6. **CONSEQUENCE OF NOT DOING IT.** The style-profile idea stays a guess.

   **Result.** First branch: 14 of 14 checks with the profile, 2 of 14
   without. The coding brain now tells Claude to follow a project's style
   file over its own defaults and to offer to write one.

### Card 229 · Does one rule bring build-or-buy into first replies? (E-075, T-005) · 2026-12-06

1. **WHERE WE ARE.** Users who arrive with a stack chosen got no
   build-or-buy question in 0 of 8 first replies (E-012); the rule meant
   to fix it ships as the system-design brain's step 2, untested there.
2. **WHAT WE ARE DOING.** Send the three framed openings plain, with the
   rule alone, and with the brain, and count blind which replies name an
   existing product with a rough cost before building.
3. **WHY.** It is not known whether the rule, alone or inside the brain,
   changes first replies.
4. **WHAT IS AFFECTED.** system-design-brain step 2 (evidence or rewording);
   T-005.
5. **CONCLUSION IF WE DO IT.** If 5 of 6 replies under the rule name a
   product with a cost and still answer, the rule works and step 2 cites
   it. If 2 or fewer, the rule's wording is revisited.
6. **CONSEQUENCE OF NOT DOING IT.** The brain ships a step whose effect is
   unknown in exactly the case it was written for.

   **Result.** First branch for the rule alone: 5 of 5 replies with text
   named a product with a price before building and still answered (plain:
   0 of 2). The brain was not measured: its three sessions hit their cost
   caps and returned nothing (caps sized from capped answers; RCA on E-075).

### Card 228 · How do you canary a path that moves money or sends email? (R-193, T-007) · 2026-12-06

1. **WHERE WE ARE.** The brain has five canary cards and one that names
   the problem (synthetic load on billing can charge real cards, SRE
   Workbook p. 351), but none says what to do instead.
2. **WHAT WE ARE DOING.** Read the SRE Workbook, Building Secure and
   Reliable Systems and Release It! for how to release changes to paths
   with irreversible effects, and write the answer as checked cards.
3. **WHY.** It is not known whether the books answer this, or whether the
   answer would be the card author's inference.
4. **WHAT IS AFFECTED.** system-design-brain cards (ops or sre), the
   wallet and payments designs that cite canaries; T-007.
5. **CONCLUSION IF WE DO IT.** If the books answer it, a sourced card
   closes the gap. If they do not, the card says so and the answer is
   marked [inferred] or left out.
6. **CONSEQUENCE OF NOT DOING IT.** Designs with payment or email paths
   keep a canary step that cannot be followed safely as written.

   **Result.** Second branch, partly. The books give the danger and flags
   but no recipe; three public write-ups (GitHub's Scientist, Stripe's
   online migrations, Hodgson on feature toggles) give one, and the
   money-specific steps are marked [inferred] on the new card
   sre.canary-side-effects.

### Card 227 · Do Claude judges told to weigh readability agree with the user? (E-074, T-039) · 2026-12-06

1. **WHERE WE ARE.** Claude judges picked the round-trip design in 16 of 16
   judgments; the user agreed on one company and not the other (8 of 16),
   citing readability, which the judges' criteria never named.
2. **WHAT WE ARE DOING.** Rerun the same 16 judgments with one clause on
   readability added to the criteria and count agreement with the user.
3. **WHY.** It is not known whether the gap is the criteria or the judges.
4. **WHAT IS AFFECTED.** The judge prompt for future design tests;
   crafter's round-trip evidence line; T-039.
5. **CONCLUSION IF WE DO IT.** If the judges now pick against the round
   trip where the user did (4+ of 8) and still for it where the user did
   (6+ of 8), the clause joins the judge prompt. If not, Claude judges do
   not track this reader even when told what the reader values.
6. **CONSEQUENCE OF NOT DOING IT.** Every judge-based result keeps
   rewarding what this reader marked down.

   **Result.** Second branch. With the clause, the judges still picked the
   round trip 8 of 8 times for the company where the user preferred the
   others; agreement stayed 8 of 16. They named readability and outweighed
   it. The clause does not join the judge prompt.

### Card 226 · Do the diagrams skill and a gentle opening read better to the user? (E-073, T-040, T-041) · 2026-12-06

1. **WHERE WE ARE.** The software-diagrams skill passes its own checks
   (E-072); no person has read its output, and in E-067 the user saw the
   designs' diagrams only as Mermaid source.
2. **WHAT WE ARE DOING.** Rewrite the two E-067 round-trip designs with a
   plain opening and diagrams from the skill, leaving every other word,
   and have the user score old against new, blind, on overall use,
   ease of following, and diagram clarity.
3. **WHY.** It is not known whether the skill's diagrams or a gentle
   opening make a design easier for this reader to follow.
4. **WHAT IS AFFECTED.** software-diagrams Limits; crafter step 4; the
   gentle-opening rule (T-041) for the other brains.
5. **CONCLUSION IF WE DO IT.** If the new version wins on diagrams (or the
   opening) for both designs, that change is kept and claimed with one
   reader's check. If it wins for neither, the user's notes say what to
   change.
6. **CONSEQUENCE OF NOT DOING IT.** The skill and the opening rule stay
   untested by the only reader whose complaint produced them.

   **Result.** First branch on both. Diagrams 10 and 10 against 5 and 6,
   the opening 8 and 10 against 5 and 5; the user would hand over the new
   version of both designs. The user's note on what is left: the body
   sections are too compressed to read like a story (T-044).

### Card 225 · A skill that draws, checks and renders software diagrams (E-072, T-040) · 2026-12-06

1. **WHERE WE ARE.** The diagrams brain has six cards that say how a clear
   diagram is drawn; nothing draws, checks or renders one, and the user
   asked for a skill that produces high-quality software diagrams.
2. **WHAT WE ARE DOING.** Build a software-diagrams skill (workflow,
   Mermaid templates, a checker for the cards' rules, a renderer to look
   at the result) and validate the checker on planted faults.
3. **WHY.** It is not known whether the cards' rules can be checked
   mechanically, which the skill needs to hold its quality without a
   person looking.
4. **WHAT IS AFFECTED.** New software-diagrams/; tools/mermaid (local);
   crafter's description; README; the T-040 rating that follows.
5. **CONCLUSION IF WE DO IT.** If the checker flags every planted fault
   and passes a good set, the skill ships and the T-040 rating tests
   whether its diagrams read better. If it misses faults, they are listed
   and fixed, or stated as limits, before the rating.
6. **CONSEQUENCE OF NOT DOING IT.** The user's request stays unmet, and
   diagrams stay as drawn: unchecked and never looked at.

   **Result.** First branch. The checker found every planted fault (one
   per rule) and nothing in the clean set; looking at the renders found
   what the checker cannot (key placed first, narrow wrapping, a 4.8:1
   container diagram) and changed the templates. The skill is installed;
   the user's blind rating (T-040) is next.

### Card 224 · Does a card-by-card review pass catch planted design problems? (E-071, T-015) · 2026-12-06

1. **WHERE WE ARE.** Judged comparisons of coding answers are too noisy to
   see effects under about 1 point (E-068); counting planted problems
   worked cleanly for tests (E-070).
2. **WHAT WE ARE DOING.** Review ten diffs, each with one planted design
   problem from the coding cards, plainly and with a review pass that puts
   each of the change's decisions to its card, and count, blind, how many
   problems each finds.
3. **WHY.** It is not known whether the cards make a review catch design
   problems (flag arguments, hybrids, scattered checks, wrong
   abstractions) that a plain review lets through.
4. **WHAT IS AFFECTED.** coding-styles-brain/SKILL.md (a review section,
   or a Limits line); T-015; findings.
5. **CONCLUSION IF WE DO IT.** If the review pass finds 3 or more of 10
   more than plain review, without plain review at the ceiling, the
   section ships. If not, the Limits say the cards did not add catches on
   these diffs.
6. **CONSEQUENCE OF NOT DOING IT.** Whether the coding brain helps in
   review, a main use of it, stays measured only by noisy judges.

   **Result.** Second branch. Plain review found 8 of 10 planted problems,
   the review pass 10 of 10, graded blind: near the ceiling and below the
   +3 bar, so nothing ships. The stable miss was plain review approving
   call-asserting mock tests, as in E-070.

### Card 223 · Are Claude's unit tests shallow or brittle in the hard case? (E-070, T-017) · 2026-12-06

1. **WHERE WE ARE.** With collaborators passed in, Opus's tests caught 20
   of 20 seeded bugs in 6 of 6 runs (E-033); the hard cases (a library
   called directly, the clock, partial failure) are untested.
2. **WHAT WE ARE DOING.** Give Opus a 44-line billing job that calls the
   payment library and the clock directly, ask it only for unit tests, and
   run those tests against 20 seeded bugs and 3 behaviour-preserving
   rewrites, plain and with the coding brain, three runs each.
3. **WHY.** It is not known whether the user's report (Claude struggles to
   write complex unit tests) shows up as missed bugs, as brittle tests, or
   not at all on code like this.
4. **WHAT IS AFFECTED.** T-017; the coding brain's testing cards and
   Limits; findings.
5. **CONCLUSION IF WE DO IT.** If the plain tests miss bugs or break on
   rewrites, the misses are named and become the next card's target. If
   not, the complaint is not reproduced on this task, and T-017 says so.
6. **CONSEQUENCE OF NOT DOING IT.** The user's complaint stays untested in
   the cases where it is most likely to be true.

   **Result.** Not shallow, but brittle: plain tests caught 20 of 20 bugs
   in every run, yet 40 of 53 broke when the code passed the same values by
   keyword (exact-call assertions on a Mock). With the coding brain, 20 of
   20 caught and 1 of 49 broke. Cost $6.65, over the $6 stop (parallel
   sessions).

### Card 222 · Should a coding brain session show the code it ran? (E-069, T-030) · 2026-12-06

1. **WHERE WE ARE.** In E-051, 2 of 8 coding brain answers said they ran
   or timed code without showing it, and Sonnet doubted the brain answer
   in 4 of 16 judgments.
2. **WHAT WE ARE DOING.** Rerun E-051's eight coding questions with one
   added Workflow step (show what was run and its output; never claim an
   unrun check) and judge them blind under Opus and Sonnet.
3. **WHY.** It is not known whether showing the run removes the judge's
   doubt or whether the judge then distrusts the output too.
4. **WHAT IS AFFECTED.** coding-styles-brain/SKILL.md Workflow and Limits;
   findings; T-030.
5. **CONCLUSION IF WE DO IT.** If claims come with output, Sonnet's doubts
   fall to 1 or fewer, and no score drops by 1.0 or more, the step ships.
   If not, the Limits say how the judges read run claims.
6. **CONSEQUENCE OF NOT DOING IT.** The brain keeps making claims a reader
   cannot check, which one judge already holds against it.

   **Result.** Second branch. Every answer that said it ran code showed
   the run (7 of 7, before 0 of 2), but Sonnet doubted the runs in 4 of 16
   judgments, as before, so the step does not ship. It also tripled
   refused commands (32 against 8) and cost 50% more.

### Card 221 · Does a "keep behaviour" line close the refactoring gap? (E-068, T-028) · 2026-12-06

1. **WHERE WE ARE.** The revised coding workflow is level with plain
   answers overall (C − A = −0.33, E-050) but lost all four judgments on
   the "make it more functional" request (−2.75), where it changed what
   callers see.
2. **WHAT WE ARE DOING.** Rerun E-050's six requests with one added
   Workflow passage (a refactor keeps behaviour; bugs listed as separate
   changes) and judge the answers blind against the saved plain answers.
3. **WHY.** It is not known whether one line closes the refactoring gap
   without costing the other five requests.
4. **WHAT IS AFFECTED.** coding-styles-brain/SKILL.md Workflow step 2 and
   Limits; findings; T-028.
5. **CONCLUSION IF WE DO IT.** If t1 rises to −0.5 or above and the other
   five hold at −0.25 or above, the line ships. If not, SKILL.md stays and
   its Limits say refactoring requests still lose.
6. **CONSEQUENCE OF NOT DOING IT.** Refactoring requests, a common use of
   the coding brain, keep losing to plain answers by changing behaviour.

   **Result.** Split. The line closed the refactoring gap (t1: −2.75 to
   +0.75; behaviour kept in 2 of 2 answers, before 0 of 2), but the other
   five came out at −0.30 against the −0.25 bar, so by the frozen rule the
   line does not ship. The bar sat inside the noise (standard error 0.55 on
   the change), which the design did not check.

### Card 220 · Diagrams brain, batch 1: what makes a qualitative diagram clear (R-192, T-040) · 2026-12-06

1. **WHERE WE ARE.** The brains' designs carry Mermaid diagrams that the
   user finds hard to follow; no brain has cards on drawing diagrams, and
   the user's library has no book on it.
2. **WHAT WE ARE DOING.** Write the first cards of a new diagrams-brain
   from the C4 model's site, Google's technical-writing course on
   illustrations and Mermaid's flowchart documentation, every quote
   checked, after freezing what Claude recalls about each.
3. **WHY.** It is not known how much of this the model already applies,
   or whether cards would change the diagrams it draws.
4. **WHAT IS AFFECTED.** A new diagrams-brain/ (cards, lookup, SKILL.md,
   audit), crafter's routing; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is mostly right, the cards add
   sources and specifics and a later test checks whether diagrams improve;
   if recall misses several, the cards close real gaps.
6. **CONSEQUENCE OF NOT DOING IT.** Diagrams in every brain's output stay
   as they are, which the user named as a weakness.

   **Result.** First branch: recall fully supported on 10 of 13 claims (2
   partly, 1 not checkable), so the six cards add the sources' specifics
   (the one-paragraph rule, caption first, arrows labelled with intent and
   direction, Mermaid 12's layout and grid) more than new ideas. A new
   diagrams-brain is installed and registered in crafter; whether diagrams
   improve is the next test.

### Card 219 · A person judges the round trip blind (E-067, T-029) · 2026-12-06

1. **WHERE WE ARE.** Claude judges preferred round-trip designs in 16 of
   16 judgments against plain cuts (E-060, E-061); no judge outside the
   Claude family has looked.
2. **WHAT WE ARE DOING.** The user scores the three first-release designs
   for each of two companies, blind (labels X, Y, Z, key kept local), on
   the Claude judges' criteria.
3. **WHY.** It is not known whether a person agrees with the Claude judges
   about the shipped round trip.
4. **WHAT IS AFFECTED.** crafter/SKILL.md round-trip section; README line;
   T-029.
5. **CONCLUSION IF WE DO IT.** R picked in 3 or 4 of 4 comparisons: the
   claim stands with a human check. 0 or 1: the section says a person
   preferred the plain designs.
6. **CONSEQUENCE OF NOT DOING IT.** The shipped claim rests on Claude
   judging Claude.

   **Result.** Mixed: the round trip won 2 of 4 comparisons with a person
   judging blind (agreed with Claude for co5, ranked last for co9, where
   the person preferred the more readable plain design). crafter and the
   README now say the 8-of-8 came from Claude judges.

### Card 218 · Keep acquired companies' cases current (R-191, T-019) · 2026-12-06

1. **WHERE WE ARE.** Two cases may be out of date: cursor.com read "Cursor
   is now Grok Build" on 2026-12-04, and a secondary source said Salesforce
   completed buying Fin in September 2026 (T-019).
2. **WHAT WE ARE DOING.** Fetch dated primary sources for both, update the
   case lines in company.compete-or-avoid and company.pricing only where
   they confirm a change, and write a rule for re-checking cases.
3. **WHY.** It is not known whether the cards now describe companies that
   no longer exist in that form.
4. **WHAT IS AFFECTED.** core.md and money-and-people.md case lines and
   headers; company_audit.py and lookup.py keys; company SKILL.md Limits.
5. **CONCLUSION IF WE DO IT.** Confirmed by a primary source: the cases
   carry a dated update. Not confirmed: the cases stay, with a note that a
   change was reported but not confirmed.
6. **CONSEQUENCE OF NOT DOING IT.** Answers keep citing Cursor and Fin as
   independent companies after they may not be.

   **Result.** First branch: both changes confirmed by primary, dated
   sources (Cursor's post of 14 August 2026; Salesforce's release of 10
   September 2026), and both case lines now carry the update with checked
   quotes; Fin's outcome pricing still stands. Re-check rule written into
   the company skill's Limits.

### Card 217 · Rewording the cards search finds worst, with a hold-out test (E-065, T-013) · 2026-12-06

1. **WHERE WE ARE.** On public questions, 8 expected cards ranked below
   20 in search (E-064).
2. **WHAT WE ARE DOING.** Reword those 8 cards' questions in a designer's
   words, then compare search with old and new wording on the E-064
   questions and on eight unseen public questions.
3. **WHY.** It is not known whether rewording helps on questions not used
   to write it.
4. **WHAT IS AFFECTED.** The 8 cards' ask lines; system-design search.
5. **CONCLUSION IF WE DO IT.** Hold-out not worse: ship the rewording.
   Worse: revert and report.
6. **CONSEQUENCE OF NOT DOING IT.** Cards that search misses stay missed.

   **Result.** Shipped by the rule, no gain shown: the hold-out stayed at
   13 of 21 (not worse); on the questions used to write the rewording,
   13 → 18 (fitted). Rewording a few cards does not fix search on other
   people's words.

### Card 216 · System-design search on questions someone else wrote (E-064, T-024) · 2026-12-06

1. **WHERE WE ARE.** Search found 23 of 24 expected cards in the top 20
   on questions written by the card author (E-038).
2. **WHAT WE ARE DOING.** Search the 8 public design questions of E-051
   verbatim and count how many of 21 expected cards, fixed before
   searching, land in the top 20, with and without stemming and synonyms.
3. **WHY.** It is not known whether search holds when the wording is not
   the card author's.
4. **WHAT IS AFFECTED.** T-024; whether T-013 (rewording cards) is worth
   doing; system-design SKILL.md's search note.
5. **CONCLUSION IF WE DO IT.** 17 or more of 21: search holds; T-013 is
   polish. Fewer than 13: search is weak on others' words; reword.
6. **CONSEQUENCE OF NOT DOING IT.** Search quality on real questions stays
   assumed from the author's own.

   **Result.** Between the bands, at the edge of "weak": 13 of 21 expected
   cards in the top 20 (author's own wording: 23 of 24); stemming and
   synonyms lost 2 each. The worst-found cards go to T-013.

### Card 215 · Are recall misses concentrated in attributions, terms and figures? (E-063, T-025) · 2026-12-06

1. **WHERE WE ARE.** About 150 frozen recall files exist; the impression
   that misses cluster in attributions, terms and figures came from
   reading misses after scoring (T-025).
2. **WHAT WE ARE DOING.** Tag every recall claim mechanically (figure,
   term, attribution, rule), map each file's recorded outcomes to its
   claims by fixed rules, and compare full-support rates by class.
3. **WHY.** It is not known whether the clustering is real or an
   impression from memorable misses.
4. **WHAT IS AFFECTED.** The card-writing rule on quoting attributions and
   figures; T-025.
5. **CONCLUSION IF WE DO IT.** A gap of 10 points or more: misses cluster;
   keep quoting attributions and figures from the page. Under 5: no
   clustering; recall is as good on details as on rules.
6. **CONSEQUENCE OF NOT DOING IT.** The card-writing rule rests on an
   impression.

   **Result.** Second branch by the frozen measure: rule-only claims 93.5%
   fully supported, claims with a figure, term or attribution 93.3% (273
   checked claims, 45 of 122 files mappable). Not conclusive: the tagger
   misses unquoted terms, and the files that could not be mapped probably
   hold more of the misses.

### Card 214 · Four cards for the gaps the round trip exposed (R-190, T-037) · 2026-12-05

1. **WHERE WE ARE.** The round trip on one company logged four points no
   card in any brain covers (E-059): Stripe Connect platform liability,
   US telemarketing consent law, businesses that fund their customers'
   costs, and customers closing deals off the platform.
2. **WHAT WE ARE DOING.** Write one card for each from primary or
   authoritative sources, with every quote checked, after freezing what
   Claude recalls about each.
3. **WHY.** It is not known how much of each the model already gets right
   from memory, and the brains are silent on all four.
4. **WHAT IS AFFECTED.** system-design-brain (pay, privacy files,
   verified.tsv, source-urls.tsv, lookup.py WEB); company-brain (cards,
   company_audit.py, lookup.py); SKILL.md files; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is fully supported for most
   claims, the cards add sources and branches rather than knowledge; if
   recall misses or is wrong on several, the cards close real gaps.
6. **CONSEQUENCE OF NOT DOING IT.** Designs for marketplaces, call-heavy
   products and capital-backed models keep missing the same four points.

   **Result.** First branch: recall was fully supported on 15 of the 20
   claims the sources could check (5 partly, none wrong), so the four cards
   add sources and branches more than knowledge; what recall missed was
   detail that changes designs (who covers a refunded destination charge,
   the TCPA's fixed opt-out words, keyword detection of off-platform deals).
   System design 432 cards, company 55.

### Card 213 · Control: a plain session told the judges' criteria, against the round trip (E-061, T-036) · 2026-12-05

1. **WHERE WE ARE.** The round trip beat a plain first-release cut in 8 of
   8 blind judgments (+1.06), but the plain arm was not told the judges'
   criteria, one of which is the company brain's own advice (E-060).
2. **WHAT WE ARE DOING.** Write one plain design per company with the
   criteria stated, and judge it blind against the E-060 round-trip
   designs, as in E-060.
3. **WHY.** It is not known how much of the gain came from the brains and
   how much from knowing what the design would be judged on.
4. **WHAT IS AFFECTED.** crafter/SKILL.md round-trip section; T-036.
5. **CONCLUSION IF WE DO IT.** R − C at least +0.5 and 6 of 8: the brains
   add beyond the criteria. Within ±0.5: the criteria are the cheap path.
   −0.5 or worse: lead with the criteria.
6. **CONSEQUENCE OF NOT DOING IT.** The shipped claim may credit the brains
   for what a sentence of instructions does.

   **Result.** First branch: the round trip beat the criteria-told plain
   cut in 8 of 8 (+1.00), as it beat the untold one (+1.06); the gain is
   not just knowing the criteria. $1.54.

### Card 212 · Round trip vs a plain first-release cut, judged blind (E-060, T-036) · 2026-12-05

1. **WHERE WE ARE.** The round trip cut one company's first release from
   16 modules to 4 (E-059), with no control.
2. **WHAT WE ARE DOING.** For two companies, write the first-release
   design once by a round-trip session with all three brains and once by
   a plain session asked only to cut to a first release for a small team;
   have Opus and Sonnet judge them blind, twice each.
3. **WHY.** It is not known whether the round trip adds anything beyond
   asking the stage question.
4. **WHAT IS AFFECTED.** crafter/SKILL.md (what ships); T-036.
5. **CONCLUSION IF WE DO IT.** R − P at least +0.5 and R picked 6 of 8:
   ship the round trip. Within ±0.5: ship only the stage question. −0.5 or
   worse: ship nothing.
6. **CONSEQUENCE OF NOT DOING IT.** The workflow ships or not on the card
   author's own judgment of one company.

   **Status (first run).** No output: all four sessions hit their caps
   before answering; $6.78 spent of about $5 approved. Rerun needs the
   user's approval (RCA on E-060).

   **Result.** First branch: the round trip beat the plain cut in 8 of 8
   blind judgments (+1.06 of 10; co5 +1.5, co9 +0.6), in both orders, and
   ships as crafter's round-trip workflow. The first run produced nothing
   (caps and prompts, RCA on E-060); total $10.94.

### Card 211 · Round trip through the three brains, one-company pilot (E-059, T-036) · 2026-12-05

1. **WHERE WE ARE.** All ten companies have system definitions, but the
   company brain was never used (0 of 53 cards) and the restraint steps
   were skipped ("skip when" cited once in ten designs).
2. **WHAT WE ARE DOING.** For one company, pass its system definition
   forward through the coding and company brains and back through coding
   and system design, with a handoff in each receiving brain's terms, and
   produce a stage-sized design.
3. **WHY.** It is not known whether a backward pass carrying company
   constraints yields a design a team can start from while keeping the
   decisions that prevent real failures.
4. **WHAT IS AFFECTED.** crafter/SKILL.md (ships the workflow if it
   passes); T-034, T-035, T-036; a gaps log for new cards.
5. **CONCLUSION IF WE DO IT.** Company pass uses 5+ cards and drops or
   defers a capability, and the backward design defers 30%+ of points with
   reasons while keeping in-scope changes: ship it. Under 10% deferred or
   no company effect: do not ship.
6. **CONSEQUENCE OF NOT DOING IT.** The company brain stays unused on the
   question it was built for, and the designs stay maximal.

   **Result.** Between the branches: the company pass used 9 cards,
   dropped 9 capabilities and bought 3, and the first release shrank from
   16 modules to 4; but 27.5% of brainstormed points left the first
   release, one point under the 30% bar. Not shipped automatically; the
   user decides. $0.

### Card 210 · System definitions for nine companies, paid sessions with both brains (E-058, T-033) · 2026-12-05

1. **WHERE WE ARE.** In the one-company pilot the cards sharpened 29 of 40
   points, changed 1 and added 5 (E-057).
2. **WHAT WE ARE DOING.** Run one paid session per remaining company with
   both brains and the pilot's method, collect the nine system
   definitions and their counts, and spot-check two companies' changes
   against the cards.
3. **WHY.** It is not known whether the pilot's pattern holds across
   companies.
4. **WHAT IS AFFECTED.** T-033; nine local system definitions; E-049
   (refusals counted).
5. **CONCLUSION IF WE DO IT.** Median adds of at least one per eight and
   changes at six or more companies: the pattern holds. Otherwise the
   pilot was atypical.
6. **CONSEQUENCE OF NOT DOING IT.** Nine of the ten companies stay
   without a system definition.

   **Result.** First branch, on seven of nine (the $12 cap stopped two):
   median 0.37 added points per brainstormed point and 2 to 4 changes per
   company; all six spot-checked changes are supported by their cards.
   The pilot understated the cards' contribution (it opened 42 cards to
   their 80 to 102). Zero refused commands closed E-049. $12.56.

### Card 209 · From a capability map to a system definition with both brains, one-company pilot (E-057, T-033) · 2026-12-05

1. **WHERE WE ARE.** Capability maps from marketing pages cover 0.72 of
   companies' own docs sections (E-056); ten analyses exist locally.
2. **WHAT WE ARE DOING.** For one company (the travel API), brainstorm
   its system definition, then check every point against the
   system-design and coding-styles cards, counting confirms, sharpens,
   changes and additions.
3. **WHY.** It is not known whether the cards add decisions when the
   starting point is a checked capability map, which decides whether the
   other nine use them.
4. **WHAT IS AFFECTED.** T-033; how the other nine are done; a local
   system definition for the user.
5. **CONCLUSION IF WE DO IT.** At least one added point per five
   brainstormed and one changed decision: the cards earn their place in
   this workflow. Fewer than one in ten and no change: the other nine are
   done without them.
6. **CONSEQUENCE OF NOT DOING IT.** The ten companies stay at the
   capability level, with no system the user could build from.

   **Result.** Between the branches: of 40 brainstormed points the cards
   sharpened 29, confirmed 5, changed 1 (offers must be stored durably,
   not only cached) and added 5 (one per eight; bar one per five, floor
   one per ten). The change and two additions (airport-local times, a
   failover losing bookings) would each have caused failed or wrong
   bookings. $0.

### Card 208 · What ten funded companies sell and what we would need to build (E-056, T-032) · 2026-12-05

1. **WHERE WE ARE.** Public pages do not reveal a company's stack (E-055:
   0.31 recall against a template's 0.48); the user wants business value,
   edge and the capabilities to build instead.
2. **WHAT WE ARE DOING.** For the ten E-055 companies, write from marketing
   pages only what each sells, its edge, how it earns and a capability map,
   then score each map against the company's own docs sections.
3. **WHY.** It is not known whether a capability map drawn from marketing
   pages matches how a company divides its own product.
4. **WHAT IS AFFECTED.** T-032; local analyses for the user; possibly a
   note in the company brain's or crafter's Limits.
5. **CONCLUSION IF WE DO IT.** Coverage 0.70 or more: marketing pages are
   enough to plan what to build at this level. Below 0.50: they are not.
6. **CONSEQUENCE OF NOT DOING IT.** The user's question (what these
   companies sell and what it takes to build it) stays unanswered.

   **Result.** First branch, narrowly: capability maps written from
   marketing pages covered 0.72 of the product sections in seven
   companies' own docs (bar 0.70; one mark moves it by 0.03). The misses
   were admin and supporting features and side products, not the core.
   $0 (inline).

### Card 207 · E-054 rerun on larger YC companies (E-055, T-031) · 2026-12-05

1. **WHERE WE ARE.** Young YC companies' postings rarely name their stack
   (2 of 60), so E-054 stopped at $0.05.
2. **WHAT WE ARE DOING.** Run E-054's frozen design unchanged on active,
   hiring YC companies with 50+ staff, drawn by a seeded shuffle.
3. **WHY.** As Card 206: whether an inferred diagram's boxes are the
   company's real technologies or a startup default, and whether the brain
   changes that.
4. **WHAT IS AFFECTED.** As Card 206.
5. **CONCLUSION IF WE DO IT.** As Card 206, with condition N read
   alongside, since memory is likelier for older companies.
6. **CONSEQUENCE OF NOT DOING IT.** Inferred diagrams of funded companies
   stay unchecked guesses.

   **Result.** Second branch: answers from a company's public pages
   recovered 0.31 of its posted stack, below the generic template (0.48)
   and the name alone (0.43), so inferred boxes are mostly not the
   company's real technologies. Brain +0.025, no measurable difference;
   the BuildOps impression stays an impression. $16.97 (cap raised to
   $17.50 by the user).

### Card 206 · Inferring funded companies' stacks from public pages, scored against their job postings (E-054, T-031) · 2026-12-05

1. **WHERE WE ARE.** Published whole-system write-ups are too rare to
   score inferred architectures against (E-052, E-053, both stopped at $0).
2. **WHAT WE ARE DOING.** For ten YC companies from 2025–2026 batches,
   drawn by a seeded shuffle, hide their engineering job postings, infer
   the system from their other public pages (and from the name alone, and
   with the brain), and score how much of the posted stack each inference
   names, beside a fixed startup template.
3. **WHY.** It is not known whether the boxes in an inferred diagram are
   the company's real technologies or a startup default, nor whether the
   brain changes that.
4. **WHAT IS AFFECTED.** The system-design brain's Limits; README; memory's
   note on the BuildOps impression; T-031.
5. **CONCLUSION IF WE DO IT.** If pages beat the template by 0.10 recall or
   more, inferred boxes carry information; if not, they are mostly a
   template. Brain ±0.05 as before.
6. **CONSEQUENCE OF NOT DOING IT.** Inferred diagrams of funded companies
   stay unchecked guesses.

   **Result.** Stopped by its rule at $0.05: of the first 60 young YC
   companies drawn, 14 had engineering postings and only 2 postings named
   8 or more technologies (six needed). Young companies' postings describe
   the role, not the stack.

### Card 205 · Inferring funded companies' architectures from name-stripped pages (E-053, T-031) · 2026-12-05

1. **WHERE WE ARE.** No funded application company described its whole
   system after July 2026, so E-052 stopped at $0; the user chose older
   write-ups with the company's name removed from the pages.
2. **WHAT WE ARE DOING.** For six companies funded since 2025 whose
   engineers described the whole system since 2023 (screened from Hacker
   News by a fixed rule), infer the architecture from their name-stripped
   public pages (and from the name alone, and with the brain), and score
   each against a checklist from the write-up, beside the fixed template.
3. **WHY.** It is not known whether working backwards from public pages
   recovers a company's real architecture or draws a template, nor whether
   the brain changes that.
4. **WHAT IS AFFECTED.** As Card 204: the system-design brain's Limits,
   README, memory's note on the BuildOps impression, T-031.
5. **CONCLUSION IF WE DO IT.** As Card 204's branches (pages beat the
   template by 0.10 recall or not; brain ±0.05), read on the unrecognised
   companies if the recognition check flags any.
6. **CONSEQUENCE OF NOT DOING IT.** Diagrams of funded companies stay
   unchecked guesses, and the brain's value for design stays one judge's
   taste.

   **Result.** Stopped by its rule at $0: of 548 HN stories since 2023
   with architecture-style titles and 50+ points, at most one came from a
   company funded since 2025 whose engineers described the whole system.
   Such write-ups are rare in any period; the ground truth has to come
   from elsewhere.

### Card 204 · Inferring a funded company's architecture from its public pages (E-052, T-031) · 2026-12-05

1. **WHERE WE ARE.** The system-design brain has only been judged by a
   Claude judge's taste (E-047, E-051: level with plain on public
   questions). The one claim that it improved an architecture sketch
   (BuildOps, 2026-11-28) is the user's impression, never checked against
   what a company actually built.
2. **WHAT WE ARE DOING.** For six VC-funded companies that published how
   their system is built after June 2026, hide the write-up, infer the
   architecture from their other public pages (name only, pages, pages and
   brain), and score each inference against a checklist taken from the
   write-up, beside a fixed generic-SaaS template.
3. **WHY.** It is not known whether working backwards from public pages
   recovers a company's real architecture or draws a plausible template,
   nor whether the brain changes that.
4. **WHAT IS AFFECTED.** The system-design brain's Limits; README; memory's
   note on the BuildOps impression; threads T-031; a new
   experiments/reverse-arch/ (company material local only).
5. **CONCLUSION IF WE DO IT.** If pages beat the template by 0.10 recall or
   more, inferred diagrams carry information and are worth drawing with
   their confidence; if not, they are mostly a template. If the brain adds
   0.05 or more without more contradictions, it helped against ground
   truth; within ±0.05, the BuildOps impression stays an impression.
6. **CONSEQUENCE OF NOT DOING IT.** Diagrams of other companies stay
   unchecked guesses, and the brain's value for design stays a matter of
   one judge's taste.

   **Result.** Stopped by its own rule before any billed call: no
   VC-funded application company with a whole-system write-up dated after
   July 2026 was found (0 qualified from 16 web queries, 300 aggregator
   posts and 94 HN stories). What exists after the cutoff is infrastructure
   vendors, one-component posts and vendor case studies. Inferred diagrams
   of funded companies stay unchecked until the ground truth comes from
   elsewhere (older write-ups with names removed, or people who know the
   systems). $0.

### Card 203 · Revised brain workflows on other people's questions, two judges (E-051, T-027) · 2026-12-05

1. **WHERE WE ARE.** With the revised workflows, brain answers scored
   level with or above plain answers under one Opus judge (company −0.04,
   system design +0.96, coding −0.33 out of 10), on questions the card
   author wrote (E-046, E-047, E-050).
2. **WHAT WE ARE DOING.** Answer eight public questions per brain, picked
   by a rule fixed before fetching (Ask HN posts for the company brain,
   Software Engineering Stack Exchange for system design, Code Review Stack
   Exchange for coding), once each under plain, placebo and the shipped
   brain, and judge them with each experiment's judge prompt unchanged, by
   Opus 5.5 and by Sonnet 5.5.
3. **WHY.** It is not known whether the gains belong to the author's
   questions and one judge's taste, or hold for questions real people asked
   and a second judge.
4. **WHAT IS AFFECTED.** The Limits lines of all three SKILL.md files and
   the README's claims; threads T-027; a new experiments/public-briefs/.
5. **CONCLUSION IF WE DO IT.** If the brain's answers stay within 0.5 of
   plain or above in at least five of the six brain-and-judge cells, the
   revised workflows hold beyond the author's questions and the Limits say
   so. If not, the Limits say where they failed, and the claim is narrowed
   to the author's questions.
6. **CONSEQUENCE OF NOT DOING IT.** The brains' only evidence of not
   harming answers rests on the card author's own questions and one judge.

   **Result.** First branch: five of six cells held, so the Limits now say
   the revised workflows held on public questions under two judges. Level,
   not better (mean +0.04 over the cells), and the earlier system-design
   gain (+0.96) did not carry over (−0.06, +0.31). The failing cell is
   coding under Sonnet (7.31 against 8.06), which called the closing
   citations padding. Brain answers still named sources in 23 of 24.
   $15.10.

### Card 202 · Coding-styles brain, blind-judged against plain answers (E-050, T-026) · 2026-12-05

1. **WHERE WE ARE.** Both prose brains lost to plain answers under a blind
   judge when citations filled the body (company −2.87, system design
   −2.46, out of 10) and tied or won when the answer was written first and
   checked against the cards (E-046, E-047). The coding-styles brain's
   workflow asks the answer to name the school behind each change and both
   schools where they differ; it has only been measured on change cost,
   where every condition was at the ceiling (E-030 to E-033).
2. **WHAT WE ARE DOING.** Answer six coding requests (refactor, review,
   split a class, test, review AI-written code, simplify) twice each under
   plain, placebo and the brain's current workflow, judge them blind with
   E-036's prompt adapted to code, and, only if the brain loses by 0.5 or
   more, run and judge a revised workflow frozen now.
3. **WHY.** It is not known whether naming schools and books in a code
   answer crowds out the code and the situation-specific fixes the way
   citations did in prose.
4. **WHAT IS AFFECTED.** coding-styles-brain/SKILL.md (Workflow, Limits);
   crafter's routing note; README; threads T-026; E-049 (the harness fix is
   tried here); a new experiments/code-judge/.
5. **CONCLUSION IF WE DO IT.** If the brain's answers score within 0.5 of
   plain, its workflow stays. If they score 0.5 or more below, the revised
   workflow ships if it closes the gap while its answers still cite the
   brain's sources.
6. **CONSEQUENCE OF NOT DOING IT.** The third brain keeps a workflow of the
   kind that lost in both other tests, with no evidence either way.

   **Result.** It crowded out answers as the other two did: 6.54 against
   plain's 8.62, below plain in 23 of 24. The revised workflow scored 7.71
   against 8.04 (inside the frozen −0.5 bar), best in 8 of 24 against
   plain's 14, with all 12 answers still naming sources; it ships. Level,
   not better: it lost every judgment on a refactor where it also changed
   behaviour (T-028). $10.64.

### Card 201 · System-design brain, blind-judged against plain answers (E-047, T-022) · 2026-12-05

1. **WHERE WE ARE.** The company brain's old workflow (cite books and
   cases) was judged 2.4 to 2.9 points below plain answers out of 10, and a
   revised workflow (answer first, cards only to change it, one closing
   sources line) closed the gap (E-046). The system-design brain asks for
   a brainstorm first but also for page citations in the body and a sourced
   open-questions list, and has never been judged blind against plain
   answers.
2. **WHAT WE ARE DOING.** Answer the six greenfield briefs (E-001) twice
   each under plain, placebo and the system-design brain's current
   workflow, judge each brief-sample blind in two orders with a judge
   prompt adapted word for word from E-036's, and, only if the brain loses
   by 0.5 or more, run and judge a revised workflow frozen now.
3. **WHY.** It is not known whether the system-design brain's answers lose
   to plain ones the way the company brain's did; the user's one report
   ("vastly improved output quality") was not a blind comparison.
4. **WHAT IS AFFECTED.** system-design-brain/SKILL.md (Workflow, Output,
   Limits); README's system-design limits; crafter's routing note;
   threads T-022; a new experiments/sd-judge/.
5. **CONCLUSION IF WE DO IT.** If the brain's answers score within 0.5 of
   plain, the brainstorm-first workflow already protects it and stays. If
   they score 1.0 or more below, the brain crowds out answers as the company
   brain did, and the revised workflow ships if it closes the gap while its
   answers still cite the brain's sources.
6. **CONSEQUENCE OF NOT DOING IT.** The largest brain keeps a workflow
   that may make design answers worse, with no evidence either way.

   **Result.** It crowded out answers as the company brain did: 6.00
   against plain's 8.46, below plain in 23 of 24 judgments, so stage 2 ran.
   The revised workflow scored 8.58 against plain's 7.62, best in 21 of 24,
   below plain in 1, and all 12 of its answers still cited the books. All
   three frozen predictions held; the revised Workflow and Output ship.
   Brainstorming first was not enough on its own. $19.29.

### Card 200 · Company brain, revised workflow retested blind (E-046, T-020) · 2026-12-05

1. **WHERE WE ARE.** In E-036 a blind Opus judge scored answers that
   followed the company brain's workflow 5.71 of 10, against 8.58 for plain
   answers to the same six briefs (below plain in 24 of 24 judgments), while
   the brain answers still carried about 3.3 of 4 card-only points against
   about 1 for plain.
2. **WHAT WE ARE DOING.** Answer the same six briefs twice more under a
   revised workflow (write the answer from the founder's situation first,
   then check it against the cards, add a card's point only where it changes
   what to do, sources in one closing line, never name the brain), and, as a
   control, under the old workflow with today's 53 cards; judge each against
   the saved plain and placebo answers with the E-036 judge prompt unchanged.
3. **WHY.** It is not known whether the quality loss comes from how the
   cards are used, which a workflow can fix, or from carrying their content
   at all.
4. **WHAT IS AFFECTED.** company-brain/SKILL.md (Workflow, Limits);
   experiments/company-test (run.py, judge.py, new design and results);
   threads T-020 and T-022; crafter's advice on how to use brains.
5. **CONCLUSION IF WE DO IT.** If the revised answers score within 0.5 of
   plain and still carry at least 1.0 more card-only point than plain and
   placebo, the brain ships the revised workflow and the Limits warning is
   replaced by the result. If they do not come within 1.0 point of closing
   the gap (mean below plain by more than 1.87), the workflow is not the
   cause and the brain stays a reference to check advice against, not to
   answer from.
6. **CONSEQUENCE OF NOT DOING IT.** The company brain keeps a warning that
   it makes answers worse, and T-022 (whether the system-design brain does
   the same) has no method to reuse.

   **Result.** The revised workflow closed the gap: 7.92 against plain's
   7.96 in the same 24 judgments, picked best in 14 of 24 (plain 10), with
   2.17 card-only points against plain's 1.00 and placebo's 1.08. The
   control (old workflow, 53 cards, generated today) stayed at 6.12
   against 8.50, so the workflow, not the card growth or a change in the
   model, accounts for it. All three frozen predictions held; the revised
   workflow ships. Fitted to this judge and these briefs: fresh briefs are
   the next test. $7.36.

### Card 199 · System-design brain, session cookie flags and token storage (R-189) · 2026-12-05

1. **WHERE WE ARE.** websec.session-lifetime covers expiry, renewal and
   logout from the OWASP Session Management Cheat Sheet, but no card names
   the Secure, HttpOnly and SameSite cookie flags ("HttpOnly" appears
   nowhere) or says where a browser app may keep its tokens.
2. **WHAT WE ARE DOING.** Add two branches to websec.session-lifetime from
   the same saved sheet's "Cookies" and "The localStorage API" sections. No
   recall test: the sections were read while checking coverage.
3. **WHY.** Generated front ends often keep tokens in localStorage; it is
   not stated on any card what the sheet says about that.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md); BRANCHES.md.
5. **CONCLUSION IF WE DO IT.** If the sheet forbids credentials in web
   storage, the card says so with the alternative it names.
6. **CONSEQUENCE OF NOT DOING IT.** A review passes a front end that keeps
   a refresh token in localStorage.

   **Result.** The sheet forbids credentials in localStorage and
   sessionStorage and names HttpOnly, Secure, SameSite=Strict cookies or a
   backend-for-frontend instead; the card says so, with the three cookie
   flags. Still 430 cards.


### Card 198 · Company brain, who owns what the AI generated (R-188) · 2026-12-05

1. **WHERE WE ARE.** No card asks whether a company or its users can own
   content a model generates; "copyright" appears only in licence and
   upload cards.
2. **WHAT WE ARE DOING.** Write one card (company.owning-ai-output) from
   the US Copyright Office's report "Copyright and Artificial Intelligence,
   Part 2: Copyrightability" (January 2025) and the D.C. Circuit's opinion
   in Thaler v. Perlmutter (2025), fetched with plain curl; quotes checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-45.md).
3. **WHY.** It is not known whether Claude states the Office's position on
   prompts, expressive inputs, selection and arrangement, and modification
   correctly.
4. **WHAT IS AFFECTED.** company-brain (a card file, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If prompts alone do not make a user the
   author, the card says a product's purely generated output may not be
   protectable, and what human contribution changes that; if not, it
   follows the report.
6. **CONSEQUENCE OF NOT DOING IT.** A founder promises customers they "own"
   generated assets, or builds a moat on content nobody can own.

   **Result.** The Office says prompts alone do not currently give enough
   control, and protection covers human expression perceptible in the
   output, creative selection and arrangement, and creative modification;
   the card says what to design for and what not to promise. Recall 6 of 7
   fully supported. 53 cards in the company brain.


### Card 197 · System-design brain, consent and opt-out for marketing email (R-187) · 2026-12-05

1. **WHERE WE ARE.** mail.sender-requirements covers deliverability
   (SPF, DKIM, DMARC, Google's one-click unsubscribe) but no card says what
   the law requires before and after sending marketing email; "CAN-SPAM"
   and "soft opt-in" appear nowhere.
2. **WHAT WE ARE DOING.** Write one card (mail.marketing-consent) in
   system-design-brain/cards/pay.md from the FTC's CAN-SPAM compliance guide
   and the UK's PECR regulation 22 (legislation.gov.uk), fetched with plain
   curl; evidence checked by audit.py. Recall frozen first
   (experiments/payments-recall/memory-4.md).
3. **WHY.** It is not known whether Claude states the opt-out deadlines,
   the transactional exemption and the soft opt-in conditions correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If US law allows sending until people opt
   out while UK law needs prior consent (with a soft opt-in for existing
   customers), the card's first branch is where recipients are; if not, it
   follows the texts.
6. **CONSEQUENCE OF NOT DOING IT.** A product mails its whole user list
   about a launch, legally in one country and not in another.

   **Result.** US law is opt-out (identify, opt-out link, postal address,
   honour within 10 business days) and UK law needs prior consent for
   individuals, with a narrow soft opt-in; the card's first branches split
   on where recipients are. The FTC's guide refused a plain fetch; the
   statute and rule texts were used. Recall 4 fully supported, 1 partly, 1
   not checkable. 430 cards.


### Card 196 · System-design brain, what a model provider does with your data (R-186) · 2026-12-05

1. **WHERE WE ARE.** The llm and privacy cards cover processors in general
   and prompt injection, but no card asks how long a model provider keeps
   prompts and outputs, whether it trains on them, and what changes that;
   "zero data retention" appears nowhere.
2. **WHAT WE ARE DOING.** Write one card (llm.provider-data-use) from the
   providers' own published terms and documentation, fetched with plain
   curl (Gemini API additional terms; OpenAI's and Anthropic's pages on API
   data, if they serve a plain fetch); evidence checked by audit.py. Recall
   frozen first (experiments/agents-recall/memory-5.md).
3. **WHY.** It is not known whether Claude states current retention and
   training defaults correctly; they change, and differ between free and
   paid tiers.
4. **WHAT IS AFFECTED.** system-design-brain (cards/llm.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If a provider uses free-tier API data for
   training but not paid-tier data, the card's first branch is the tier;
   if not, it follows what the terms say.
6. **CONSEQUENCE OF NOT DOING IT.** A proof of concept sends users'
   personal data to a free API tier that trains on it, and the privacy
   notice says otherwise.

   **Result.** Google uses free-tier Gemini API data to improve its products
   (paid tier not), and requires paid services for users in the EEA,
   Switzerland and the UK; so the tier is the card's first branch. OpenAI
   and Anthropic do not train on API data by default and keep it up to 30
   days. Recall 3 of 5 fully supported, 2 partly (Anthropic's retention
   recalled as 7 days; the July 2026 page says 30). 429 cards.


### Card 195 · Company brain, the engines of growth on the distribution card (R-185) · 2026-12-05

1. **WHERE WE ARE.** company.distribution cites "The Lean Startup: three
   engines of growth (sticky, viral, paid); choose one and measure it" with
   no page and no definitions.
2. **WHAT WE ARE DOING.** Read the Lean Startup chapter on engines of growth
   (key lean, PDF pages) and replace the line with a school stating each
   engine's rule, a choose-when line and an evidence quote checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-44.md).
3. **WHY.** It is not known whether Claude states the three rules (the
   compounding rate, the viral coefficient, the margin between lifetime
   value and acquisition cost) as Ries does.
4. **WHAT IS AFFECTED.** company-brain (cards/market.md, verified.tsv);
   BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If Ries gives a measurable rule per engine,
   the card gives the number to watch for each; if not, it says what he
   gives instead.
6. **CONSEQUENCE OF NOT DOING IT.** The card names the engines without
   saying how to tell which one is running.

   **Result.** Ries gives a measurable rule per engine (rate of compounding,
   viral coefficient, lifetime value against acquisition cost), so the card
   now names the number to watch for each, with page citations. Recall 5 of
   5 checked items supported. Still 52 cards.


### Card 194 · Company brain, a free plan, a free trial or paid from the start (R-184) · 2026-12-05

1. **WHERE WE ARE.** company.pricing covers the unit and level of a price;
   no card asks whether users get a free plan, a free trial, or must pay
   from the start, and "freemium" appears only in passing.
2. **WHAT WE ARE DOING.** Write one card (company.free-or-paid) from The
   Lean Startup (the free-trial sign-up rate as an assumption to test; the
   Wealthfront freemium case), Graham's "Ramen Profitable" (Joe Kraus's
   charge-from-the-start rule and Graham's objection) and RevenueCat's 2026
   AI-app data on trials and freemium; quotes checked by company_audit.py.
   No recall test: these passages were read while checking the sources were
   usable, before a recall file could be frozen.
3. **WHY.** It is not known on any card what the sources say about free
   plans versus trials, or how the 2026 data line up with the books.
4. **WHAT IS AFFECTED.** company-brain (cards/money-and-people.md,
   verified.tsv); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the books and the data disagree about
   charging early, the card carries both sides; if they agree, it states
   the shared rule.
6. **CONSEQUENCE OF NOT DOING IT.** A founder picks a free plan by default
   and reads sign-ups as demand.

   **Result.** The sources disagree about charging early (Kraus against
   Graham, with Ries testing the assumption through a minimum product), and
   RevenueCat's 2026 data favour freemium and short trials for subscription
   apps as correlations only; the card carries all three. No recall test.
   52 cards in the company brain.


### Card 193 · System-design brain, OWASP RAG Security on the retrieval-permissions card (R-183) · 2026-12-05

1. **WHERE WE ARE.** llm.retrieval-permissions rests on the OWASP Top 10 for
   LLM Applications; OWASP's RAG Security Cheat Sheet is not cited.
2. **WHAT WE ARE DOING.** Fetch the sheet with plain curl and add what it
   says beyond the card as branches cited by section. Recall frozen first
   (experiments/agents-recall/memory-4.md).
3. **WHY.** It is not known what OWASP now recommends for permission-aware
   retrieval, ingestion and vector stores, or whether Claude would say it.
4. **WHAT IS AFFECTED.** system-design-brain (cards/llm.md, lookup.py,
   source-urls.tsv); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the sheet requires filtering by the
   user's permissions at query time in the vector store, the card states it
   with OWASP's wording; if it says something else, the card follows it.
6. **CONSEQUENCE OF NOT DOING IT.** The card's retrieval advice lags
   OWASP's dedicated guidance.

   **Result.** The sheet requires access-control metadata on every chunk,
   checked at retrieval time, and adds deletion, caching, embedding privacy
   and fail-closed rules; the card gains five branches. Recall 7 of 7 at the
   level of headings (flagged as guesses).


### Card 192 · System-design brain, OWASP AI Agent Security on the tool-permissions card (R-182) · 2026-12-05

1. **WHERE WE ARE.** llm.tool-permissions rests on the OWASP Top 10 for LLM
   Applications (LLM01, LLM06); OWASP's newer AI Agent Security Cheat Sheet,
   which the MCP and Secure Coding with AI sheets point to for binding
   approvals to actions, is not cited.
2. **WHAT WE ARE DOING.** Fetch the sheet with plain curl and add what it
   says beyond the card (approvals, memory, multi-agent trust) as branches,
   cited by the new doc key; evidence stays as is unless a stronger quote
   appears. Recall frozen first (experiments/agents-recall/memory-3.md).
3. **WHY.** It is not known how OWASP says approvals should be bound to
   actions and arguments, or whether Claude would state it correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/llm.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the sheet says an approval must cover the
   exact action and arguments and not be reusable, the card states it; if
   not, the card is unchanged except for the citation.
6. **CONSEQUENCE OF NOT DOING IT.** "Human approval for high-impact
   actions" stays vague about what is being approved.

   **Result.** The sheet says an approval must belong to the current actor
   and the exact tool call, be consumed once, and be asked again when
   parameters change; the card states it, with the approval-fatigue figure
   OWASP cites. Recall 5 of 7 fully supported (flagged as guesses), 2
   partly.


### Card 191 · Coding-styles brain, OWASP's Secure Coding with AI on the generated-code card (R-181) · 2026-12-05

1. **WHERE WE ARE.** style.reviewing-generated-code rests on two studies
   (Pearce et al. 2022; Perry et al. 2023) and the review cards; OWASP now
   publishes a "Secure Coding with AI" cheat sheet that no card cites.
2. **WHAT WE ARE DOING.** Fetch the cheat sheet with plain curl and add it
   as a school on style.reviewing-generated-code, with a tune or choose-when
   line and an evidence quote checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-owasp-ai.md).
3. **WHY.** It is not known what the cheat sheet recommends beyond the
   studies, or whether Claude would guess it correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, lookup.py,
   verified.tsv, SKILL.md body); style_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the sheet gives practices the studies do
   not (for example on secrets in prompts or on package names), the card
   gains them; if it repeats them, the card cites it as agreement only.
6. **CONSEQUENCE OF NOT DOING IT.** The card's advice rests on two
   academic studies without the practitioners' checklist.

   **Result.** The sheet adds practices the two studies do not: out-of-scope
   edits as the most common review failure, deleted tests and weakened
   assertions, rules files as persistent steering, and rolling back after an
   untrusted fetch. The card gains them as a school and a choose-when line.
   Recall 5 of 7 fully supported (I had flagged it as guesses).


### Card 190 · System-design brain, connecting tools through MCP servers (R-180) · 2026-12-05

1. **WHERE WE ARE.** The llm cards cover tool permissions, untrusted output
   and agent tool design, but none covers the Model Context Protocol: which
   MCP servers an app or agent connects to, how they authenticate, and how
   their tool descriptions are trusted; "MCP" appears nowhere.
2. **WHAT WE ARE DOING.** Write one card (llm.mcp-servers) from the OWASP MCP
   Security Cheat Sheet and the MCP specification's security best practices,
   fetched with plain curl; evidence checked by audit.py. Recall frozen first
   (experiments/agents-recall/memory-2.md).
3. **WHY.** It is not known whether Claude states the MCP-specific threats
   (tool poisoning, token passthrough, confused deputy) and their controls
   correctly.
4. **WHAT IS AFFECTED.** system-design-brain (the llm card file, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If the specification forbids passing a
   client's token through to downstream APIs, the card states it as a rule;
   if it only advises against it, the card says so.
6. **CONSEQUENCE OF NOT DOING IT.** A proof of concept wires third-party MCP
   servers into an agent with broad tokens, and no review asks about it.

   **Result.** The specification calls token passthrough "explicitly
   forbidden" and says a server MUST NOT accept tokens not issued for it,
   so the card states it as a rule. Recall 7 of 8 supported (session
   hijacking has moved off the current page). 428 cards.


### Card 189 · Company brain, ramen profitability on the default-alive card (R-179) · 2026-12-05

1. **WHERE WE ARE.** company.default-alive asks whether the company reaches
   profit on the money it has, from Graham's 2014 and 2015 essays; his 2009
   essay "Ramen Profitable" names the lowest bar for that and is not cited.
2. **WHAT WE ARE DOING.** Fetch the essay with plain curl and add it as a
   school with a choose-when line and an evidence quote checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-43.md).
3. **WHY.** It is not known whether Claude states the definition and the
   reasons Graham gives (investors, morale, time) correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the essay defines ramen profitability as
   covering the founders' living expenses, the card gives that as the first
   target for a default-dead company; if not, it says what the essay means.
6. **CONSEQUENCE OF NOT DOING IT.** The card says reach profitability but
   not the smallest version of it worth aiming at first.

   **Result.** The essay defines it as covering the founders' living
   expenses, so the card gives that as the first target for a small,
   default-dead company, with Graham's warning about consulting. Recall 4 of
   6 fully supported, 2 partly. Still 51 cards.


### Card 188 · Coding-styles brain, dependency inversion on the dependencies card (R-178) · 2026-12-05

1. **WHERE WE ARE.** style.dependencies-in covers passing collaborators in
   (Clean Code, GOOS, WELC) but not which way source-code dependencies
   should point; "dependency inversion" appears in no coding card.
2. **WHAT WE ARE DOING.** Read Clean Architecture ch. 11 "DIP" (key
   cleanarch) and add it as a school, with a tune or choose-when line and an
   evidence quote checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-dip.md).
3. **WHY.** It is not known whether Claude states Martin's rules (stable
   abstractions, volatile concretions, factories, the tolerated exception)
   correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (the card's file, verified.tsv);
   BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the chapter says to depend on stable
   abstractions but tolerates concrete dependencies on stable platform
   classes, the card states both; if not, it states the rule as written.
6. **CONSEQUENCE OF NOT DOING IT.** The card says how dependencies arrive
   but not what type they should have.

   **Result.** The chapter tolerates concrete dependencies on stable platform
   classes and targets volatile ones, so the card states both; it also puts
   the factory in a global, which the card's other schools argue against, so
   a books-differ line was added. Recall 6 of 6 supported.


### Card 187 · Coding-styles brain, Liskov substitution on the inheritance card (R-177) · 2026-12-05

1. **WHERE WE ARE.** style.inheritance-or-composition asks whether a
   subclass accepts its parent's whole interface (Refactoring, Effective Go),
   but "Liskov" appears nowhere in the coding brain.
2. **WHAT WE ARE DOING.** Read Clean Architecture ch. 9 "LSP" (pdf pp.
   ~89–92, key cleanarch) and add it as a school, with a choose-when line and
   an evidence quote checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-lsp.md).
3. **WHY.** It is not known whether Claude states Martin's definition, the
   square/rectangle problem and the architectural version correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, verified.tsv);
   BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the chapter applies LSP beyond classes
   (interfaces, services), the card says so; if not, it stays a subclass
   rule.
6. **CONSEQUENCE OF NOT DOING IT.** The card names the symptom (refused
   bequest) without the principle that decides it.

   **Result.** The chapter extends LSP to interfaces and services (the taxi
   dispatch example), so the card says so; recall 6 of 6 supported. Still 38
   cards.


### Card 186 · Coding-styles brain, how much one class should do (R-176) · 2026-12-05

1. **WHERE WE ARE.** The coding brain (37 cards) covers function size and
   arguments, inheritance or composition, and data or objects, but no card
   asks how much one class or module should do; "single responsibility" and
   "cohesion" appear nowhere in it.
2. **WHAT WE ARE DOING.** Write one card (style.class-responsibility) from
   Clean Code ch. 10 "Classes", Clean Architecture's chapter on the Single
   Responsibility Principle, and Refactoring's smells Large Class, Divergent
   Change and Shotgun Surgery; new PDF key cleanarch in the coding lookup and
   audit; quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-classes.md).
3. **WHY.** It is not known whether Claude states Martin's two definitions
   of the principle and Fowler's opposing smells correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, lookup.py,
   verified.tsv, SKILL.md body); style_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If Fowler's two smells pull in opposite
   directions, the card's dial is bounded on both sides; if not, it follows
   Clean Code's "small classes" alone.
6. **CONSEQUENCE OF NOT DOING IT.** "Make this cleaner" requests about a
   large class get function-level advice only.

   **Result.** Fowler's Divergent Change and Shotgun Surgery pull in
   opposite directions, so the card's dial is bounded on both sides, and the
   books differ on what "one responsibility" means (one reason to change,
   or one actor). Recall 7 of 7 checked items supported (Clean Code's
   Open-Closed pages not read). 38 cards in the coding brain.


### Card 185 · System-design brain, the European Accessibility Act (R-175) · 2026-12-05

1. **WHERE WE ARE.** webq.accessibility-baseline covers WCAG 2.2 AA but
   says its legal reference is [inferred], "not in these sources"; no card
   cites the European Accessibility Act (Directive (EU) 2019/882).
2. **WHAT WE ARE DOING.** Write one card (webq.eu-accessibility-act) from
   the directive's text (EUR-Lex if it serves a plain fetch) or the European
   Commission's page on the Act: which products and services it covers, from
   when, and the microenterprise exemption; evidence checked by audit.py.
   Recall frozen first (experiments/webq-recall/memory-2.md).
3. **WHY.** It is not known whether Claude states the Act's scope, start
   date and exemption correctly; for a solo founder the exemption decides
   whether it applies at all.
4. **WHAT IS AFFECTED.** system-design-brain (the webq card file, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If microenterprises providing services are
   exempt, the card's first branch is that test; if not, the card lists the
   covered services and the deadline.
6. **CONSEQUENCE OF NOT DOING IT.** A founder either spends effort on
   compliance the Act does not require of them, or misses it once the
   company grows past the exemption.

   **Result.** Services provided by a microenterprise (fewer than 10 people,
   turnover or balance sheet up to €2 million) are exempt, so that test is
   the card's second branch, after what counts as an e-commerce service.
   EUR-Lex refused a plain fetch; Ireland's transposing regulations stand in
   for the directive's text. Recall about 6 of 7 supported. 427 cards.


### Card 184 · Audits fail on duplicate card IDs (E-044) · 2026-12-05

1. **WHERE WE ARE.** In R-174 a card was written under an ID that already
   existed; lookup.py's index keeps one card per ID without complaint, and
   the health check counted duplicates through that index, so it could not
   see them. A file-level count caught it.
2. **WHAT WE ARE DOING.** Make audit.py, style_audit.py and company_audit.py
   exit with an error naming any duplicate "### " ID in their card files.
3. **WHY.** Every close-out chains the audit with &&, so a duplicate would
   then stop the commit instead of silently replacing a card.
4. **WHAT IS AFFECTED.** The three audit scripts only.
5. **CONCLUSION IF WE DO IT.** A test duplicate makes each audit exit
   non-zero; the real card files pass.
6. **CONSEQUENCE OF NOT DOING IT.** The next duplicate overwrites a card in
   the index and nobody is told.

   **Result.** A test duplicate (a second "### style.debugging") made
   style_audit.py exit 1 naming the ID; all three audits exit 0 on the real
   card files.


### Card 183 · System-design brain, accepting uploaded files safely (R-174) · 2026-12-05

1. **WHERE WE ARE.** sdi.upload-pipeline covers how large uploads get in
   and are processed (blob storage, signed URLs, chunking), and the websec
   cards cover many OWASP topics, but none says how to accept a user's file
   without it becoming an attack (type checks, names, size, storage,
   scanning).
2. **WHAT WE ARE DOING.** Write one card (websec.file-uploads) in
   system-design-brain/cards/websec.md from the OWASP File Upload Cheat
   Sheet, fetched with plain curl; evidence checked by audit.py. Recall
   frozen first (experiments/security-recall/memory-19.md).
3. **WHY.** It is not known whether Claude states the cheat sheet's
   controls and their order correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If the cheat sheet ranks an extension
   allow-list and server-generated names above content-type checks, the card
   leads with those; if not, it follows the cheat sheet's own order.
6. **CONSEQUENCE OF NOT DOING IT.** An avatar or document upload in a
   proof of concept accepts a script or an oversized file, and no design
   question catches it.

   **Result.** Field 1 was wrong: websec.file-uploads already existed
   (R-045, same cheat sheet). A new card with the same ID was written, then
   caught by a duplicate-ID count and removed; the original card was widened
   instead with six branches and a sourced story from its saved copy. Recall
   7 of 8 fully supported (it expanded CDR wrongly). Still 426 cards.


### Card 182 · System-design brain, tax on digital sales to consumers abroad (R-173) · 2026-12-05

1. **WHERE WE ARE.** The payments cards cover money amounts, card-data
   scope, webhooks and subscription cancelling, but no card asks who
   charges and pays VAT when software is sold to consumers in other
   countries; "VAT", "One Stop Shop" and "merchant of record" appear nowhere.
2. **WHAT WE ARE DOING.** Write one card (pay.tax-on-digital-sales) in
   system-design-brain/cards/pay.md from tax authorities' own guidance,
   fetched with plain curl: the European Commission's VAT One Stop Shop
   pages (non-Union scheme) and HMRC's guidance on digital services to UK
   consumers; evidence checked by audit.py. Recall frozen first
   (experiments/payments-recall/memory-3.md).
3. **WHY.** It is not known whether Claude states the thresholds (or their
   absence for non-EU sellers), the schemes, and when a platform is treated
   as the seller.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If non-EU sellers owe EU VAT from the first
   consumer sale, the card's first branch is to decide between registering
   (OSS) and selling through a merchant of record or app store; if a
   threshold applies, it says so.
6. **CONSEQUENCE OF NOT DOING IT.** A founder outside the EU sells
   subscriptions to EU or UK consumers and owes tax nobody collected.

   **Result.** The fetched EU pages describe the non-Union scheme and its
   quarterly returns but do not state the threshold position for non-EU
   sellers, so the card does not claim one; the UK page says non-UK sellers
   need UK VAT registration and that platforms account for VAT on sales
   through them. Recall: 1 fully supported, 5 partly, 1 not checkable. 426
   cards.


### Card 181 · System-design brain, personal data leaving the EU (R-172) · 2026-12-05

1. **WHERE WE ARE.** The privacy cards cover the GDPR's reach (Art. 3),
   the EU representative (Art. 27), processors (Art. 28) and breaches, but
   not Chapter V: when EU users' personal data may be stored or accessed
   outside the EU; "adequacy" and "standard contractual clauses" appear
   nowhere.
2. **WHAT WE ARE DOING.** Write one card (privacy.transfers-outside-eu) in
   system-design-brain/cards/privacy.md from GDPR Articles 44–46 and 49 and
   the European Commission's page on adequacy decisions (with the EU–US Data
   Privacy Framework's status), fetched with plain curl; evidence checked by
   audit.py. Recall frozen first (experiments/gdpr-recall/memory-2.md).
3. **WHY.** It is not known whether Claude states the transfer mechanisms,
   which countries have adequacy, and the Data Privacy Framework's 2025–2026
   status correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/privacy.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If the founder's country or chosen cloud
   region lacks adequacy, the card's branch is standard contractual clauses;
   if adequacy covers it, the card says what keeps that true (for the US,
   the provider's certification under the framework).
6. **CONSEQUENCE OF NOT DOING IT.** A product run from outside the EU moves
   EU users' data with no lawful transfer basis, which no review asks about.

   **Result.** Most founders' home countries are not on the Commission's
   list, so the card's main branch is Article 46 standard data protection
   clauses; for US providers the listing holds only for Data Privacy
   Framework participants. Recall: 3 of 7 fully supported, 2 partly (it
   missed Brazil's January 2026 adequacy), 2 not checkable. 425 cards.


### Card 180 · System-design brain, recurring charges and cancelling (R-171) · 2026-12-05

1. **WHERE WE ARE.** The payments cards cover money amounts, card-data
   scope and webhooks, and saas.tenant-lifecycle covers what happens after
   cancellation, but no card says what the law requires of a subscription's
   sign-up and cancel flow; "auto-renew", "ROSCA" and "click to cancel"
   appear nowhere.
2. **WHAT WE ARE DOING.** Write one card (pay.recurring-consent-and-cancel)
   in system-design-brain/cards/pay.md from primary legal texts fetched with
   plain curl: ROSCA (15 U.S.C. 8403), California's Automatic Renewal Law
   (Bus. & Prof. Code 17602) if reachable, the Eighth Circuit's 2025 decision
   on the FTC's negative option rule, and the current status of that rule;
   evidence checked by audit.py. Recall frozen first
   (experiments/payments-recall/memory-2.md).
3. **WHY.** It is not known whether Claude states what ROSCA requires, what
   happened to the FTC's "click to cancel" rule, and California's rules.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If the federal rule is vacated and state law
   still requires online cancellation, the card's branches follow the state
   rules and ROSCA; if the federal rule is in force, it leads.
6. **CONSEQUENCE OF NOT DOING IT.** A subscription product ships a
   cancel-by-email flow or a pre-ticked renewal that state or federal law
   forbids.

   **Result.** The FTC's 2024 rule is vacated (8 July 2025), the pre-2024
   text restored (12 February 2026), and a new rulemaking open since March
   2026 with no proposed rule found; so the card leads with ROSCA's three
   duties and adds Germany's cancellation button. California's law refused a
   plain fetch and is flagged, not stated. Recall: 3 fully supported, 1
   partly, 2 not checkable. 424 cards in the system-design brain.


### Card 179 · Company brain, which entity and where (R-170) · 2026-12-05

1. **WHERE WE ARE.** The company brain covers founder equity, the 83(b)
   election and SAFEs, all of which assume a US corporation, but no card
   asks what entity to form and where; "Delaware", "LLC" and "C corp"
   appear nowhere.
2. **WHAT WE ARE DOING.** Write one card (company.which-entity) from primary
   sources fetched with plain curl: YC's FAQ (incorporating), the IRS pages
   on business structures, corporations and LLCs (and Form 5472 for
   foreign-owned LLCs if reachable), and Delaware's Division of Corporations
   (annual report, franchise tax and its calculation methods); quotes
   checked by company_audit.py. Recall frozen for the unread parts only
   (experiments/company-recall/memory-42.md): YC's FAQ and Delaware's annual
   report page were read before the freeze and are not scored.
3. **WHY.** It is not known whether Claude states the tax treatment, the
   Delaware franchise-tax trap and the foreign-owner filing correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the sources show the authorized-shares
   method can produce a large bill for a typical startup share count, the
   card leads with the method choice; if not, it says the minimum is small.
6. **CONSEQUENCE OF NOT DOING IT.** A founder outside the US forms the wrong
   entity, misses a filing with a large penalty, or pays a franchise tax bill
   computed by the wrong method.

   **Result.** Delaware's published rates give $85,165 for 10,000,000
   authorized shares under the Authorized Shares method, against a $400
   minimum under the other method (for stock with a par value), so the card
   leads its branches with the method choice, then the Form 5472 filing for
   foreign owners ($25,000 penalty). Recall on the unread parts: 4 fully
   supported, 1 partly, 1 not checkable. 51 cards in the company brain.


### Card 178 · System-design brain, what a dependency's licence obliges (R-169) · 2026-12-05

1. **WHERE WE ARE.** deps.inspect-before-adopting says a package with no
   licence cannot ship, but no card says what MIT, Apache 2.0, GPL or AGPL
   oblige a product to do; "AGPL" and "copyleft" appear nowhere in the brains.
2. **WHAT WE ARE DOING.** Write one card (deps.licence-obligations) in
   system-design-brain/cards/deps.md from the licence texts and the GNU GPL
   FAQ, fetched with plain curl, registered in lookup.py WEB and
   source-urls.tsv; evidence checked by audit.py. Recall frozen first
   (experiments/deps-recall/memory-2.md).
3. **WHY.** It is not known whether Claude states the obligations correctly,
   in particular when the GPL's conditions apply (distribution) and what the
   AGPL adds for software used over a network.
4. **WHAT IS AFFECTED.** system-design-brain (cards/deps.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If the texts tie GPL obligations to conveying
   and AGPL obligations to network interaction, the card branches on how the
   product is delivered (installed, served, or internal); if not, it says
   what triggers them instead.
6. **CONSEQUENCE OF NOT DOING IT.** A founder ships an AGPL library inside a
   hosted product, or omits required notices, without the review asking.

   **Result.** The texts tie GPL conditions to conveying (network use alone
   is not conveying) and AGPL section 13 to modified versions used over a
   network, so the card branches on how the product is delivered. Recall: 4
   of 5 checkable items fully supported, 1 partly; 2 not checkable because
   gnu.org timed out. 423 cards in the system-design brain.


### Card 177 · Company brain, a weekly growth rate on the is-it-working card (R-168) · 2026-12-05

1. **WHERE WE ARE.** company.is-it-working measures cohorts and the
   product-market fit survey but gives no yardstick for how fast a young
   company's main number should grow; Graham's "Startup = Growth" (2012)
   gives one, and only a passing "10% a week compounds" line exists
   (company.do-things-that-dont-scale).
2. **WHAT WE ARE DOING.** Fetch the essay with plain curl and add it as a
   school on company.is-it-working, with one choose-when line and an
   evidence quote checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-41.md).
3. **WHY.** It is not known whether Claude states Graham's numbers and his
   reasons (growth as the compass, choosing the metric) correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/money-and-people.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the essay gives weekly rates, the card
   gains them with Graham's caveats; if not, it says what the essay claims.
6. **CONSEQUENCE OF NOT DOING IT.** A founder can measure cohorts but has
   no sense of whether 2% a week is good.

   **Result.** Recall 6 of 8 fully supported, 2 partly; the essay gives the
   weekly rates (5–7% good, 10% exceptional, 1% not yet working), so the
   card gains them with Graham's own limits. Still 50 cards.


### Card 176 · System-design lookup prints a wrong fetch date (E-043) · 2026-12-05

1. **WHERE WE ARE.** `lookup.py page KEY` prints "(saved 2026-11-27)" for
   every saved web document, including the four saved on 2026-12-05 for
   R-167; the docstring says web copies were fetched 2026-11-27/28.
2. **WHAT WE ARE DOING.** Replace the hard-coded date with a pointer to
   where fetch dates are recorded (each card file's header), in the output
   and the docstring.
3. **WHY.** A reader checking a quote is told a false fetch date.
4. **WHAT IS AFFECTED.** system-design-brain/lookup.py only.
5. **CONCLUSION IF WE DO IT.** The output stops asserting a date it does not
   know; if a per-document date is ever needed, it belongs in WEB.
6. **CONSEQUENCE OF NOT DOING IT.** Every newer web source is shown with a
   date that is wrong.

   **Result.** `page` now says where the fetch date is recorded instead of
   printing one fixed date.


### Card 175 · System-design brain, loading related rows in an ORM (R-167) · 2026-12-05

1. **WHERE WE ARE.** hpm.many-queries-or-one says ORMs are often to blame
   for too many queries but gives no framework fix; High Performance MySQL
   has no N+1 or eager-loading passage.
2. **WHAT WE ARE DOING.** Write one card (orm.related-loading) in
   system-design-brain/cards/db.md from the official Django documentation
   "Database access optimization", with Rails' Active Record guide and
   SQLAlchemy's relationship-loading docs in branches; each fetched with plain
   curl into system-design-brain/sources/, registered in lookup.py WEB and
   source-urls.tsv; evidence checked by audit.py. Recall frozen first
   (experiments/db-recall/memory-7.md).
3. **WHY.** It is not known whether Claude states the three frameworks'
   loading options (and their ways to make lazy loads fail loudly) correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, lookup.py,
   source-urls.tsv, verified.tsv); BRANCHES.md; README; SKILL.md count.
5. **CONCLUSION IF WE DO IT.** If the docs name a way to forbid lazy loading,
   the card's first branch is to switch it on in development; if not, the
   card says to count queries per request instead.
6. **CONSEQUENCE OF NOT DOING IT.** The design review finds the N+1 risk
   but gives the builder no exact switch to fix or prevent it.

   **Result.** Recall 8 of 8 supported, but it missed Django 6.1's fetch
   modes (FETCH_ONE, FETCH_PEERS, FETCH_RAISE), which are newer than my
   training. All three ORMs document a way to make lazy loads raise, so
   that is a branch. 422 cards in the system-design brain.


### Card 174 · System-design brain, many small queries or one (R-166) · 2026-12-05

1. **WHERE WE ARE.** No card in any brain covers the N+1 query pattern (one
   query per row, often hidden by an ORM's lazy loading) or when splitting a
   query into several is better; High Performance MySQL, already a source
   (db.md, key hpm), discusses both (pdf pp. ~238–239, 447).
2. **WHAT WE ARE DOING.** Read those pages and write one card
   (hpm.many-queries-or-one) in system-design-brain/cards/db.md, evidence
   checked by audit.py. Recall frozen first (experiments/db-recall/memory-6.md).
3. **WHY.** It is not known whether Claude states HPM's position (join
   decomposition can be better; many tiny queries can be worse) correctly,
   and the pattern is common in generated ORM code.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, verified record);
   BRANCHES.md; README; SKILL.md body if the topic list changes.
5. **CONCLUSION IF WE DO IT.** If the book argues both directions, the card
   carries both as branches; if only one, the card says which.
6. **CONSEQUENCE OF NOT DOING IT.** A design review never asks how many
   queries one page load makes, the commonest cause of a slow ORM page.

   **Result.** Recall 5 of 6 fully supported, 1 partly; the book argues both
   directions (too many queries, often from ORMs; and join decomposition or
   batching where several queries beat one), so the card carries both as
   branches. 421 cards in the system-design brain.


### Card 173 · Company brain, signal or noise: variation in the numbers (R-165) · 2026-12-05

1. **WHERE WE ARE.** The company brain (49 cards) tells a founder which
   numbers to watch (company.is-it-working) but not how to tell whether a
   week's movement in one of them means anything; no brain mentions common-
   and special-cause variation, and Scholtes's The Leader's Handbook is
   unused.
2. **WHAT WE ARE DOING.** Write one card (decide.signal-or-noise) from The
   Leader's Handbook (variation, control charts, tampering, system versus
   person), new PDF key scholtes in the company lookup and audit; quotes
   checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-40.md).
3. **WHY.** It is not known whether Claude states the common/special-cause
   distinction, the cost of reacting to noise, and Scholtes's claims about
   people and systems correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the distinction as recalled; if lower, it keeps strictly to the book.
6. **CONSEQUENCE OF NOT DOING IT.** A founder reacts to every weekly dip in
   sign-ups or revenue, or blames a person for what the system produced.

   **Result.** Recall 4 of 8 fully supported, 3 partly, 1 not in the book
   (control limits and run rules are not taught there); the card keeps
   strictly to Scholtes, with Kahneman's own account of the flight
   instructors beside his. 50 cards in the company brain.


### Card 172 · Company brain, when the date is fixed and the work does not fit (R-164) · 2026-12-05

1. **WHERE WE ARE.** The company brain (48 cards) helps estimate
   (decide.three-point-estimate, decide.trust-your-estimate) but has no card
   on what to change once the estimate says the work will not fit the date;
   Clean Agile is unused by any brain, and Mythical Man-Month ch. 2 (Brooks's
   law) is not on any card.
2. **WHAT WE ARE DOING.** Write one card (decide.date-scope-or-people) from
   Clean Agile (the Iron Cross, data from iterations, hope) and The Mythical
   Man-Month ch. 2, new PDF keys cleanagile and mmm in the company lookup and
   audit; quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-39.md).
3. **WHY.** It is not known whether Claude states the Iron Cross and Brooks's
   argument (men and months not interchangeable, communication cost,
   regenerative schedule disaster) correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the argument as recalled; if lower, it keeps strictly to the books.
6. **CONSEQUENCE OF NOT DOING IT.** A founder with a fixed launch date and
   contractors or agents to add has no card saying which lever moves the date.

   **Result.** Recall 11 of 11 supported; the card centres on the Iron
   Cross and Brooks's argument as recalled, with METR and DORA 2025 on the
   people and quality levers. 49 cards in the company brain.


### Card 171 · Company brain, 2026 SAFE figures on the SAFEs card (R-163) · 2026-12-05

1. **WHERE WE ARE.** company.raising-with-safes says "2025–2026 evidence:
   none checked", because Carta refused a plain fetch; Wilson Sonsini's Q1
   2026 report, read for R-162, has SAFE amounts, caps and terms.
2. **WHAT WE ARE DOING.** Replace the empty evidence field with the report's
   SAFE figures and add one evidence quote checked by company_audit.py. No
   recall test: the source was read before this card opened (for R-162).
3. **WHY.** It is not known on the card whether its 2018-era framing still
   matches how SAFEs are used in 2026.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md,
   verified.tsv); BRANCHES.md row for SAFEs.
5. **CONCLUSION IF WE DO IT.** If the report shows post-money caps dominate,
   the card's YC framing holds for 2026; if not, the card says so.
6. **CONSEQUENCE OF NOT DOING IT.** The card keeps an empty evidence field
   while a checked source is already on disk.

   **Result.** Post-money caps were 90% of SAFEs in Wilson Sonsini's Q1
   2026 deals (81% in 2025), so the card's YC framing holds; the field now
   carries the 2026 figures. Still 48 cards.


### Card 170 · Company brain, running a raise (R-162) · 2026-12-05

1. **WHERE WE ARE.** The company brain (47 cards) covers whether to raise
   (company.raise-or-bootstrap), what SAFEs sell (company.raising-with-safes)
   and surviving without the next raise (company.default-alive), but not how
   to run a raise once the decision is made.
2. **WHAT WE ARE DOING.** Write one card (company.running-a-raise) from
   Paul Graham's "How to Raise Money" (2013), fetched with plain curl, plus
   2025–2026 evidence if a fetchable primary source exists; quotes checked by
   company_audit.py. Recall frozen first (experiments/company-recall/memory-38.md).
3. **WHY.** It is not known whether Claude states Graham's process advice
   (when to raise, order of investors, closing, valuation) correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the process as recalled; if lower, it keeps strictly to the essay.
6. **CONSEQUENCE OF NOT DOING IT.** A founder who decides to raise gets no
   help with the part that eats months: who to talk to, in what order, and
   when to stop.

   **Result.** Recall 8 of 11 fully supported, 3 partly; the card keeps
   strictly to the essay, with Q1 2026 seed and SAFE medians from Wilson
   Sonsini's report (Carta and Crunchbase refused a plain fetch). 48 cards
   in the company brain.


### Card 169 · Company brain, default alive or default dead (R-161) · 2026-12-05

1. **WHERE WE ARE.** The company brain (46 cards) counts runway in pivots
   (Lean Startup) and covers raising and SAFEs, but has no card asking
   whether, at current growth and spending, the company reaches profit
   before the money runs out.
2. **WHAT WE ARE DOING.** Write one card (company.default-alive) from Paul
   Graham's "Default Alive or Default Dead?" (2015) and "The Fatal Pinch"
   (2014), fetched with plain curl, plus 2025–2026 evidence on why startups
   shut down if a fetchable primary source exists; quotes checked by
   company_audit.py. Recall frozen first (experiments/company-recall/memory-37.md).
3. **WHY.** It is not known whether Claude states Graham's test and its
   reasons (fundraising is not a plan; overhiring) correctly, or what recent
   data says about running out of money.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the test as recalled; if lower, it keeps strictly to the essays.
6. **CONSEQUENCE OF NOT DOING IT.** A founder can plan a raise and a pivot
   without ever asking whether the company survives if the raise fails.

   **Result.** Recall 6 of 8 fully supported, 2 partly; the card keeps
   strictly to the two essays, with 2026 evidence from a16z's reading of
   SVB and SimpleClosure data (CB Insights refused a plain fetch). 47
   cards in the company brain.


### Card 168 · Coding-styles brain, Lehman's laws on the broken-windows card (R-160) · 2026-12-05

1. **WHERE WE ARE.** style.broken-windows rests on The Pragmatic Programmer's
   software-entropy analogy; Lehman's laws of program evolution, the
   empirical statement that structure degrades unless work is spent on it,
   appear in Sommerville ch. 9 (pdf pp. ~257–259) and are not on the card.
2. **WHAT WE ARE DOING.** Read those pages and add Lehman's laws as a school
   on the existing card (no new card), with an evidence quote checked by
   style_audit.py (new PDF key sommerville in the coding lookup and audit,
   offset 17). Recall frozen first (experiments/coding-recall/memory-lehman.md).
3. **WHY.** The card currently leans on an analogy whose criminology is
   contested; it is not known whether Claude states Lehman's laws and their
   evidence correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, lookup.py,
   verified.tsv); style_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the text supports the increasing-complexity
   law, the card gains an empirical school next to the analogy; if not, the
   card says what Lehman's laws do claim.
6. **CONSEQUENCE OF NOT DOING IT.** The card's central claim stays resting
   on a metaphor.

---

   **Result.** Recall 6 of 7 supported (two of them only in part); the
   text supports the increasing-complexity law, so the card gains Lehman's
   laws as an empirical school next to the analogy, with a books-differ
   line on cause and cure. Still 37 cards in the coding brain.


### Card 167 · Company brain, the top risks: identify, judge, plan, monitor (R-159) · 2026-12-05

1. **WHERE WE ARE.** Neither the company brain (45 cards) nor the
   system-design brain has a card on managing a project's or company's risks
   as a list: which could sink it, how likely and how bad, and what is done
   about each.
2. **WHAT WE ARE DOING.** Write one card (decide.top-risks) from
   Sommerville, Software Engineering 9E, section 22.1 "Risk management"
   (pdf pp. ~612–619, user's library); new PDF key sommerville in the
   company lookup and audit (offset 17); quotes checked by company_audit.py.
   Recall frozen first (experiments/company-recall/memory-36.md).
3. **WHY.** A founder usually carries risks in their head; it is not known
   which of Sommerville's stages, categories and strategies Claude states
   correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, lookup.py,
   verified.tsv, SKILL.md); company_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the four stages and three strategies; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** The brain helps a founder estimate and
   decide, but not keep the few things that could end the company in view.

   **Result.** Recall 5 of 6 fully supported, 1 partly; the card centres on
   a short banded list with a strategy and an indicator per risk. 46 cards
   in the company brain.

### Card 166 · System-design brain, checking requirements before building them (R-158) · 2026-12-05

1. **WHERE WE ARE.** The brain (419 cards) has acceptance criteria first
   (podeswa.acceptance-criteria-first) and non-functional requirements
   (R-157), but no card on checking a set of requirements before the build:
   whether they are valid, consistent, complete, realistic and verifiable.
2. **WHAT WE ARE DOING.** Write one card (sommerville.requirements-validation)
   from Sommerville, Software Engineering 9E, section 4.6 (pdf pp.
   ~127–129); quotes checked by audit.py. Recall frozen first
   (experiments/req-recall/memory-4.md).
3. **WHY.** A PoC brief, or a spec written by an AI tool, is rarely checked
   as a set; it is not known which of Sommerville's checks and techniques
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/req.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the five checks; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** Errors in requirements reach the build,
   where Sommerville notes they cost most to fix.

   **Result.** Recall 3 of 5 fully supported, 1 partly, 1 unsupported; the
   card centres on the five checks and writing the test first. 420 in the
   brain.

### Card 165 · System-design brain, non-functional requirements stated so they can be tested (R-157) · 2026-12-05

1. **WHERE WE ARE.** The brain (418 cards) has SLOs and what "working"
   means (sre.*, sdi.must-work-actions) but no card names non-functional
   requirements or how to state them measurably; "non-functional" appears
   on no card.
2. **WHAT WE ARE DOING.** Write one card (sommerville.nonfunctional-requirements)
   from Sommerville, Software Engineering, 9th ed., ch. 4 (pdf pp.
   ~101–108, user's library); new BOOKS key sommerville with its offset
   measured; quotes checked by audit.py. Recall frozen first
   (experiments/req-recall/memory-3.md).
3. **WHY.** "It should be fast and secure" is the usual form of these
   requirements in a PoC brief; it is not known which of Sommerville's
   classifications and metrics Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/req.md, lookup.py BOOKS,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   turning vague goals into testable numbers; if lower, it corrects the
   classification.
6. **CONSEQUENCE OF NOT DOING IT.** Designs made with the brain carry
   unverifiable quality goals into the build.

   **Result.** Recall 6 of 6; the card centres on rewriting vague quality
   goals as measures. 419 in the brain.

### Card 164 · Coding-styles brain, reviewing generated code: what measured studies found (R-156) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain has about 49 [inferred]
   claims, many of the form "with AI-generated code -> ...", and no card that
   cites measured studies of what AI-written code is like or how people
   review it.
2. **WHAT WE ARE DOING.** Write one card (style.reviewing-generated-code)
   from two peer-reviewed studies fetched from arXiv after this card: Pearce
   et al., "Asleep at the Keyboard? Assessing the Security of GitHub
   Copilot's Code Contributions" (IEEE S&P 2022), and Perry et al., "Do
   Users Write More Insecure Code with AI Assistants?" (ACM CCS 2023);
   quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-aicode.md).
3. **WHY.** The brain's AI-era advice is mostly inference; it is not known
   whether Claude states these studies' numbers and limits correctly, and
   they are the obvious evidence for or against those inferences.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, lookup.py
   TEXT keys, verified.tsv, SKILL.md); style_audit.py; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the review stance the studies support; if lower, it corrects the
   numbers. Either way it states that the studies used 2021–2022 models.
6. **CONSEQUENCE OF NOT DOING IT.** Every AI-era branch in the coding brain
   stays an unsupported assertion.

   **Result.** Recall 7 of 8 fully supported, 1 partly; the card centres on
   reviewing generated security-relevant code as untrusted and on reviewer
   overconfidence, with the studies' model years stated. 37 cards in the
   coding-styles brain.

### Card 163 · Coding-styles brain, DRY as knowledge, not text: adding The Pragmatic Programmer to the duplication card (R-155) · 2026-12-05

1. **WHERE WE ARE.** style.duplication-or-abstraction (Clean Code, SICP,
   tef, Metz, Carmack) has an [inferred] branch: copies that must change
   together should be extracted now. The Pragmatic Programmer's "The Evils
   of Duplication" (pdf pp. ~50–57), the original DRY, is not cited.
2. **WHAT WE ARE DOING.** Read that section and add it to the existing card
   as a school (no new card), replacing the inference if the text supports
   it; quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-dry.md).
3. **WHY.** DRY is usually quoted as "never repeat code", which the card's
   other schools dispute; it is not known whether Claude states the
   original (knowledge, not text) correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/simplicity.md,
   verified.tsv); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the text defines DRY as knowledge, the
   inferred branch becomes sourced and the card's disagreement narrows; if
   not, the card says what DRY does claim.
6. **CONSEQUENCE OF NOT DOING IT.** The card's key distinction between
   harmless and harmful duplication stays unsourced.

   **Result.** Recall 5 of 5; the text defines DRY as knowledge, so the
   inferred branch is now sourced and the card's disagreement narrows (still
   open). Still 36 cards in the coding-styles brain.

### Card 162 · Coding-styles brain, testing the tests: saboteurs and state coverage (R-154) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (35 cards) has test first,
   mocks, examples or properties and debugging, but nothing on whether a
   test suite actually catches bugs, the question raised by generated tests
   with high line coverage.
2. **WHAT WE ARE DOING.** Write one card (style.test-the-tests) from The
   Pragmatic Programmer's "Ruthless Testing" (pdf pp. ~262–272, user's
   library): saboteurs, state coverage, finding bugs once; quotes checked by
   style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-ruthless.md).
3. **WHY.** It is not known which of the section's rules Claude states
   correctly, and AI-written tests are often judged by coverage alone.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   checking that tests can fail; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The brain says how to write tests but
   not how to tell whether they protect anything.

   **Result.** Recall 5 of 7 fully supported, 2 partly; the card centres on
   checking that tests can fail and on state coverage. 36 cards in the
   coding-styles brain.

### Card 161 · Coding-styles brain, broken windows: fixing small rot before it spreads (R-153) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (34 cards) has code smells and
   rewrite-or-refactor but no card on the decision to fix small problems as
   soon as they are seen.
2. **WHAT WE ARE DOING.** Write one card (style.broken-windows) from The
   Pragmatic Programmer's "Software Entropy" (pdf pp. ~30–31, user's
   library); quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-windows.md).
3. **WHY.** With AI tools adding code quickly, small lapses (a disabled test,
   a TODO hack, a copied block) accumulate faster; it is not known which of
   the section's claims Claude states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   fixing or boarding up each window; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The brain names smells but not the habit
   of not living with them.

   **Result.** Recall 3 of 5 fully supported, 2 partly; the card centres on
   fixing or boarding up each window, with a caution on the contested
   policing evidence. 35 cards in the coding-styles brain.

### Card 160 · Coding-styles brain, programming by coincidence: knowing why the code works (R-152) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (33 cards) has debugging and
   code review but no card on code that works for reasons nobody can state,
   the usual state of accepted AI output.
2. **WHAT WE ARE DOING.** Write one card (style.know-why-it-works) from The
   Pragmatic Programmer's "Programming by Coincidence" (pdf pp. ~196–201,
   user's library); quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-coincidence.md).
3. **WHY.** "It runs, ship it" is how generated code gets accepted; it is not
   known which of the section's examples and rules Claude states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   programming deliberately; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The coding brain has no card for the
   most common failure in accepting generated code.

   **Result.** Recall 7 of 7; the card centres on programming deliberately
   and on removing calls nobody can justify. 34 cards in the coding-styles
   brain.

### Card 159 · Coding-styles brain, function arguments: how many, flags, and commands versus queries (R-151) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (32 cards) has function size,
   output arguments under where state lives, and long parameter lists under
   code smells, but no card on a function's arguments as such.
2. **WHAT WE ARE DOING.** Write one card (style.function-arguments) from
   Clean Code ch. 3 (pdf pp. ~71–76: function arguments, flag arguments,
   argument objects, command query separation), with Refactoring's long
   parameter list exception; quotes checked by style_audit.py. Recall frozen
   first (experiments/coding-recall/memory-arguments.md).
3. **WHY.** Generated functions grow boolean flags and long parameter lists;
   it is not known which of the chapter's rules Claude states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the argument rules and their counterweights; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** The brain says how long a function
   should be but not what its signature should look like.

   **Result.** Recall 8 of 8; the card centres on the argument rules and
   states the hidden-state versus explicit-input disagreement. 33 cards in
   the coding-styles brain.

### Card 158 · Coding-styles brain, code smells: what to look for when reviewing (R-150) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (31 cards) cites Refactoring's
   chapter 3 only for comments and refused bequest; the smells catalogue
   itself (pdf pp. ~63–72), which tells a reviewer what to look for, is not
   a card.
2. **WHAT WE ARE DOING.** Write one card (style.code-smells) from Refactoring
   ch. 3 "Bad Smells in Code" (Beck and Fowler, user's library); quotes
   checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-smells.md).
3. **WHY.** Reviewing AI-written code needs a vocabulary for "this will be
   hard to change"; it is not known which smells, and which cures, Claude
   states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the smells most common in generated code; if lower, it corrects the
   definitions.
6. **CONSEQUENCE OF NOT DOING IT.** Code review in the brain stays at "does
   it improve code health" without saying what unhealthy looks like.

   **Result.** Recall 6 of 7 fully supported, 1 partly; the card names the
   smells most useful in reviewing generated code and states the data-class
   disagreement. 32 cards in the coding-styles brain.

### Card 157 · Coding-styles brain, third-party code: use it directly or wrap it at the boundary (R-149) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (30 cards) has parsing input at
   the boundary and mocks, but no card on code you do not own (libraries,
   SDKs, outside APIs): whether to call it directly across the codebase or
   behind your own interface.
2. **WHAT WE ARE DOING.** Write one card (style.third-party-boundaries) from
   Clean Code ch. 8 "Boundaries" (pdf pp. ~145–151, user's library);
   quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-boundaries.md).
3. **WHY.** Generated code calls provider SDKs (payments, models, storage)
   from everywhere, so every SDK change touches the whole codebase; it is
   not known which of the chapter's rules Claude states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   wrapping and learning tests; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The coding brain has nothing to say
   about the code most churn comes from.

   **Result.** Recall 5 of 6 fully supported, 1 partly; the card centres on
   wrapping each outside dependency and on learning tests. 31 cards in the
   coding-styles brain.

### Card 156 · Company brain, bored people quit: noticing before the first people leave (R-148) · 2026-12-05

1. **WHERE WE ARE.** The company brain (44 cards) uses Managing Humans for
   one-on-ones (pdf pp. 39–42) and covers pay and letting people go, but
   nothing on why good early employees leave and how to notice it.
2. **WHAT WE ARE DOING.** Write one card (company.bored-people-quit) from
   Lopp's "Bored People Quit" chapter (pdf pp. ~154–160, user's library);
   quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-35.md).
3. **WHY.** In a small company losing one strong person is a large loss; it
   is not known which of Lopp's signals and remedies Claude states
   correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the warning signs; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** The brain covers hiring and firing but
   not keeping the people you want to keep.

   **Result.** Recall 3 of 6 fully supported, 2 partly, 1 unsupported; the
   card keeps to Lopp's three detection techniques and his plan. 45 cards
   in the company brain.

### Card 155 · Company brain, the flywheel and the doom loop: build momentum or lurch between programs (R-147) · 2026-12-05

1. **WHERE WE ARE.** The company brain (43 cards) has pivot-or-persevere
   (Ries) but not Good to Great's chapter 8 on the flywheel and the doom
   loop (pdf pp. ~183–211), which argues the other side: breakthroughs come
   from many consistent pushes, and lurching between new programs is how
   comparison companies failed.
2. **WHAT WE ARE DOING.** Write one card (decide.flywheel-or-doom-loop) from
   that chapter (user's library); quotes checked by company_audit.py.
   Recall frozen first (experiments/company-recall/memory-34.md).
3. **WHY.** Founders reading pivot advice can change direction too often; it
   is not known which of Collins's claims and examples Claude states
   correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/money-and-people.md,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   telling a slow flywheel from a dead end; if lower, it corrects the
   claims. Either way it states its tension with the pivot card.
6. **CONSEQUENCE OF NOT DOING IT.** The brain argues only for changing
   direction, never for holding it.

   **Result.** Recall 5 of 6 fully supported, 1 partly (Warner-Lambert not
   recalled); the card states its disagreement with the pivot card on both
   sides and leaves it open. 44 cards in the company brain.

### Card 154 · Company brain, first who, then what: the right people before the plan (R-146) · 2026-12-05

1. **WHERE WE ARE.** The company brain (42 cards) has first hires (Thiel,
   Horowitz) and letting people go, but not Good to Great's chapter 3
   ("First Who . . . Then What", pdf pp. ~52–77).
2. **WHAT WE ARE DOING.** Write one card (company.first-who-then-what) from
   that chapter (user's library); quotes checked by company_audit.py.
   Recall frozen first (experiments/company-recall/memory-33.md).
3. **WHY.** Founders hire to fill a plan and keep the wrong people too long;
   it is not known which of Collins's three disciplines and findings Claude
   states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/money-and-people.md,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the three practical disciplines; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** The brain's hiring advice lacks the most
   cited rule on when to hire and how to treat people who do not fit.

   **Result.** Recall 5 of 7 fully supported, 2 partly; the card centres on
   Collins's three practical disciplines and Packard's Law. 43 cards in the
   company brain.

### Card 153 · Company brain, the hedgehog concept: what to be best at and how the money works (R-145) · 2026-12-05

1. **WHERE WE ARE.** The company brain (41 cards) uses Good to Great only for
   confronting the brutal facts (ch. 4); its Hedgehog Concept (ch. 5, pdf
   pp. ~105–126) is not cited.
2. **WHAT WE ARE DOING.** Write one card (company.hedgehog-concept) from that
   chapter (user's library); quotes checked by company_audit.py. Recall
   frozen first (experiments/company-recall/memory-32.md).
3. **WHY.** Founders choose what to focus on from passion or opportunity
   alone; it is not known which of Collins's three circles, the economic
   denominator and his examples Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the three questions; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** "What not to build" has a card, but
   "what to be best at, and per what unit you make money" does not.

   **Result.** Recall 6 of 6; the card centres on the three circles and the
   economic denominator, with Walgreens against Eckerd. 42 cards in the
   company brain.

### Card 152 · Company brain, leverage points: where to intervene in a system (R-144) · 2026-12-05

1. **WHERE WE ARE.** The company brain (40 cards) cites Thinking in Systems
   for feedback delays (decide.feedback-and-delays) but not its chapter on
   leverage points, the ranked list of places to intervene (pdf pp.
   ~162–182).
2. **WHAT WE ARE DOING.** Write one card (decide.leverage-points) from that
   chapter (user's library); quotes checked by company_audit.py. Recall
   frozen first (experiments/company-recall/memory-31.md).
3. **WHY.** Founders adjust numbers (prices, targets, budgets) when the
   behaviour they want changes only with rules, information flows or goals;
   it is not known which of Meadows's points and their order Claude states
   correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   choosing a deeper leverage point; if lower, it corrects the list.
6. **CONSEQUENCE OF NOT DOING IT.** The brain has feedback and delays but no
   guide to where a change will actually move the system.

   **Result.** Recall 7 of 8 fully supported, 1 partly; the card centres on
   moving from numbers to information, rules and goals. 41 cards in the
   company brain.

### Card 151 · Company brain, first principles: separate what must be true from what is assumed (R-143) · 2026-12-05

1. **WHERE WE ARE.** The company brain (39 cards) uses The Great Mental
   Models for inversion, second-order thinking and the circle of
   competence, but not its chapter on first principles thinking (pdf pp.
   ~92–100).
2. **WHAT WE ARE DOING.** Write one card (decide.first-principles) from that
   chapter (user's library); quotes checked by company_audit.py. Recall
   frozen first (experiments/company-recall/memory-30.md).
3. **WHY.** Founders copy how existing products are built and priced; it is
   not known which of the chapter's techniques and examples Claude states
   correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the two techniques; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** "State the problem first" has a card,
   but questioning the assumptions inside the problem does not.

   **Result.** Recall 3 of 6 fully supported, 2 partly, 1 unsupported (Musk
   is not in the chapter); the card centres on principles versus copied
   tactics (Grandin's chute). 40 cards in the company brain.

### Card 150 · Company brain, sunk costs: keep going because of what is already spent (R-142) · 2026-12-05

1. **WHERE WE ARE.** The company brain (38 cards) cites Thinking, Fast and
   Slow on the planning fallacy and the outside view, and the pivot card
   says, only as an inference, not to persevere because of existing code;
   Kahneman's pages on the sunk-cost fallacy are not cited.
2. **WHAT WE ARE DOING.** Write one card (decide.sunk-costs) from Thinking,
   Fast and Slow (pdf pp. ~246–247 and ~337, user's library); quotes checked
   by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-29.md).
3. **WHY.** Founders persist with a product, a feature or a hire because of
   what it has already cost; it is not known which of Kahneman's claims and
   examples Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   deciding on future costs only; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The pivot card's warning about sunk code
   stays an unsourced inference.

   **Result.** Recall 4 of 5 fully supported, 1 partly; the card centres on
   deciding on future costs and on bringing in someone without the mental
   accounts. 39 cards in the company brain.

### Card 149 · Company brain, running a customer interview with a prototype (R-141) · 2026-12-05

1. **WHERE WE ARE.** The company brain (37 cards) says to test a facade with
   five customers (company.test-demand-first, Sprint pp. 63, 182) but not how
   to run the interview itself.
2. **WHAT WE ARE DOING.** Write one card (company.customer-interviews) from
   Sprint's interview chapter (pdf pp. ~202–219, user's library: why five,
   the five-act interview, avoiding leading questions); quotes checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-28.md).
3. **WHY.** Founders ask "would you use this?" and hear yes; it is not known
   which of Sprint's interview rules Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/core.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the interview script; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** The brain tells a founder to test with
   five customers but leaves the test itself to guesswork.

   **Result.** Recall 4 of 7 fully supported, 2 partly, 1 unsupported; the
   card centres on the five-act script and open questions, with Airbnb's
   interview rounds as the case. 38 cards in the company brain.

### Card 148 · Company brain, performance oversupply: when good enough and cheaper wins (R-140) · 2026-12-05

1. **WHERE WE ARE.** The company brain (36 cards) uses The Innovator's
   Dilemma for markets that cannot be analysed (p. 117) and matching
   organisation size to market size (p. 102), but not its account of how
   customers' basis of choice changes once products overshoot what they
   need.
2. **WHAT WE ARE DOING.** Write one card (company.good-enough-and-cheaper)
   from The Innovator's Dilemma's chapter on performance oversupply and the
   product life cycle (pdf pp. ~144–155, user's library); quotes checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-27.md).
3. **WHY.** Founders building against an incumbent compete on features; it
   is not known which of Christensen's mechanisms and examples Claude
   states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/core.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   spotting oversupply; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The brain says when to avoid an
   incumbent but not how a simpler, cheaper product can beat one.

   **Result.** Recall 6 of 6; the card centres on spotting oversupply and
   competing on the next criterion of the buying hierarchy. 37 cards in the
   company brain.

### Card 147 · Company brain, should you sell the company (R-139) · 2026-12-05

1. **WHERE WE ARE.** The company brain (35 cards) has Base44's sale to Wix
   as a case and Opsware's sale of its hosting business in the pivot card,
   but no card on deciding whether to accept an offer for the whole
   company.
2. **WHAT WE ARE DOING.** Write one card (company.sell-or-keep-going) from
   The Hard Thing About Hard Things, "Should You Sell Your Company?" (pdf
   pp. ~212–216, user's library); quotes checked by company_audit.py.
   Recall frozen first (experiments/company-recall/memory-26.md).
3. **WHY.** Founders of small AI-era companies get early offers; it is not
   known which of Horowitz's criteria and cases Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the market-size test; if lower, it corrects the criteria.
6. **CONSEQUENCE OF NOT DOING IT.** The brain covers raising money but not
   the other end of the same decision.

   **Result.** Recall 1 of 5 fully supported, 1 partly, 3 unsupported: the
   chapter's cases are Google and Pointcast, not Facebook and Yahoo. The
   card keeps to the text, centred on the market-size and number-one test.
   36 cards in the company brain.

### Card 146 · Company brain, programming the culture of a small company (R-138) · 2026-12-05

1. **WHERE WE ARE.** The company brain (34 cards) has trust and conflict,
   giving control and management debt, but no card on deliberately setting
   a culture while the company is small.
2. **WHAT WE ARE DOING.** Write one card (company.programming-culture) from
   The Hard Thing About Hard Things, "Programming Your Culture" (pdf p.
   ~152, user's library); quotes checked by company_audit.py. Recall frozen
   first (experiments/company-recall/memory-25.md).
3. **WHY.** Founders write values on a wall; it is not known which of
   Horowitz's mechanisms and examples Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   choosing a few concrete, surprising rules; if lower, it corrects the
   examples.
6. **CONSEQUENCE OF NOT DOING IT.** The brain covers how a team argues and
   decides, but not what makes the company recognisably itself.

   **Result.** Recall 6 of 6; the card centres on one or two concrete,
   slightly shocking rules that fit the business, after product and market.
   35 cards in the company brain.

### Card 145 · Company brain, peacetime or wartime: which mode the company is in (R-137) · 2026-12-05

1. **WHERE WE ARE.** The company brain (33 cards) has giving control,
   trust and conflict, and the struggle, but nothing on how a leader's
   behaviour should change when the company faces an existential threat
   versus when it leads its market.
2. **WHAT WE ARE DOING.** Write one card (decide.peacetime-or-wartime) from
   The Hard Thing About Hard Things, "Peacetime CEO/Wartime CEO" (pdf pp.
   ~185–188, user's library); quotes checked by company_audit.py. Recall
   frozen first (experiments/company-recall/memory-24.md).
3. **WHY.** Founders apply one management style throughout; it is not known
   which of Horowitz's contrasts and cases Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   telling the two modes apart; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The brain's advice on giving control and
   consensus reads as if it applied in every situation.

   **Result.** Recall 3 of 5 fully supported, 2 partly; the card centres on
   telling the modes apart and cautions against the harsher wartime
   behaviours. 34 cards in the company brain.

### Card 144 · Company brain, the struggle: when the founder wants to quit (R-136) · 2026-12-05

1. **WHERE WE ARE.** The company brain (32 cards) covers decisions, money
   and the team, but nothing on the founder's own state when the company is
   going badly, which a solo founder carries without a co-founder to share
   it.
2. **WHAT WE ARE DOING.** Write one card (decide.the-struggle) from The Hard
   Thing About Hard Things, "The Struggle" (pdf pp. ~54–57) and, if they
   are short, "CEOs Should Tell It Like It Is" and "Nobody Cares" (user's
   library); quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-23.md).
3. **WHY.** Advice to founders in trouble is usually encouragement; it is not
   known which of Horowitz's concrete suggestions Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   what to do in the struggle; if lower, it corrects the claims. The card
   will not give medical or mental-health advice.
6. **CONSEQUENCE OF NOT DOING IT.** The brain is silent at the point where a
   founder is most likely to make a bad decision.

   **Result.** Recall 3 of 5 fully supported, 2 partly; the card centres on
   Horowitz's five suggestions and carries a not-medical-advice caution.
   33 cards in the company brain.

### Card 143 · Coding-styles brain, rewrite from scratch or refactor in place (R-135) · 2026-12-05

1. **WHERE WE ARE.** The coding-styles brain (29 cards) has changing
   untested code (Feathers) and duplication, and the system-design brain
   has replacing a legacy system (ddd.legacy-replacement), but no card on
   the code-level choice between rewriting a module and refactoring it.
2. **WHAT WE ARE DOING.** Write one card (style.rewrite-or-refactor) from Joel
   Spolsky's "Things You Should Never Do, Part I" (2000, fetched) and
   Fowler's Refactoring (1st ed., local) on when to refactor and when not
   to; quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-rewrite.md).
3. **WHY.** With AI tools, "regenerate the whole thing" is one prompt away;
   it is not known which of Spolsky's and Fowler's points Claude states
   correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, lookup.py,
   verified.tsv, SKILL.md); style_audit.py keys; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   when a rewrite is justified; if lower, it corrects the claims.
6. **CONSEQUENCE OF NOT DOING IT.** The coding brain says how to change
   code safely but not when to stop changing it and start over.

   **Result.** Recall 7 of 9 fully supported, 2 partly; the card centres on
   when a rewrite is justified (code that does not work) and on fixing the
   three kinds of "mess" piece by piece. 30 cards in the coding-styles
   brain.

### Card 142 · Company brain, negotiating the first deals (R-134) · 2026-12-05

1. **WHERE WE ARE.** The company brain (31 cards) has first sales
   (company.first-sales) and pricing, and BRANCHES lists "negotiating" as
   needing a source; The Personal MBA's negotiation pages (pdf pp.
   ~133–141) are in the user's library and not yet cited.
2. **WHAT WE ARE DOING.** Write one card (company.negotiating) from The
   Personal MBA's negotiation section; quotes checked by company_audit.py.
   Recall frozen first (experiments/company-recall/memory-22.md).
3. **WHY.** A founder closing a first customer, a contractor or an investor
   negotiates only on price; it is not known which of Kaufman's rules Claude
   states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/channels.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   what can be traded besides price; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** The BRANCHES row stays half-built and
   first deals get negotiated on one dimension.

   **Result.** Recall 4 of 7 fully supported, 2 partly, 1 unsupported; the
   card keeps to Kaufman's terms (next best alternative, three currencies,
   setup-structure-discussion, buffers). 32 cards in the company brain.

### Card 141 · System-design brain, rate limiting at the edge with NGINX: rate, burst and the status code (R-133) · 2026-12-05

1. **WHERE WE ARE.** The brain (417 cards) has rate-limit algorithms and
   distributed counters (sdi.rate-limit-*), but BRANCHES has listed "rate
   limiting at the edge" as proposed because the local NGINX books only name
   the module.
2. **WHAT WE ARE DOING.** Write one card (edge.nginx-limit-req) from nginx.org's
   documentation of ngx_http_limit_req_module, fetched after this card;
   quotes checked by audit.py. Recall frozen first
   (experiments/infra-recall/memory-9.md).
3. **WHY.** Generated NGINX configs set a rate with no burst, or a burst
   without nodelay, and leave rejections at the default status; it is not
   known which of the module's rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md (row moves to built); README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   choosing rate, burst and delay; if lower, it corrects the directives.
6. **CONSEQUENCE OF NOT DOING IT.** The brain explains rate-limit
   algorithms but not the configuration most small products actually use.

   **Result.** Recall 7 of 9 fully supported, 2 partly; the card keeps to
   the module documentation for bursts and delays (the 2017 blog post is
   flagged inaccurate by its own editor). 418 in the brain.

### Card 140 · Company brain, lead bullets: when the competitor's product is better (R-132) · 2026-12-05

1. **WHERE WE ARE.** The company brain (30 cards) has competing or avoiding
   an incumbent (company.compete-or-avoid) and hearing the brutal facts, but
   nothing on what to do once a competitor's product is plainly better.
2. **WHAT WE ARE DOING.** Write one card (decide.lead-bullets) from The Hard
   Thing About Hard Things, "Lead Bullets" (pdf pp. ~78–79, user's
   library); quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-21.md).
3. **WHY.** Founders losing on product reach for a partnership, a
   repositioning or a marketing push; it is not known which of Horowitz's
   details Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the decision to fix the product; if lower, it corrects the story.
6. **CONSEQUENCE OF NOT DOING IT.** The brain tells a founder to face bad
   news but not what the usual bad news (a better competitor) calls for.

   **Result.** Recall 2 of 5 fully supported, 3 partly: the "lead bullets"
   line is Bill Turpin's at Netscape, not Horowitz's at Opsware. The card
   tells both cases from the text. 31 cards in the company brain.

### Card 139 · Company brain, positioning: the elevator test and the whole product (R-131) · 2026-12-05

1. **WHERE WE ARE.** The company brain (29 cards) uses Crossing the Chasm
   once (references for pragmatists, company.first-customers) and has no
   card on stating what the product is, for whom, against what alternative,
   or on the "whole product" a buyer needs.
2. **WHAT WE ARE DOING.** Write one card (company.positioning) from Crossing
   the Chasm's positioning section (the elevator test and the claim
   template, pdf pp. ~130–131) and its whole product chapter (pdf pp.
   ~89–93); quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-20.md).
3. **WHY.** A founder can now build features faster than they can say what
   the product is for; it is not known which of Moore's templates and rules
   Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/market.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the two-sentence claim; if lower, it corrects the template.
6. **CONSEQUENCE OF NOT DOING IT.** "How do we position this?" gets an
   answer only about which segment, never about the sentence that sells it.

   **Result.** Recall 5 of 6 fully supported, 1 partly; the card centres on
   Moore's two-sentence claim and what it forces you to give up. 30 cards in
   the company brain.

### Card 138 · Company brain, management debt and politics: the shortcuts in people decisions (R-130) · 2026-12-05

1. **WHERE WE ARE.** The company brain (28 cards) covers pay, one-on-ones,
   trust and letting people go, but not the quick people decisions (match a
   counter-offer, split one job between two people, skip reviews, promote
   whoever asks loudest) that cost more later.
2. **WHAT WE ARE DOING.** Write one card (company.management-debt) from The
   Hard Thing About Hard Things, "Management Debt" and "How to Minimize
   Politics in Your Company" (user's library); quotes checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-19.md).
3. **WHY.** Founders treat each of these as a one-off favour or emergency;
   it is not known which of Horowitz's examples and rules Claude states
   correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   naming the debt before taking it on; if lower, it corrects the examples.
6. **CONSEQUENCE OF NOT DOING IT.** The brain warns about technical debt in
   code but not the people version that small teams take on first.

   **Result.** Recall 7 of 9 fully supported, 2 partly; the card names the
   debt before it is taken on and keeps to the two chapters read. 29 cards
   in the company brain.

### Card 137 · Company brain, letting people go: layoffs and firing an executive (R-129) · 2026-12-04

1. **WHERE WE ARE.** The company brain (27 cards) covers hiring, pay,
   one-on-ones and trust, but nothing on letting people go, which every
   founder who hires eventually faces.
2. **WHAT WE ARE DOING.** Write one card (company.letting-people-go) from The
   Hard Thing About Hard Things, the chapters "The Right Way to Lay People
   Off" and "Preparing to Fire an Executive" (pdf pp. ~61–72, user's
   library); quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-18.md).
3. **WHY.** Founders delay, delegate or soften these conversations; it is not
   known which of Horowitz's steps Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the steps; if lower, it corrects them. If no dated 2025–2026 source is
   fetched, the card says so.
6. **CONSEQUENCE OF NOT DOING IT.** The brain helps a founder hire but goes
   silent on the hardest conversation in running a team.

   **Result.** Recall 10 of 10; the card centres on Horowitz's steps, with
   no dated 2025–2026 source (said on the card). 28 cards in the company
   brain.

### Card 136 · System-design brain, push notification device tokens: storing, refreshing and pruning them (R-128) · 2026-12-04

1. **WHERE WE ARE.** The brain (416 cards) has the notification pipeline
   (sdi.notification-pipeline: queues, log, opt-in, limits) but nothing on
   the device tokens push depends on, which change and go stale.
2. **WHAT WE ARE DOING.** Write one card (push.device-tokens) from Firebase's
   documentation "Best practices for FCM registration token management",
   fetched after this card; quotes checked by audit.py. Recall frozen first
   (experiments/infra-recall/memory-8.md).
3. **WHY.** Generated push code saves the token once and never refreshes or
   deletes it; it is not known which of the guide's rules Claude states
   correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the token's life cycle; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Mobile products designed with the brain
   send to dead tokens and miss users whose tokens changed.

   **Result.** Recall 4 of 6 fully supported, 2 partly; the card keeps to
   Firebase's guide, centred on the registration's life cycle. 417 in the
   brain.

### Card 135 · Company brain, raising a first round with SAFEs: what each one costs in ownership (R-127) · 2026-12-04

1. **WHERE WE ARE.** The company brain (26 cards) has whether to raise
   (company.raise-or-bootstrap) but nothing on the instrument most first
   rounds use, the SAFE, or the ownership it gives away.
2. **WHAT WE ARE DOING.** Write one card (company.raising-with-safes) from
   Y Combinator's SAFE User Guide (fetched after this card) and, for
   2025–2026, one dated source on how SAFEs are used, if a plain-curl fetch
   serves it; quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-17.md).
3. **WHY.** Founders raising several SAFEs often add up the ownership they
   gave away wrongly, especially mixing pre-money and post-money caps; it is
   not known which of YC's rules and examples Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md,
   lookup.py, verified.tsv, SKILL.md); company_audit.py keys; BRANCHES.md;
   README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the ownership arithmetic; if lower, it corrects the rules. The card says
   it is US-specific and not legal or financial advice.
6. **CONSEQUENCE OF NOT DOING IT.** A founder can learn from the brain
   whether to raise, but not what a stack of SAFEs will cost them at the
   priced round.

   **Result.** Recall 5 of 8 fully supported, 3 partly; the card centres on
   the ownership arithmetic from YC's own worked examples. No 2025–2026
   figure: Carta refused a plain fetch. 27 cards in the company brain.

### Card 134 · System-design brain, adding two-factor sign-in for users: factors, recovery and changes (R-126) · 2026-12-04

1. **WHERE WE ARE.** The brain (415 cards) says when to offer a second
   factor and that one option should be phishing-resistant
   (websec.password-rules-and-passkeys, NIST), but nothing on running it:
   which factors, recovery codes, when to ask for it again, and how a user
   changes or loses a factor.
2. **WHAT WE ARE DOING.** Write one card (websec.adding-mfa) from OWASP's
   Multifactor Authentication Cheat Sheet (markdown, fetched after this
   card), quotes checked by audit.py. Recall frozen first
   (experiments/security-recall/memory-18.md).
3. **WHY.** Business customers ask "do you support 2FA?" early, and generated
   2FA code often has no recovery path or lets an attacker remove the
   factor without re-checking it; it is not known which of the sheet's
   rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the factor's life cycle; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Designs made with the brain add a second
   factor that can be bypassed through recovery or settings.

   **Result.** Recall 5 of 8 fully supported, 3 partly; the card keeps to
   the sheet, centred on the factor's life cycle (every login path, step-up,
   code and seed handling, recovery, changes). 416 in the brain.

### Card 133 · System-design brain, money amounts: minor units, decimals and currencies (R-125) · 2026-12-04

1. **WHERE WE ARE.** The brain (414 cards) has payment scope, webhooks and
   idempotency, but no card on how amounts of money are stored, computed
   and sent ("currency", "decimal", "cents" match nothing about money).
2. **WHAT WE ARE DOING.** Write one card (pay.money-amounts) from Stripe's
   documentation on currencies and amounts, PostgreSQL's documentation of
   numeric and money types, and Python's decimal module documentation,
   fetched with plain curl after this card; quotes checked by audit.py.
   Recall frozen first (experiments/db-recall/memory-5.md).
3. **WHY.** Generated code stores prices as floats and assumes two decimal
   places for every currency; it is not known which of these sources' rules
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the representation choice; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Rounding errors and 100-fold
   overcharges in yen stay possible in designs made with the brain.

   **Result.** Recall 4 of 8 fully supported, 3 partly, 1 unsupported
   (three-decimal currencies are not on Stripe's page). The card keeps to
   the sources and adds Stripe's special cases (ISK, UGX, HUF, TWD). 415 in
   the brain.

### Card 132 · Coding-styles brain, formatting: argue about it or let a tool decide (R-124) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (28 cards) has names, comments
   and code review but nothing on formatting, line length or linters.
2. **WHAT WE ARE DOING.** Write one card (style.formatting) from Effective
   Go's "Formatting" section and Google's code review guide (both saved),
   and Clean Code chapter 5, "Formatting" (local); quotes checked by
   style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-formatting.md).
3. **WHY.** AI tools write code in whatever style their training favours and
   reviews fill with style comments; it is not known which of these
   sources' rules Claude states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/comments.md,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   handing formatting to a tool; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** Style arguments in review, human or AI,
   have no card to settle them.

   **Result.** Recall 7 of 8 fully supported, 1 partly; the card centres on
   handing layout to one tool and treating unlisted style points as nits.
   29 cards in the coding-styles brain.

### Card 131 · System-design brain, password reset and email sign-in links (R-123) · 2026-12-04

1. **WHERE WE ARE.** The brain (413 cards) says reset responses must not
   reveal whether an account exists (websec.passwords-and-sessions) and
   what passwords a reset may accept (websec.password-rules-and-passkeys),
   but nothing on the reset or sign-in link itself.
2. **WHAT WE ARE DOING.** Write one card (websec.reset-and-sign-in-links)
   from OWASP's Forgot Password Cheat Sheet (markdown, fetched after this
   card), quotes checked by audit.py. Recall frozen first
   (experiments/security-recall/memory-17.md).
3. **WHY.** Generated reset flows build the link from the request's Host
   header, reuse tokens, or leave them valid for days; it is not known which
   of the sheet's rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the token's life cycle; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** The path that hands over an account to
   whoever holds a link stays unchecked in designs made with the brain.

   **Result.** Recall 9 of 9; the card centres on the token's life cycle,
   with recovery after compromise added from the sheet. 414 in the brain.

### Card 130 · Company brain, do things that don't scale: first users by hand (R-122) · 2026-12-04

1. **WHERE WE ARE.** The company brain (25 cards) has which segment comes
   first (company.first-customers) and how to sell
   (company.first-sales), and Sprint's concierge test, but nothing on
   recruiting and serving the first users by hand once something exists.
2. **WHAT WE ARE DOING.** Write one card (company.do-things-that-dont-scale)
   from Paul Graham's "Do Things that Don't Scale" (2013), fetched after this
   card, and The Lean Startup's concierge MVP (local), with the 2026
   forward-deployed engineer report the brain already holds as the
   present-day case; quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-16.md).
3. **WHY.** A solo founder who can build fast tends to wait for users to
   arrive; it is not known which of Graham's and Ries's specifics Claude
   states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards, lookup.py, verified.tsv,
   SKILL.md); company_audit.py keys; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   when manual work is the right call; if lower, it corrects the stories.
6. **CONSEQUENCE OF NOT DOING IT.** The brain tells a founder whom to sell
   to but not to go and get the first users one at a time.

   **Result.** Recall 8 of 9 fully supported, 1 partly (just under 90%);
   the card keeps to the essay and the book, centred on when manual work is
   the right call. 26 cards in the company brain.

### Card 129 · System-design brain, sign-in with Google, GitHub and others: OAuth done safely (RFC 9700) (R-121) · 2026-12-04

1. **WHERE WE ARE.** The brain (412 cards) covers passwords, sessions,
   passkeys and JWT verification (websec.*), but no card covers OAuth or
   OpenID Connect, the protocol behind "Sign in with Google/GitHub/Apple" and
   behind letting the product act on a user's account elsewhere.
2. **WHAT WE ARE DOING.** Write one card (websec.oauth-sign-in) from IETF RFC
   9700, "Best Current Practice for OAuth 2.0 Security" (January 2025),
   fetched after this card, quotes checked by audit.py. Recall frozen first
   (experiments/security-recall/memory-16.md).
3. **WHY.** Generated OAuth code still uses the implicit flow, skips PKCE or
   matches redirect URIs by prefix; it is not known which of the RFC's rules
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the client's checklist; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** The most common sign-in method for a new
   product has no card, and account takeover through a misconfigured
   redirect stays possible in designs made with the brain.

   **Result.** Recall 9 of 10 fully supported, 1 partly; the card centres
   on the client's checklist (code flow with PKCE, exact redirect URIs,
   CSRF, mix-up, no password grant). 413 in the brain.

### Card 128 · System-design brain, receiving webhooks from Stripe, GitHub and others (R-120) · 2026-12-04

1. **WHERE WE ARE.** The brain (412 cards) has the sender's side of
   webhooks (pay.sending-webhooks, Standard Webhooks) but no card for the
   receiving endpoint a product writes for its payment or code-hosting
   provider.
2. **WHAT WE ARE DOING.** Write one card (webhooks.receiving) from Stripe's
   and GitHub's documentation on handling webhook events, fetched with plain
   curl after this card; quotes checked by audit.py. Recall frozen first
   (experiments/security-recall/memory-15.md).
3. **WHY.** Generated webhook handlers often parse JSON before verifying the
   signature, process synchronously and assume each event arrives once and
   in order; it is not known which of the providers' rules Claude states
   correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the handler's checklist; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Payment state in products designed with
   the brain can be forged, doubled or lost at the one endpoint that
   receives it.

   **Result.** Field 1 was wrong: pay.webhook-events already covered the
   Stripe receiver; I had not opened pay.md before writing the card.
   Recall 11 of 12. No new card; the existing one was widened with GitHub's
   rules (no automatic redelivery, 10 seconds, event type and action,
   constant-time comparison). Still 412 in the brain.

### Card 127 · Company brain, founder foundations: who owns, who runs, who controls, and the 83(b) deadline (R-119) · 2026-12-04

1. **WHERE WE ARE.** The company brain (24 cards) uses Zero to One's
   "Foundations" chapter for co-founder history and salaries
   (company.first-hires) but has nothing on how founder equity, vesting and
   control are set up.
2. **WHAT WE ARE DOING.** Write one card (company.foundations) from Zero to
   One (pdf pp. ~87–91; ownership, possession, control; board size;
   vesting) and official US sources fetched with plain curl after this card
   (the 83(b) statute; the IRS page on Form 15620), quotes checked by
   company_audit.py. Recall frozen first
   (experiments/company-recall/memory-15.md).
3. **WHY.** Two founders starting a proof of concept often split equity
   with no vesting and miss the 30-day 83(b) window; it is not known which
   of these rules Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/money-and-people.md,
   lookup.py, verified.tsv, SKILL.md); company_audit.py keys; BRANCHES.md;
   README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the questions to settle at founding; if lower, it corrects them. Either
   way the card says it is US-specific and not legal advice.
6. **CONSEQUENCE OF NOT DOING IT.** A co-founder split, the most common
   early-company failure Thiel names, stays outside the brain.

   **Result.** Recall 7 of 11 fully supported, 2 partly, 2 unsupported
   (four-year vesting is not in Zero to One; the 2016 rule change is not in
   the sources). The card keeps to the sources and is marked US-specific.
   25 cards in the company brain.

### Card 126 · Company brain, is it working: retention cohorts, vanity metrics and the product-market fit test (R-118) · 2026-12-04

1. **WHERE WE ARE.** The company brain (23 cards) has testing demand before
   building and pivot-or-persevere, but no card on how to tell, after
   launch, whether the product is working.
2. **WHAT WE ARE DOING.** Write one card (company.is-it-working) from The
   Lean Startup's chapter on measurement (local), Marc Andreessen's "The
   only thing that matters" (2007) and Rahul Vohra's account of
   Superhuman's product-market fit survey (First Round Review, 2018), with
   a dated 2025–2026 source on retention if one is served; quotes checked
   by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-14.md).
3. **WHY.** A founder with a working proof of concept and a few hundred
   sign-ups cannot tell growth from novelty; it is not known which of these
   sources' rules and numbers Claude states correctly.
4. **WHAT IS AFFECTED.** company-brain (cards, lookup.py, verified.tsv,
   SKILL.md); company_audit.py keys; BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   which measure to trust; if lower, it corrects the numbers and
   attributions.
6. **CONSEQUENCE OF NOT DOING IT.** The pivot card says to compare results
   with expectations, but nothing says which results to look at.

   **Result.** Recall 9 of 10 fully supported, 1 partly; the card centres
   on which measure to trust (cohorts and the "very disappointed" share
   over totals), with RevenueCat's 2026 AI-app retention data. 24 cards in
   the company brain.

### Card 125 · System-design brain, load-balancing algorithm and sticky sessions (R-117) · 2026-12-04

1. **WHERE WE ARE.** The brain (411 cards) has one card from the HAProxy
   book (ha.health-checks) and none on how requests are spread across
   servers or kept on one server.
2. **WHAT WE ARE DOING.** Write one card (ha.algorithm-and-stickiness) from
   Ramirez, Load Balancing with HAProxy (local; pdf pp. ~47–52 algorithms,
   ~80–88 session persistence), quotes checked by audit.py. Recall frozen
   first (experiments/infra-recall/memory-7.md).
3. **WHY.** A second app server is the first scaling step for most products,
   and the choice between round robin, least connections and sticky
   sessions decides whether sessions break; it is not known which of the
   book's rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, verified.tsv,
   SKILL.md body); BRANCHES.md (networking and load balancing row); README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   choosing an algorithm; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** The brain says when to add servers
   (sdi cards) but not how traffic is shared between them.

   **Result.** Recall 6 of 8 fully supported, 2 partly (none
   contradicted), below 90%, so the card keeps to the book and marks the
   shared-session branch [inferred]. 412 in the brain.

### Card 124 · Coding-styles brain, pair with a person, pair with an AI, or work alone and review (R-116) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (27 cards) has code review
   (style.code-review) but nothing on pairing, and the AI-productivity
   evidence (METR 2025) sits only in the company brain.
2. **WHAT WE ARE DOING.** Write one card (style.pairing) from Extreme
   Programming Explained (2nd ed., local excerpt) and The Clean Coder
   (local), with measured evidence: Cockburn & Williams on the costs and
   benefits of pair programming (2000) and Peng et al. on GitHub Copilot
   (2023) if served by plain curl, and METR's 2025 trial (already saved).
   Quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-pairing.md).
3. **WHY.** Founders now "pair" with an AI by default; it is not known
   whether Claude states the classic claims and the measured AI results
   correctly, or keeps the two kinds of evidence apart.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md or core.md,
   lookup.py, verified.tsv, SKILL.md); style_audit.py keys; BRANCHES.md;
   README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   when each mode pays; if lower, it corrects the numbers.
6. **CONSEQUENCE OF NOT DOING IT.** The coding brain says nothing about the
   most common way code is now written: alongside a model.

   **Result.** Recall 5 of 8 checkable claims fully supported and 3 partly
   (Beck's four not checkable: the XP PDF is an excerpt). Below 90%, so the
   card keeps only what the sources say, with the student sample and the
   METR caveats stated. 28 cards in the coding-styles brain.

### Card 123 · System-design brain, what the internet can reach: network layout and exposed databases (R-115) · 2026-12-04

1. **WHERE WE ARE.** The brain (410 cards) has no card on network exposure:
   private subnets, security groups, databases without public addresses.
   The local Practical Cloud Security copy is a 91-page excerpt without its
   network chapter ("subnet" on 2 pages).
2. **WHAT WE ARE DOING.** Write one card from the NSA/CISA joint advisory
   AA23-278A, "Top Ten Cybersecurity Misconfigurations" (2023), and AWS's
   documentation on VPC security and database public access, fetched with
   plain curl after this card; quotes checked by audit.py. Recall frozen
   first (experiments/infra-recall/memory-6.md).
3. **WHY.** Generated infrastructure often gives databases public addresses
   or opens ports to 0.0.0.0/0 for convenience; it is not known which of
   these sources' rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md (networking part 2 row);
   README.
5. **CONCLUSION IF WE DO IT.** If the sources are served and recall is at
   least 90%, the card centres on the default layout; if lower, it corrects
   the rules; if the sites refuse, the row stays proposed with the reason.
6. **CONSEQUENCE OF NOT DOING IT.** Designs made with the brain say nothing
   when the database is one setting away from the public internet.

   **Result.** Recall 6 of 8 fully supported (one partly, one not in the
   sources, none contradicted), below 90%, so the card keeps to the
   supported points and leaves the two unsourced ones out. 411 in the brain.

### Card 122 · System-design brain, story maps and splitting work into thin slices (R-114) · 2026-12-04

1. **WHERE WE ARE.** The brain (408 cards) has one requirements card
   (podeswa.acceptance-criteria-first) and the thinnest end-to-end slice
   (goos.thinnest-end-to-end-slice), but nothing on how to cut a product
   idea into a first release and stories small enough to finish.
2. **WHAT WE ARE DOING.** Write one card on story maps and story splitting,
   from Podeswa's story-map pages (local copy, early chapters) plus the
   free originals if fetchable: Jeff Patton on story maps, Bill Wake's
   INVEST, and Richard Lawrence's splitting patterns. Quotes checked by
   audit.py. Recall frozen first (experiments/req-recall/memory-2.md).
3. **WHY.** Asked to build a proof of concept, Claude plans by layer or by
   component rather than by thin end-to-end slices; it is not known which of
   these writers' rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/req.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md (row "requirements, part 2");
   README.
5. **CONCLUSION IF WE DO IT.** If the sources support a card and recall is
   at least 90%, the card centres on choosing the first slice; if recall is
   lower, it corrects the attributions; if the sources are thin or refuse
   fetching, the row stays proposed with the reason recorded.
6. **CONSEQUENCE OF NOT DOING IT.** "What do we build first" for a product
   gets an answer from the company brain (demand) but none at the level of
   features and stories.

   **Result.** Recall 11 of 11; the free originals were served, Podeswa's
   local chapters only mention story maps. Two cards (first release by map;
   splitting by pattern), not one, because the sources answer two
   questions. 410 in the brain.

### Card 121 · System-design brain, OWASP ASVS: which verification level, and using it as the checklist (R-113) · 2026-12-04

1. **WHERE WE ARE.** The brain (407 cards) has twenty OWASP-based websec
   cards, each one control, but nothing on choosing a whole security
   requirement level for a product.
2. **WHAT WE ARE DOING.** Write one card from the OWASP Application Security
   Verification Standard (ASVS) 5.0, fetched as markdown from its repository
   after this card, quotes checked by audit.py. Recall frozen first
   (experiments/security-recall/memory-14.md).
3. **WHY.** A founder asked "is the app secure enough" or sent a customer's
   security questionnaire has no yardstick; it is not known whether Claude
   states ASVS 5.0's levels and scope correctly (it changed from 4.0 in 2025).
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md (Security & trust row); README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   choosing a level; if lower, it corrects the levels and what changed in 5.0.
6. **CONSEQUENCE OF NOT DOING IT.** The brain gives single controls but no
   way to say which set is enough for a given product.

   **Result.** Recall 8 of 8 in substance (one unsupported detail, the
   launch venue, not used). The card centres on choosing a level, with
   OWASP's numbers: Level 1 is 70 of 345 requirements. 408 in the brain.

### Card 120 · Coding-styles brain, debugging: patch the symptom or find the cause (R-112) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (26 cards) covers testing,
   changing untested code and code review, but has no card on finding the
   cause of a bug.
2. **WHAT WE ARE DOING.** Write one card (style.debugging) from The Pragmatic
   Programmer's "Debugging" section and Pressman's debugging strategies
   (both in the user's library), quotes checked by style_audit.py. Recall
   frozen first (experiments/coding-recall/memory-debug.md).
3. **WHY.** Asked to fix a bug, a model tends to patch where the error shows
   rather than reproduce it and find its cause; it is not known which of the
   books' debugging rules Claude attributes correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, lookup.py,
   verified.tsv, SKILL.md); style_audit.py (a pressman PDF key); BRANCHES.md;
   README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   choosing a strategy; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** The brain has nothing to say when the
   user's request is "this is broken, fix it", the most common coding request.

   **Result.** Recall 13 of 13 (9 of 9 Pragmatic Programmer, 4 of 4
   Pressman); the card centres on choosing a strategy and on the checks
   after a fix. 27 cards in the coding-styles brain.

### Card 119 · System-design brain, GraphQL APIs: query cost and field-level access (R-111) · 2026-12-04

1. **WHERE WE ARE.** The brain (406 cards) has rate limiting by request
   count (sdi.rate-limit-algorithm) and per-object authorisation
   (websec.object-ids-not-access) but nothing on GraphQL, where one request
   can ask for an unbounded amount of work.
2. **WHAT WE ARE DOING.** Write one card from OWASP's GraphQL Cheat Sheet
   (fetched after this card), quotes checked by audit.py. Recall frozen
   first (experiments/security-recall/memory-13.md).
3. **WHY.** GraphQL is a common choice for a solo founder's first API and
   generated servers ship with introspection on and no depth or cost limits;
   it is not known which of the sheet's rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the limits a GraphQL server needs; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Designs made with the brain that pick
   GraphQL get request-count rate limits that one nested query walks past.

   **Result.** Recall 8 of 10 against the OWASP sheet, 9 of 10 with
   graphql.org's security page; the CSRF point is in neither source. One
   card centred on demand limits and field-level access; 407 in the brain.

### Card 118 · Coding-styles brain, optimise up front or measure first (R-110) · 2026-12-04

Process note: Pike's five rules were displayed while checking the source
existed, before this card and its ticket were opened (lapse, recorded on
R-110); recall is measured only for The Pragmatic Programmer's pages.

1. **WHERE WE ARE.** The coding-styles brain (25 cards) has nothing on when
   to optimise code for speed; the system-design brain has measuring database
   response time (hpm.measure-response-time).
2. **WHAT WE ARE DOING.** Write one card from Rob Pike's rules in "Notes on
   Programming in C" (saved) and The Pragmatic Programmer's "Algorithm Speed"
   (user's library), quotes checked by style_audit.py. Recall of the
   Pragmatic Programmer part frozen first (experiments/coding-recall/
   memory-speed.md).
3. **WHY.** "Make this faster" requests get clever rewrites before anyone
   measures; it is not known which of the books' rules Claude attributes
   correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/simplicity.md,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** Optimisation advice in the brain stops at
   the database.

   **Result.** Recall 4 of 4 on The Pragmatic Programmer's part (Pike's not
   tested, lapse recorded); the card centres on measuring before tuning and
   preferring simple algorithms at small n. 26 cards in the coding-styles
   brain.

### Card 117 · System-design brain, JSON Web Tokens: what a verifier must check (RFC 8725) (R-109) · 2026-12-04

1. **WHERE WE ARE.** The brain (405 cards) mentions unsigned JWTs once
   (websec.issuing-api-keys, from OWASP API2) but has no card on verifying
   JWTs properly.
2. **WHAT WE ARE DOING.** Write one card from RFC 8725, "JSON Web Token Best
   Current Practices" (IETF, BCP 225), fetched after this card, quotes
   checked by audit.py. Recall frozen first (experiments/security-recall/
   memory-12.md).
3. **WHY.** Generated auth code decodes tokens without pinning algorithms or
   checking audience; it is not known which of the RFC's rules Claude states
   correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the verifier's checklist; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Tokens accepted with "alg: none" or
   minted for another service stay possible in designs made with the brain.

   **Result.** Recall 6 of 6, plus header-driven key lookup risks that recall
   did not list. One card; 406 in the brain.

### Card 116 · System-design brain, third-party scripts on your pages (R-108) · 2026-12-04

1. **WHERE WE ARE.** The brain (404 cards) points at third-party scripts
   from the PCI and CSP cards but has no card on managing them: analytics,
   tag managers, chat widgets and A/B testing tools that run inside your
   pages.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Third Party JavaScript
   Management Cheat Sheet (fetched after this card), quotes checked by
   audit.py. Recall frozen first (experiments/security-recall/memory-11.md).
3. **WHY.** Products add a widget with one script tag and give its vendor
   full access to the page; it is not known which of the sheet's defences
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the choices per script; if lower, it corrects the defences.
6. **CONSEQUENCE OF NOT DOING IT.** The cards that warn about scripts on
   payment pages have nothing to point to.

   **Result.** Recall 2 of 3 supported, 1 unchecked; the card centres on the
   choice per script (pin or mirror, sandbox, data layer, keep off sensitive
   pages). 405 in the brain.

### Card 115 · System-design brain, running containers with least privilege (R-107) · 2026-12-04

1. **WHERE WE ARE.** The brain (403 cards) has small images (dd.small-images)
   and Kubernetes probes and limits, but not how a container should run:
   as which user, with which capabilities, and with what access to the host.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Docker Security Cheat
   Sheet (fetched after this card), quotes checked by audit.py. Recall frozen
   first (experiments/infra-recall/memory-5.md).
3. **WHY.** Generated Dockerfiles and compose files run as root and mount the
   Docker socket for convenience; it is not known which of the sheet's rules
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the runtime settings; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** One compromised container can become
   control of the host.

   **Result.** Recall 6 of 6, plus one rule recall did not list (Docker's
   port publishing bypasses UFW). One card; 404 in the brain.

### Card 114 · System-design brain, error responses that leak internals (R-106) · 2026-12-04

1. **WHERE WE ARE.** The brain (402 cards) has the shape of API errors
   (microservices.error-contract) but not what an error must never reveal to
   the caller: stack traces, queries, versions, debug pages.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Error Handling Cheat
   Sheet (fetched after this card), quotes checked by audit.py. Recall frozen
   first (experiments/security-recall/memory-10.md).
3. **WHY.** Apps generated with a framework's development settings ship
   detailed error pages to production; it is not known which of the sheet's
   specifics Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the global handler decision; if lower, it corrects the specifics.
6. **CONSEQUENCE OF NOT DOING IT.** Errors hand attackers a map of the stack.

   **Result.** Recall 2 of 4 supported, 2 partly (below the line); the card
   keeps to the sheet's rule (global handler, generic response, details
   logged) and marks the rest as inference. 403 in the brain.

### Card 113 · System-design brain, open redirects: where ?next= may send users (R-105) · 2026-12-04

1. **WHERE WE ARE.** The brain (401 cards) has no card on redirect targets
   taken from requests, which login flows ("return to where you were") add
   almost by default.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Unvalidated Redirects
   and Forwards Cheat Sheet (fetched after this card), quotes checked by
   audit.py. Recall frozen first (experiments/security-recall/memory-9.md).
3. **WHY.** A redirect that trusts ?next= lets phishing links start on your
   real domain; it is not known which of the sheet's defences Claude states
   correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the redirect policy; if lower, it corrects the defences.
6. **CONSEQUENCE OF NOT DOING IT.** Login flows designed with the brain can
   be used to make phishing links look trustworthy.

   **Result.** Recall 3 of 4 supported, 1 partly; the card centres on the
   redirect policy (server-side map, local-only returns, parser-based
   allow-list). 402 in the brain.

### Card 112 · System-design brain, session lifetime: timeouts, renewal and logout (R-104) · 2026-12-04

1. **WHERE WE ARE.** The brain (400 cards) has session-ID entropy and cookie
   settings (websec.passwords-and-sessions) but not a session's lifetime:
   when it expires, when its ID changes, and what logout must do.
2. **WHAT WE ARE DOING.** Write one card from the OWASP Session Management
   Cheat Sheet already saved (doc owasp-cs-session, read this morning for a
   different section), quotes checked by audit.py. Recall frozen first
   (experiments/security-recall/memory-8.md); it may be partly contaminated
   by this morning's reading.
3. **WHY.** Generated apps often keep sessions alive forever and keep the
   same ID across login; it is not known which of the sheet's numbers Claude
   states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, verified.tsv,
   SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the lifecycle decisions; if lower, it corrects the numbers.
6. **CONSEQUENCE OF NOT DOING IT.** Stolen or fixed session IDs stay valid
   indefinitely in designs made with the brain.

   **Result.** Recall 5 of 5 (possibly helped by this morning's reading);
   the card centres on the lifecycle decisions. 401 in the brain.

### Card 111 · System-design brain, mass assignment: which fields a request may set (R-103) · 2026-12-04

1. **WHERE WE ARE.** The brain (399 cards) has authorisation per request and
   object IDs, but not property-level control: whether a request can set or
   read fields of an object it should not (role, price, owner, isAdmin).
2. **WHAT WE ARE DOING.** Write one card from OWASP's Mass Assignment Cheat
   Sheet and OWASP API Security Top 10 2023, API3 Broken Object Property
   Level Authorization (fetched after this card), quotes checked by audit.py.
   Recall frozen first (experiments/security-recall/memory-7.md).
3. **WHY.** Generated handlers often pass the request body straight into the
   ORM's create or update; it is not known which of OWASP's specifics Claude
   states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   allow-listing fields both ways; if lower, it corrects the specifics.
6. **CONSEQUENCE OF NOT DOING IT.** A user can make themselves an admin by
   adding one field to a profile update.

   **Result.** Recall 4 of 4; the card centres on allow-listing fields in
   both directions (input objects in, chosen properties out). 400 cards in
   the brain.

### Card 110 · System-design brain, Content Security Policy (R-102) · 2026-12-04

1. **WHERE WE ARE.** The brain (398 cards) mentions CSP only in passing (the
   PCI and XSS cards); nothing on how to write and roll out a policy.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Content Security Policy
   Cheat Sheet (fetched after this card), quotes checked by audit.py. Recall
   frozen first (experiments/security-recall/memory-6.md).
3. **WHY.** Policies copied from examples are often allow-lists that add
   little; it is not known which of the sheet's current recommendations
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   strict policy and rollout; if lower, it corrects the recommendations.
6. **CONSEQUENCE OF NOT DOING IT.** The XSS card's second line of defence is
   named but never described.

   **Result.** Recall 4 of 6 supported, 2 partly; the card centres on a
   strict nonce or hash policy, header delivery, report-only and
   frame-ancestors. 399 in the brain.

### Card 109 · System-design brain, CSRF: requests your users did not mean to send (R-101) · 2026-12-04

1. **WHERE WE ARE.** The brain (397 cards) has sessions and CORS but no card
   on cross-site request forgery, which the CORS card says CORS does not
   prevent.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Cross-Site Request
   Forgery Prevention Cheat Sheet (fetched after this card), quotes checked
   by audit.py. Recall frozen first (experiments/security-recall/memory-5.md).
3. **WHY.** Cookie-based apps generated quickly often have no CSRF defence
   or rely on SameSite alone; it is not known which of the sheet's current
   recommendations Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the choice of defence; if lower, it corrects the recommendations.
6. **CONSEQUENCE OF NOT DOING IT.** The CORS card points to a defence the
   brain never describes.

   **Result.** Recall 6 of 6; the card centres on the order of defences
   (framework first, tokens, Fetch Metadata with fallback, SameSite only as
   depth) and login CSRF. 398 in the brain.

### Card 108 · System-design brain, CORS: which other sites may call your API from a browser (R-100) · 2026-12-04

1. **WHERE WE ARE.** The brain (396 cards) has no card on cross-origin
   resource sharing, which decides whether another website's scripts can
   read your API's responses with your users' cookies.
2. **WHAT WE ARE DOING.** Write one card from MDN's CORS guide and OWASP's
   HTML5 Security Cheat Sheet (CORS section), fetched after this card, quotes
   checked by audit.py. Recall frozen first (experiments/security-recall/
   memory-4.md).
3. **WHY.** "Fix the CORS error" is a common prompt, and the quick fixes
   (allow every origin, echo the Origin header) open the API to any site; it
   is not known which rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the allow-list decision; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** The brain says nothing when a model
   "fixes" CORS by allowing everything.

   **Result.** Recall 4 of 5 supported, 1 partly; the card centres on the
   allow-list decision, credentials, and CORS not being access control. 397
   in the brain.

### Card 107 · System-design brain, dev/prod parity and disposable processes (Twelve-Factor App) (R-099) · 2026-12-04

1. **WHERE WE ARE.** The brain (395 cards) has secrets out of code and
   uniformity of environments (sre.uniformity), but not the Twelve-Factor
   rules on keeping development like production, processes that start fast
   and stop cleanly, and logs as streams.
2. **WHAT WE ARE DOING.** Write one card from The Twelve-Factor App
   (12factor.net: config, backing services, dev/prod parity, disposability,
   logs), fetched after this card, quotes checked by audit.py. Recall frozen
   first (experiments/infra-recall/memory-4.md).
3. **WHY.** Small products run SQLite locally and Postgres in production and
   lose work when a container is stopped mid-job; it is not known which of
   the methodology's specific rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the decisions; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** "Works on my machine" gaps and lost jobs
   on deploy stay outside the brain.

   **Result.** Recall 5 of 5; the card centres on the decisions (same
   backing services everywhere, graceful SIGTERM, reentrant jobs, config in
   the environment, logs to stdout). 396 in the brain.

### Card 106 · Coding-styles brain, code review: when to approve, how big, how fast (R-098) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (24 cards) has testing but no
   card on reviewing changes, the main check on code written by models.
2. **WHAT WE ARE DOING.** Write one card from Google's Engineering Practices
   documentation ("The Standard of Code Review", "Small CLs", "Speed of Code
   Reviews"), fetched after this card, quotes checked by style_audit.py.
   Recall frozen first (experiments/coding-recall/memory-review.md).
3. **WHY.** Reviews of generated code swing between rubber-stamping large
   changes and blocking on style; it is not known which of Google's specific
   rules Claude states correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, lookup.py,
   style_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** "Review this PR" requests get a list of
   nits instead of the decision rule.

   **Result.** Recall 5 of 5; the card centres on the decision rule
   (approve a net improvement), size, speed, and reading every line of
   model-written code. 25 cards in the coding-styles brain.

### Card 105 · Coding-styles brain, pass dependencies in or reach for them (R-097) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (23 cards) has effects at the
   edges and mocks, but not how an object gets the things it uses: created
   inside, fetched from a global or singleton, or passed in.
2. **WHAT WE ARE DOING.** Write one card from Clean Code ch. 11 "Systems",
   Growing Object-Oriented Software and Working Effectively with Legacy Code
   (user's library), quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-di.md).
3. **WHY.** Generated code creates clients and connections inside functions
   or reaches for module-level singletons; it is not known which of the
   books' rules Claude attributes correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md or core.md,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** "Make this testable" requests get
   frameworks instead of the simpler move the books describe.

   **Result.** Recall 6 of 6; the card centres on tuning (constructor
   injection, wiring in main, singletons as hidden globals). 24 cards in the
   coding-styles brain.

### Card 104 · Make room in the company brain's description (E-039) · 2026-12-04

1. **WHERE WE ARE.** The company description is at 1,371 of 1,400
   characters; three of tonight's commits were stopped by the length check.
2. **WHAT WE ARE DOING.** Replace the description's list of thirteen book
   titles with four plus "and others", and add a full list of books and
   evidence sources to the body of company-brain/SKILL.md.
3. **WHY.** It is not known whether the description can keep every topic and
   its trigger clause with room for future cards once the book list is short.
4. **WHAT IS AFFECTED.** company-brain/SKILL.md; installed copy.
5. **CONCLUSION IF WE DO IT.** If the description drops below about 1,250
   characters with every topic and the "Use when" clause intact, the change
   stays; if not, topics must be grouped instead.
6. **CONSEQUENCE OF NOT DOING IT.** Every new company card needs ad hoc
   trimming of unrelated phrases.

   **Result.** First branch: 1,174 characters with every topic and the
   trigger clause kept; the full source list is in the body.

### Card 103 · Company brain, interviewing engineers when candidates have AI (R-096) · 2026-12-04

1. **WHERE WE ARE.** The company brain (22 cards) covers who to hire first
   (company.first-hires) but not how to tell in an interview whether someone
   can do the work, now that remote candidates can use AI assistants live.
2. **WHAT WE ARE DOING.** Write one card from Gayle Laakmann McDowell's
   Cracking the Coding Interview (6th ed., user's library) on what interviews
   measure and why companies accept false negatives, set against Sundar
   Pichai's June 2025 statement on in-person rounds (Lex Fridman podcast
   transcript), quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-13.md).
3. **WHY.** Founders copy big-company interview loops into a world where
   take-home and remote tests can be solved by a model; it is not known
   which specifics Claude recalls correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/money-and-people.md, lookup.py,
   company_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   what to measure and how; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** The hiring card says whom to hire but
   not how to find out.

   **Result.** Recall 2 of 4 supported, 1 partly, 1 unchecked (below the
   line); the card keeps to what McDowell and Pichai actually say: false
   negatives accepted by big companies, and fundamentals checked in person
   while AI skill is valued. 23 cards in the company brain.

### Card 102 · System-design brain, AI agents optimise the measure, not the intent (AIMA; METR 2025) (R-095) · 2026-12-04

1. **WHERE WE ARE.** The brain (394 cards) has agent permissions and run
   limits (llm.*, awsai.*) and gaming of human metrics
   (sre.reliability-incentives), but nothing on an AI agent satisfying the
   check it was given (tests pass, score rises) without doing the task.
2. **WHAT WE ARE DOING.** Write one card from Russell & Norvig's Artificial
   Intelligence: A Modern Approach (3rd ed., user's library) on performance
   measures and METR's June 2025 report on reward hacking by frontier models
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/agents-recall/memory.md).
3. **WHY.** Founders hand coding agents goals like "make CI green"; it is not
   known which documented behaviours Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/llm.md or a new
   cards/agents.md, BOOKS, WEB, sources, verified.tsv, SKILL.md); BRANCHES.md;
   README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   how to specify and check agent work; if lower, it corrects the facts.
6. **CONSEQUENCE OF NOT DOING IT.** The brain trusts "all tests pass" from an
   agent that may have edited the tests.

   **Result.** Recall 5 of 6 supported, 1 unchecked; the card centres on
   specifying and checking agent work, with METR's rates (39 of 128 runs on
   RE-Bench; 80% even when told not to cheat). 395 in the brain.

### Card 101 · System-design brain, turning text into index terms (IIR ch. 2) (R-094) · 2026-12-04

1. **WHERE WE ARE.** The brain (393 cards) has in-product keyword search
   (search.keyword-search-in-product) and search evaluation (ir.*), but not
   the decisions between them: how text becomes terms (tokens, stop words,
   case, stemming) and what each choice costs in precision or recall.
2. **WHAT WE ARE DOING.** Write one card from Manning, Raghavan & Schütze,
   Introduction to Information Retrieval, chapter 2 (user's library, key ir),
   quotes checked by audit.py. Recall frozen first
   (experiments/search-recall/memory-2.md).
3. **WHY.** E-038 tested stemming on this project's own search; the book's
   statements about when stemming helps are the general version; it is not
   known which Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/ir.md or db.md,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the choices; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** Search advice stops at "use full-text
   search" without the trade-offs inside it.

   **Result.** Recall 4 of 5 supported, 1 partly; the card centres on the
   choices and their recall-precision cost, and the book's verdict on
   English stemming matches E-038's result. 394 in the brain.

### Card 100 · Company brain, one-on-ones with the first team (Managing Humans) (R-093) · 2026-12-04

1. **WHERE WE ARE.** The company brain (21 cards) covers trust and conflict
   and giving control, but not the regular meeting where a founder hears
   from each person: the one-on-one.
2. **WHAT WE ARE DOING.** Write one card from Michael Lopp's Managing Humans
   (user's library), set against Gallup's 2025 finding on managers already
   saved (gallup-2025), quotes checked by company_audit.py. Recall frozen
   first (experiments/company-recall/memory-12.md).
3. **WHY.** First-time founders run one-on-ones as status updates or skip
   them; it is not known which of Lopp's specifics Claude recalls correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, lookup.py,
   company_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   how to run the meeting; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** The team branch says how to build trust
   but not the weekly habit where it is built or lost.

   **Result.** Recall 5 of 5; the card centres on running the meeting (fixed
   weekly time, at least 30 minutes, not status, the quiet answer). 22 cards
   in the company brain.

### Card 99 · System-design brain, normalise or denormalise the schema (R-092) · 2026-12-04

1. **WHERE WE ARE.** The brain (392 cards) has indexes, schema changes and
   scaling one database, but nothing on table design itself: when repeating
   data causes update anomalies and when copying data for reads is worth it.
2. **WHAT WE ARE DOING.** Write one card from Elmasri & Navathe's
   Fundamentals of Database Systems (7th ed., user's library), chapter 14 on
   design guidelines and normal forms, quotes checked by audit.py. Recall
   frozen first (experiments/db-recall/memory-4.md).
3. **WHY.** Generated schemas often put everything in one wide table or copy
   fields across tables; it is not known which of the book's guidelines
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, BOOKS, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the design decision; if lower, it corrects the definitions.
6. **CONSEQUENCE OF NOT DOING IT.** The brain advises on indexes for a schema
   whose shape it never questions.

   **Result.** Recall 4 of 5 supported, 1 unchecked; the card centres on the
   four guidelines and on denormalising deliberately, with the anomalies
   written down. 393 in the brain.

### Card 98 · Company brain, paying and motivating the first people (Drive) (R-091) · 2026-12-04

1. **WHERE WE ARE.** The company brain (20 cards) covers who to hire and how
   to lead them, but not how to pay and motivate them: bonuses for targets,
   or fair base pay plus autonomy.
2. **WHAT WE ARE DOING.** Write one card from Daniel Pink's Drive (user's
   library) and Kuvaas & Ding's 2025 preprint on pay for performance and
   autonomous motivation (found by one web search, fetched after this card),
   quotes checked by company_audit.py. Recall of Drive frozen first
   (experiments/company-recall/memory-11.md); the preprint's search snippet
   was seen before freezing, so it is not part of the recall test.
3. **WHY.** Early teams and contractors are often paid with target bonuses
   copied from sales; it is not known which of Drive's specific claims Claude
   recalls correctly or whether 2025 evidence still supports them.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, lookup.py,
   company_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the preprint supports Pink's claim, the card
   says so with its limits; if it contradicts it, the card says that instead.
6. **CONSEQUENCE OF NOT DOING IT.** The brain has no answer to "should I give
   my first engineer a bonus for shipping features on time?"

   **Result.** The 2025 studies neither simply support nor contradict Pink:
   performance pay went with worse outcomes when read as control and better
   ones when read as information. The card says that. 21 cards in the
   company brain.

### Card 97 · Does light stemming plus a small synonym list raise system-design search recall? (E-038, T-018) · 2026-12-04

1. **WHERE WE ARE.** E-034 found the system-design search misses cards when
   the user's words differ in form ("retry"/"retries") or vocabulary
   ("customer's data separate"/"tenant isolation"); its three questions were
   then used for tuning, so they cannot test a fix (T-018).
2. **WHAT WE ARE DOING.** Freeze a stemming rule and a synonym list, then 20
   fresh plain-language questions with expected cards, then score top-20 and
   top-5 recall for the current search, stemming alone, and stemming plus
   synonyms (experiments/search-stem/).
3. **WHY.** Whether either change finds more of the expected cards on
   questions it was not tuned on is unknown.
4. **WHAT IS AFFECTED.** system-design-brain/lookup.py search (and crafter's
   copy of BM25) if adopted; crafter SKILL.md's advice to rephrase; T-018.
5. **CONCLUSION IF WE DO IT.** If a variant finds at least 3 more expected
   cards in the top 20 than the current search and loses at most 1, adopt it
   in lookup.py and crafter; otherwise keep the current search and record
   T-018 as answered "no".
6. **CONSEQUENCE OF NOT DOING IT.** The brain's main entry point keeps
   missing cards for ordinary wording, and the rephrasing advice stays the
   only fix.

   **Result.** Second branch: no variant found more expected cards (23 of 24
   in the top 20 for all three; 20 of 24 in the top 5). The baseline was near
   its ceiling because the questions' author also wrote the cards, so the
   test could not have shown a gain of 3; search left unchanged, and a test
   with questions from someone else is logged as T-024.

### Card 96 · Coding-styles brain, fail fast or program defensively (R-090) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (22 cards) has how errors are
   reported (style.errors) but not what code should do when it meets a state
   that should be impossible: carry on safely, or stop at once.
2. **WHAT WE ARE DOING.** Write one card from The Pragmatic Programmer (user's
   library; "Dead Programs Tell No Lies", "Assertive Programming", "Design by
   Contract") and Armstrong's thesis (already saved), quotes checked by
   style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-failfast.md).
3. **WHY.** Generated code wraps everything in try/except and default values,
   which hides bugs; it is not known which of the books' rules Claude
   attributes correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, lookup.py,
   style_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** "Make this more robust" requests get
   more defensive code, the opposite of what both sources advise.

   **Result.** Recall 5 of 5; the card centres on tuning, and records that
   the two sources use "defensive" in opposite senses while agreeing on
   failing fast. 23 cards in the coding-styles brain.

### Card 95 · System-design brain, children's data and age checks (COPPA 2025, UK Online Safety Act) (R-089) · 2026-12-04

1. **WHERE WE ARE.** The brain (391 cards) has privacy duties for adults
   (privacy.*) but nothing on users who may be children, where the US rule
   changed in 2025 and the UK requires age checks for some services.
2. **WHAT WE ARE DOING.** Write one card from the FTC's final COPPA rule
   amendments (Federal Register, 22 April 2025) and the UK Online Safety Act
   2023 (legislation.gov.uk), fetched after this card, quotes checked by
   audit.py. Recall frozen first (experiments/children-recall/memory.md).
3. **WHY.** Consumer products, games and chat features reach children
   whether planned or not; it is not known which 2025 changes and dates
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/privacy.md, WEB,
   sources, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the design consequences; if lower, it corrects the rules and dates.
6. **CONSEQUENCE OF NOT DOING IT.** Products designed with the brain collect
   children's data and share it with advertisers without the separate consent
   the 2025 rule requires.

   **Result.** Recall 7 of 7; the card centres on the design consequences
   (separate consent for third-party disclosure, retention limits, security
   programme, highly effective age checks). 392 in the brain.

### Card 94 · Company brain, hearing the brutal facts (Good to Great) (R-088) · 2026-12-04

1. **WHERE WE ARE.** The company brain (19 cards) has when to pivot
   (company.pivot-or-persevere) but nothing on how a founder makes sure bad
   news reaches them in time to decide.
2. **WHAT WE ARE DOING.** Write one card from Good to Great's chapter
   "Confront the Brutal Facts (Yet Never Lose Faith)" (user's library), set
   against the 2026 shutdowns already saved (tc-ai-graveyard), quotes checked
   by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-10.md).
3. **WHY.** Solo founders working with agreeable AI tools may hear fewer
   unwelcome facts; it is not known which of Collins's specific practices
   Claude recalls correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, lookup.py,
   company_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the practices; if lower, it corrects them.
6. **CONSEQUENCE OF NOT DOING IT.** The decide branch covers estimating and
   judging but not keeping the channel for bad news open.

   **Result.** Recall 5 of 5; the card centres on the four practices and the
   Stockdale Paradox, set against 2026 shutdowns where platforms absorbed the
   product. 20 cards in the company brain.

### Card 93 · Coding-styles brain, inheritance or composition (R-087) · 2026-12-04

Opened after the sources were read (process lapse, recorded on R-087); no
recall measurement for this card.

1. **WHERE WE ARE.** The coding-styles brain (21 cards) covers types versus
   operations and data versus objects but not whether to reuse behaviour by
   subclassing or by holding and delegating to another object.
2. **WHAT WE ARE DOING.** Write one card from Refactoring (Refused Bequest,
   Replace Inheritance with Delegation, Replace Delegation with Inheritance)
   and Effective Go's section on embedding, quotes checked by style_audit.py.
3. **WHY.** "Favour composition" is repeated as a rule; Fowler's book argues
   both directions with conditions; it is not on any card which conditions.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, verified.tsv,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If the sources give conditions for each
   direction, the card states them; if they only give a slogan, the card is
   not written.
6. **CONSEQUENCE OF NOT DOING IT.** "Use composition" requests get the slogan
   without the conditions under which Fowler moves the other way.

   **Result.** The sources give conditions in both directions (delegate when
   a subclass would refuse part of the interface; inherit again when every
   method is forwarded and the delegate is not shared mutable state). One
   card; 22 in the coding-styles brain. No recall measurement.

### Card 92 · System-design brain, serving user-uploaded files safely (R-086) · 2026-12-04

1. **WHERE WE ARE.** The brain (390 cards) checks and stores uploads
   (websec.file-uploads, sdi.upload-pipeline) but not how they are served
   back: from which domain, with which headers, behind which links.
2. **WHAT WE ARE DOING.** Write one card from Google's 2012 security post on
   content hosting, MDN's X-Content-Type-Options and Content-Disposition
   pages, and AWS's documentation on presigned URLs (fetched after this card),
   quotes checked by audit.py. Recall frozen first
   (experiments/serving-recall/memory.md).
3. **WHY.** A file served from the app's own domain can run as part of the
   app; a "private" link may be shareable forever; it is not known which of
   these rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB,
   sources, verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the serving decisions; if lower, it corrects the facts.
6. **CONSEQUENCE OF NOT DOING IT.** Uploads are checked on the way in and
   served back in the most dangerous way.

   **Result.** Recall 4 of 5 supported, 1 partly; the card centres on the
   serving decisions (separate origin, nosniff and attachment headers,
   per-file expiring links). 391 in the brain.

### Card 91 · System-design brain, text for many languages: encoding, names, plurals (R-085) · 2026-12-04

1. **WHERE WE ARE.** The brain (389 cards) has time zones but nothing on
   internationalisation, where forms and messages built around English break
   for most of the world's users.
2. **WHAT WE ARE DOING.** Write one card from W3C's articles on choosing a
   character encoding and on personal names around the world, and Unicode
   CLDR's plural rules (fetched after this card), quotes checked by audit.py.
   Recall frozen first (experiments/i18n-recall/memory.md).
3. **WHY.** Generated forms ask for first and last name and build messages
   with "1 item(s)"; it is not known which rules Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/webq.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the design choices; if lower, it corrects the facts.
6. **CONSEQUENCE OF NOT DOING IT.** Products designed with the brain reject
   real names and print wrong plurals as soon as they leave English.

   **Result.** Recall 3 of 5 supported, 1 partly, 1 unchecked; the card
   keeps to what the pages say (UTF-8 everywhere, full-name field plus "what
   should we call you", bytes not characters, six plural categories). 390.

### Card 90 · System-design brain, SMS verification abuse (SMS pumping) (R-084) · 2026-12-04

1. **WHERE WE ARE.** The brain (388 cards) restricts text-message codes as
   an authenticator (websec.password-rules-and-passkeys) but has nothing on
   the cost attack against any feature that sends SMS on request.
2. **WHAT WE ARE DOING.** Write one card from Twilio's documentation on
   preventing SMS pumping and toll fraud (fetched after this card), quotes
   checked by audit.py. Recall frozen first (experiments/sms-recall/memory.md).
3. **WHY.** A sign-up form that sends a code to any number lets attackers
   run up the bill; it is not known which signals and controls Claude names.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB,
   sources, verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the controls; if lower, it corrects the facts.
6. **CONSEQUENCE OF NOT DOING IT.** Phone sign-up is designed without the
   attack that most often makes it expensive.

   **Result.** Recall 2 of 3 supported, 1 partly; the card centres on the
   controls (countries, retry delays, limits, bot checks, line type,
   conversion alerts). 389 in the brain.

### Card 89 · System-design brain, issuing API keys to customers (R-083) · 2026-12-04

1. **WHERE WE ARE.** The brain (387 cards) covers keeping your own secrets
   out of code (websec.secrets-out-of-code) but not designing the keys your
   product issues when it offers an API.
2. **WHAT WE ARE DOING.** Write one card from GitHub's engineering post on
   its token formats, GitHub's secret scanning partner program documentation
   and OWASP API Security Top 10 2023, API2 Broken Authentication (fetched
   after this card), quotes checked by audit.py. Recall frozen first
   (experiments/apikeys-recall/memory.md).
3. **WHY.** Keys customers paste into code leak; a recognisable format lets
   scanners catch them; it is not known which specifics Claude states
   correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB,
   sources, verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the design choices; if lower, it corrects the specifics.
6. **CONSEQUENCE OF NOT DOING IT.** A product's API keys are random strings
   nobody can recognise when they leak.

   **Result.** Recall 4 of 4; the card centres on the key format (prefix,
   underscore, checksum), the leak path through secret scanning, and keeping
   API keys out of user authentication. 388 in the brain.

### Card 88 · System-design brain, keyword search inside the product (R-082) · 2026-12-04

1. **WHERE WE ARE.** The brain (386 cards) evaluates search (ir.*) and
   designs indexes (ddia.index-design) but has no card on building the search
   box itself: why LIKE fails, what full-text search adds, and typo tolerance.
2. **WHAT WE ARE DOING.** Write one card from PostgreSQL's documentation on
   full text search (introduction, ranking, index types) and the pg_trgm
   module (fetched after this card), quotes checked by audit.py. Recall
   frozen first (experiments/search-recall/memory.md).
3. **WHY.** Generated code implements search as `LIKE '%term%'`; it is not
   known which of the documented limits and options Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the choice between LIKE, full text, trigram and a dedicated engine; if
   lower, it corrects the facts.
6. **CONSEQUENCE OF NOT DOING IT.** Small products ship a search box that
   misses word forms, cannot rank, and scans the whole table.

   **Result.** Recall 6 of 6; the card centres on the choice between LIKE,
   full text with a GIN index, trigram similarity and a dedicated engine.
   387 in the brain.

### Card 87 · Coding-styles brain, static or dynamic types (R-081) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (20 cards) has parsing at the
   boundary and illegal states (King, Minsky) but no card on whether to add
   static types at all, one of the commonest style requests.
2. **WHAT WE ARE DOING.** Write one card from Cardelli's "Type Systems",
   Gao, Bird & Barr's "To Type or Not to Type" (ICSE 2017) and a transcript
   of Hickey's "Effective Programs" (2017), fetched after this card, quotes
   checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-types.md).
3. **WHY.** "Add types" and "this is over-typed" pull in opposite directions;
   the one measured number (how many bugs types catch) is often misquoted;
   it is not known whether Claude states it correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/functional.md,
   lookup.py, style_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning; if lower, it corrects the numbers and attributions.
6. **CONSEQUENCE OF NOT DOING IT.** Typing requests get an opinion instead of
   the schools and the one measurement.

   **Result.** Recall 6 of 6; the card centres on tuning, with the study's
   other number (55% of undetected bugs were specification errors) beside
   the 15%. 21 cards in the coding-styles brain.

### Card 86 · System-design brain, application logging: what to record and what never to log (R-080) · 2026-12-04

1. **WHERE WE ARE.** The brain (385 cards) covers where security logs live
   and how long (bsrs.investigation-logging) but not which application events
   to record, what must never be written to a log, or log injection.
2. **WHAT WE ARE DOING.** Write one card from OWASP's Logging Cheat Sheet
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/logging-recall/memory.md).
3. **WHY.** Generated code logs whole request bodies and headers, tokens
   included, and AI products log prompts; it is not known which items of the
   sheet's lists Claude omits.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB,
   sources, verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the decisions; if lower, it corrects the lists.
6. **CONSEQUENCE OF NOT DOING IT.** Logs become the easiest place to steal
   session tokens and personal data from, and miss the events an
   investigation needs.

   **Result.** Recall 4 of 5 supported, 1 partly; the card adds what recall
   lacked: URL credentials and session-replay form fields in the exclusion
   list, and structured formats as the defence against log injection. 386.

### Card 85 · System-design brain, cookie and tracker consent (EU and UK) (R-079) · 2026-12-04

1. **WHERE WE ARE.** The brain (384 cards) has GDPR duties (privacy.*) but
   nothing on consent for cookies, pixels and similar trackers, which every
   product with analytics meets on day one.
2. **WHAT WE ARE DOING.** Write one card from the EDPB's cookie banner
   taskforce report (2023), its Guidelines 2/2023 on the technical scope of
   ePrivacy Article 5(3), and the UK ICO's guidance (fetched after this
   card), quotes checked by audit.py. Recall frozen first
   (experiments/cookies-recall/memory.md).
3. **WHY.** AI-built sites add analytics and a banner with only "Accept";
   it is not known which current rules (EU banner design, UK 2025 changes)
   Claude states correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/privacy.md, WEB,
   sources, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   which trackers need consent and how the banner must work; if lower, it
   corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Designs ship analytics that fire before
   consent behind a banner that regulators have said is not valid.

   **Result.** Recall 4 of 6 fully supported, 1 partly, 1 unchecked; the UK
   statistics exception (in force 5 February 2026) is now on the card with
   its conditions. One card; 385 in the brain.

### Card 84 · Coding-styles brain, concurrency: shared memory with locks or messages (R-078) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (19 cards) has where state
   lives (style.where-state-lives) but nothing on code that runs at the same
   time, where the schools differ most sharply.
2. **WHAT WE ARE DOING.** Write one card from SICP §3.4, Effective Go's
   section on sharing and Joe Armstrong's 2003 thesis on Erlang (fetched
   after this card), quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-concurrency.md).
3. **WHY.** Generated concurrent code reaches for locks and shared maps by
   default; it is not known which of the schools' rules Claude attributes
   correctly.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md, lookup.py,
   style_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** "Make this concurrent" or "fix this race"
   gets one school's answer as the only one.

   **Result.** Recall 8 of 8; the card centres on tuning, with Go's own
   caveat that channels can be overkill. 20 cards in the coding-styles brain.

### Card 83 · System-design brain, controlling what search engines index (R-077) · 2026-12-04

1. **WHERE WE ARE.** The brain (383 cards) has nothing on robots.txt,
   noindex or AI crawler controls, which decide whether staging sites,
   private pages or a product's content end up in search results.
2. **WHAT WE ARE DOING.** Write one card from Google Search Central's
   robots.txt introduction, its noindex page and its list of common crawlers
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/robots-recall/memory.md).
3. **WHY.** "Block it in robots.txt" is the common answer and does not keep a
   page out of the index; it is not known whether Claude states the rule and
   the AI-crawler controls correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/webq.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the choice per kind of page; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** Staging and private URLs leak into search
   behind a robots.txt that does not do what the design assumed.

   **Result.** Recall 4 of 5 supported, 1 partly; the card centres on the
   mechanism per kind of page, and adds that Google-Extended does not reach
   AI Overviews (a Search Console control does). 384 in the brain.

### Card 82 · System-design brain, sending webhooks to customers (R-076) · 2026-12-04

1. **WHERE WE ARE.** The brain (382 cards) covers receiving a provider's
   webhooks (pay.webhook-events) but not offering webhooks to your own
   customers, where your server calls URLs they supply.
2. **WHAT WE ARE DOING.** Write one card from the Standard Webhooks
   specification and OWASP's Server-Side Request Forgery Prevention Cheat
   Sheet (fetched after this card), quotes checked by audit.py. Recall frozen
   first (experiments/webhooks-recall/memory.md). Also mark incident
   communication as covered by the sre.incident-* cards in BRANCHES.md.
3. **WHY.** A SaaS that sends webhooks must sign, retry and dedupe them, and
   must not let a customer's URL reach its internal network; it is not known
   which of the spec's specifics or the SSRF defences Claude omits.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the sender's design choices; if lower, it corrects the specifics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain helps a product consume
   webhooks and is silent when the product starts sending them.

   **Result.** Recall 7 of 7; the card centres on the sender's choices
   (per-endpoint secrets, stable IDs, a multi-day retry schedule, an outbound
   path that cannot reach internal addresses). 383 in the brain.

### Card 81 · System-design brain, storing times: instants, wall times and zones (R-075) · 2026-12-04

1. **WHERE WE ARE.** The brain (381 cards) has clocks in distributed
   systems (ddia) but nothing on storing the times users enter, which every
   booking, reminder or calendar feature needs.
2. **WHAT WE ARE DOING.** Write one card from W3C's note "Working with Time
   and Time Zones" and Jon Skeet's "Storing UTC is not a silver bullet"
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/time-recall/memory.md).
3. **WHY.** "Store everything in UTC" is the default advice and is wrong for
   future local-time events; it is not known whether Claude states the
   exception and its reason correctly.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   which kind of time each field holds; if lower, it corrects the rule.
6. **CONSEQUENCE OF NOT DOING IT.** Designs convert future appointments to
   UTC and move them by an hour when a government changes its clocks.

   **Result.** Recall 6 of 6; the card centres on which kind of time each
   field holds, with Skeet's caveat for the recent past. 382 in the brain.

### Card 80 · System-design brain, scheduled jobs: overlapping, missed and delayed runs (R-074) · 2026-12-04

1. **WHERE WE ARE.** The brain (380 cards) has queues and background work
   but nothing on jobs that run on a schedule, which every small product has
   (nightly reports, cleanups, billing runs).
2. **WHAT WE ARE DOING.** Write one card from the Kubernetes CronJob
   documentation and GitHub Actions' documentation of the schedule trigger
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/cron-recall/memory.md).
3. **WHY.** It is not known whether Claude states correctly that schedulers
   can run a job twice, skip it or delay it, which decides whether each job
   must be idempotent and monitored.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the design rules (idempotent, no overlap, alert on a missed run); if
   lower, it corrects the platform facts.
6. **CONSEQUENCE OF NOT DOING IT.** A nightly billing job that runs twice or
   not at all stays outside every card.

   **Result.** Recall 6 of 7, one detail wrong (the 100-missed-schedules
   rule); GitHub schedules now take a time zone and move runs in the
   spring-forward gap. One card; 381 in the brain.

### Card 79 · Company brain, the first sales conversations (R-073) · 2026-12-04

1. **WHERE WE ARE.** The company brain (18 cards) covers which customers to
   win first and how the product reaches people, but not how a founder runs
   the conversation that turns a prospect into a buyer.
2. **WHAT WE ARE DOING.** Write one card from The Personal MBA's sales
   chapter and Carnegie's How to Win Friends and Influence People (user's
   library), set against the 2026 forward-deployed-engineer case already in
   the sources, quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-9.md).
3. **WHY.** Technical founders pitch features; it is not known which of the
   books' specific rules Claude attributes correctly.
4. **WHAT IS AFFECTED.** company-brain (cards/channels.md, lookup.py PDF,
   company_audit.py PDF, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the conversation's order; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** "Find customers" advice stops at the
   segment and never reaches the conversation.

   **Result.** Recall 9 of 9; the card centres on the conversation's order
   (listen, value in the buyer's numbers, answer the five barriers, reverse
   the risk, find the decision maker). 19 cards in the company brain.

### Card 78 · System-design brain, changing a schema in steps: expand, migrate, contract (R-072) · 2026-12-04

1. **WHERE WE ARE.** The brain (379 cards) covers table locks during schema
   changes (hpm.blocking-schema-changes) and old and new code running at once
   (ddia.compatibility-both-ways), but not the sequence of deploys that moves
   data from one shape to another with no downtime.
2. **WHAT WE ARE DOING.** Write one card from Danilo Sato's "Parallel
   Change" (martinfowler.com bliki) and Stripe's "Online migrations at scale"
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/migrate-recall/memory.md).
3. **WHY.** AI tools write a migration that renames a column and the code
   that uses it in one change, which breaks every server still running the
   old code; it is not known which steps of the known patterns Claude omits.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, WEB, sources,
   verified.tsv, SKILL.md body); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the deploy sequence; if lower, it corrects the steps.
6. **CONSEQUENCE OF NOT DOING IT.** The brain warns about locks and version
   skew but never gives the order of operations that avoids both.

   **Result.** Recall 7 of 7; the card centres on the deploy sequence and
   adds one step recall did not list: make leftover use of the old shape
   fail loudly before removing it. 380 cards.

### Card 77 · Make each brain's "Use when" visible in the skill listing (R-071) · 2026-12-04

1. **WHERE WE ARE.** The skill listing shows about 1,535 characters of each
   description. The system-design description is 5,843 characters with its
   "Use when" clause at character 5,174; the company one is 2,158 with it at
   1,693; coding styles is 1,614. Two of three brains show no trigger
   clause where a model decides whether to open them (T-023).
2. **WHAT WE ARE DOING.** Rewrite the three descriptions to at most 1,400
   characters each, topics first and the existing "Use when" clause intact,
   and move the source lists into the body of each SKILL.md.
3. **WHY.** It is not known whether every topic and the trigger clause can fit
   in the visible length without losing a topic.
4. **WHAT IS AFFECTED.** system-design-brain, company-brain and
   coding-styles-brain SKILL.md; installed copies; README if it quotes them.
5. **CONCLUSION IF WE DO IT.** If all three fit with the clause and every
   topic, the listing carries the routing information; if a topic cannot fit,
   it is named in the body only and listed here as dropped from the listing.
6. **CONSEQUENCE OF NOT DOING IT.** Cards added for dependencies, caching,
   TLS, privacy law, AI law and app stores stay invisible to the decision to
   open the brain.

   **Result.** All three fit with every topic and the trigger clause: 1,400,
   1,309 and 1,183 characters, "Use when" at 827, 942 and 807. No topic was
   dropped from the listing; the per-source detail now lives in the body.

### Card 76 · System-design brain, app store rules that shape a mobile product (R-070) · 2026-12-04

1. **WHERE WE ARE.** The brain (378 cards) has nothing on publishing a
   mobile app, where store rules decide account deletion, payments and login
   options before any code is written.
2. **WHAT WE ARE DOING.** Write one card from Apple's App Store Review
   Guidelines and Google Play's account-deletion and payments policies
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/appstore-recall/memory.md).
3. **WHY.** Rejections for missing in-app account deletion or for selling
   digital goods outside the store's payment system cost weeks; the US rules
   on external purchase links changed in 2025; it is not known which current
   rules Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/appstore.md, WEB,
   sources, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the design consequences; if lower, it corrects the rules.
6. **CONSEQUENCE OF NOT DOING IT.** A mobile product designed with the brain
   meets the store's rules at review time.

   **Result.** Recall 4 of 6 checkable claims fully supported, 2 partly;
   missed Apple's rule (5.1.2(i)) requiring explicit permission before
   personal data goes to third-party AI. One card; 379 in the brain.

### Card 75 · Coding-styles brain, naming: descriptive or concise (R-069) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (18 cards) has no card on
   names, which carry most of what style.comments asks code to say.
2. **WHAT WE ARE DOING.** Write one card from Clean Code ch. 2 "Meaningful
   Names" and Rob Pike's "Notes on Programming in C" (1989; fetched after
   this card), quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-naming.md).
3. **WHY.** Models write long descriptive names everywhere; "shorter" and
   "clearer names" requests need a rule for when length helps; it is not
   known which rules Claude attributes to the wrong author.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/comments.md, lookup.py,
   style_audit.py, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning by scope; if lower, it corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** Naming requests get one school's answer
   presented as the only one.

   **Result.** Recall 9 of 9; the card centres on tuning by scope, where the
   two schools agree on the rule and differ on the default. 19 cards in the
   coding-styles brain.

### Card 74 · System-design brain, feature flags: kinds, lifetimes and removal (R-068) · 2026-12-04

1. **WHERE WE ARE.** The brain (377 cards) mentions feature flags only in
   passing (sre.separate-change-rates); nothing on kinds of flags, their cost
   or removing them.
2. **WHAT WE ARE DOING.** Write one card from Pete Hodgson's "Feature
   Toggles (aka Feature Flags)" (martinfowler.com) and the SEC's 2013 order
   on Knight Capital (fetched after this card), quotes checked by audit.py.
   Recall frozen first (experiments/flags-recall/memory.md).
3. **WHY.** Flags are how small teams ship unfinished work safely, and stale
   flags are a known cause of a large failure; it is not known which details
   of either Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/flags.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the lifetime and removal decisions; if lower, it corrects the details.
6. **CONSEQUENCE OF NOT DOING IT.** The brain recommends flags without the
   rule that each one must be removed.

   **Result.** Recall on Hodgson 4 of 4; on Knight 1 supported, 1 partly
   (the two sources give $440 million and $460 million), 2 unchecked because
   sec.gov refused the request. One card; 378 in the brain.

### Card 73 · Coding-styles brain, comments or self-explaining code (R-067) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain (17 cards) has no card on
   comments, although generated code tends to narrate what each line does.
2. **WHAT WE ARE DOING.** Write one card from Clean Code (ch. 4), Refactoring
   (the "Comments" smell), SICP's preface and Knuth's "Literate Programming"
   (1984), quotes checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-comments.md).
3. **WHY.** Asking a model to "add comments" or "remove comments" pulls in
   opposite directions with no rule for which comments earn their place; it is
   not known which specific rules Claude misattributes.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/core.md or a new
   cards/comments.md, lookup.py, style_audit.py, verified.tsv, SKILL.md);
   BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   tuning (which comments to keep, delete or move into names); if lower, it
   corrects the attributions.
6. **CONSEQUENCE OF NOT DOING IT.** The brain cannot answer the most common
   style request on AI-written code, "too many comments" or "too few".

   **Result.** Recall 10 of 10; the card centres on tuning (delete
   narration, keep why, literate for readers-first code). 18 cards in the
   coding-styles brain.

### Card 72 · Company brain, search as a channel when AI summaries take the click (R-066) · 2026-12-04

1. **WHERE WE ARE.** The company brain (17 cards) has distribution in
   general (company.distribution) but nothing on search, the default channel
   for a product people look for, now that answers appear above the links.
2. **WHAT WE ARE DOING.** Write one card from Pew Research Center's 2025
   browsing study, Google's own statement and Search Central documentation
   on AI features, and The Personal MBA on permission (fetched after this
   card), quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-8.md).
3. **WHY.** Founders still plan launches around search traffic; it is not
   known whether Claude states the measured drop in clicks correctly or
   knows Google disputes it.
4. **WHAT IS AFFECTED.** company-brain (cards/focus-and-money.md or a new
   cards/channels.md, lookup.py TEXT, verified.tsv, SKILL.md); BRANCHES.md;
   README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the decision (rely on search, or build an owned audience); if lower, it
   corrects the numbers.
6. **CONSEQUENCE OF NOT DOING IT.** The brain advises "one channel" without
   saying that the most common one now delivers fewer visits.

   **Result.** Recall 5 of 7 checkable claims fully supported, 2 partly; the
   Pew numbers were right (8% against 15%, 1%, 26% against 16%, 18%). The
   card sets Pew against Google's own aggregate figures and Kaufman's
   permission asset. 18 cards in the company brain.

### Card 71 · System-design brain, card-payment scope (PCI DSS) for a small product (R-065) · 2026-12-04

1. **WHERE WE ARE.** The brain (376 cards) has payment webhooks and
   idempotency (pay.*) and "send sensitive data to a specialist"
   (bsrs.hold-sensitive-data), but nothing on PCI DSS scope.
2. **WHAT WE ARE DOING.** Write one card from Stripe's integration security
   guide and the PCI Security Standards Council's 2025 notice on SAQ A
   (fetched after this card), quotes checked by audit.py. Recall frozen first
   (experiments/pci-recall/memory.md).
3. **WHY.** How card details are collected decides whether a founder fills
   in a short self-assessment or a long one; it is not known whether Claude
   knows the 2025 change on payment-page scripts.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the integration choice; if lower, it corrects the 2025 change.
6. **CONSEQUENCE OF NOT DOING IT.** A design that touches raw card numbers
   for convenience inherits the full standard without knowing it.

   **Result.** Recall 5 of 5 checkable claims supported (one not covered by
   the sources); the card centres on the integration choice: SAQ A for
   provider-hosted fields, A-EP, C-VT and D for the rest. 377 in the brain.

### Card 70 · System-design brain, password rules and passkeys (NIST SP 800-63B-4) (R-064) · 2026-12-04

1. **WHERE WE ARE.** The brain (375 cards) has password hashing and
   sessions (websec.passwords-and-sessions, from OWASP) but no rules for
   which passwords to accept, when to force changes, or syncable passkeys.
2. **WHAT WE ARE DOING.** Write one card from NIST SP 800-63B-4 (fetched
   after this card), quotes checked by audit.py. Recall frozen first
   (experiments/nist-recall/memory.md).
3. **WHY.** AI-generated sign-up forms still enforce composition rules and
   expiry that the standard now forbids; it is not known which revision-4
   numbers Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   the sign-up and reset flows; if lower, it corrects the numbers.
6. **CONSEQUENCE OF NOT DOING IT.** Designs keep password rules that make
   accounts weaker and users angrier.

   **Result.** Recall 8 of 9 supported, 1 partly (89%, just under the line);
   the numbers were right (15 and 8 characters, at least 64 allowed, no
   composition rules or expiry, blocklist, paste). One card; 376 in the brain.

### Card 69 · System-design brain, EU AI Act transparency duties for AI products (R-063) · 2026-12-04

1. **WHERE WE ARE.** The brain (374 cards) has many cards on building with
   language models but none on the legal duty to tell users they are dealing
   with an AI or to mark generated content.
2. **WHAT WE ARE DOING.** Write one card from the AI Act's Article 50, its
   application dates and penalties, and the European Commission's AI Act
   pages (fetched after this card), quotes checked by audit.py. Recall frozen
   first (experiments/aiact-recall/memory.md).
3. **WHY.** Article 50 applies from August 2026 to chatbots and generators
   offered in the EU, and later amendments were proposed; it is not known
   which dates or duties Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/privacy.md or a new
   cards/aiact.md, WEB, sources, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres on
   product features (disclosure, marking); if lower, it corrects the duties.
6. **CONSEQUENCE OF NOT DOING IT.** An AI product designed with the brain
   ships to EU users without disclosure or output marking.

   **Result.** Recall 7 of 9 supported, 2 partly (under 90%): the AI Omnibus
   is law since 27 July 2026, high-risk dates moved to December 2027 and
   August 2028, and generators already on the market had until 2 December
   2026 to mark outputs (Art. 111(4)). One card; 375 in the brain.

### Card 68 · System-design brain, GDPR duties for a small product: breach clock, processors, requests (R-062) · 2026-12-04

1. **WHERE WE ARE.** The brain (372 cards) has data minimisation and
   deletion (ddia.personal-data) but none of the legal duties with deadlines
   that apply to a product with users in the EU.
2. **WHAT WE ARE DOING.** Write two cards from the text of the GDPR
   (Regulation (EU) 2016/679 on EUR-Lex, fetched after this card), quotes
   checked by audit.py. Recall frozen first (experiments/gdpr-recall/memory.md).
3. **WHY.** A founder outside the EU selling to EU users is covered by the
   law and usually learns its deadlines during a breach; it is not known
   which article details Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/privacy.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the cards centre on
   what the product must be able to do (detect, record, export, delete); if
   lower, they correct the articles.
6. **CONSEQUENCE OF NOT DOING IT.** The brain designs logging, vendors and
   deletion without the deadlines that decide whether they are adequate.

   **Result.** Recall 8 of 8; two cards centred on what the product must be
   able to do, plus Article 27 (EU representative), which recall did not
   list. 374 cards in the brain.

### Card 67 · System-design brain, cloud spend: budgets alert, they do not stop (R-061) · 2026-12-04

1. **WHERE WE ARE.** The brain (371 cards) covers model-cost runaway
   (llm.unbounded-consumption) and per-customer quotas, but not what stops
   the cloud bill itself when something loops or is abused.
2. **WHAT WE ARE DOING.** Write one or two cards from Google Cloud's budget
   and disable-billing pages and AWS's Budgets pages (fetched after this
   card), quotes checked by audit.py. Recall frozen first
   (experiments/cost-recall/memory.md).
3. **WHY.** A solo founder's worst cloud week is a surprise bill; it is not
   known whether Claude states correctly that budgets alert but do not cap,
   or how late billing data arrives.
4. **WHAT IS AFFECTED.** system-design-brain (cards/cost.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md (also marks rate limiting at the edge
   as covered by existing cards); README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the card centres
   on the design choice (alert, act, or cap); if lower, it corrects facts.
6. **CONSEQUENCE OF NOT DOING IT.** Designs keep a budget alert as if it
   were a spending limit.

   **Result.** Recall 4 of 5 supported, 1 partly: "budgets do not cap" is
   now true only of alerts-only budgets. Google added spend cap budgets
   (one project, one eligible service, monthly, not instant) and AWS added AI
   budgets that block Bedrock requests. One card; 372 in the brain.

### Card 66 · System-design brain, TLS certificates and HTTPS-only (R-060) · 2026-12-04

1. **WHERE WE ARE.** The brain (369 cards) has no card on certificates or
   on forcing HTTPS, although certificate lifetimes are being cut in stages
   from March 2026.
2. **WHAT WE ARE DOING.** Write two cards from the CA/Browser Forum's ballot
   SC-081, Let's Encrypt's announcements, MDN's Strict-Transport-Security
   page and hstspreload.org (fetched after this card), quotes checked by
   audit.py. Recall frozen first (experiments/tls-recall/memory.md).
3. **WHY.** Expired certificates take whole products offline, and the
   schedule changed after much of Claude's training data; it is not known
   which dates Claude gets wrong.
4. **WHAT IS AFFECTED.** system-design-brain (cards/tls.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall of the dates is at least 90%, the
   cards centre on automation and monitoring; if lower, they correct dates.
6. **CONSEQUENCE OF NOT DOING IT.** A design that renews certificates by hand
   or by email reminder fails on a schedule that is now fixed in advance.

   **Result.** Recall 7 of 8 supported, 1 partly; it missed Let's Encrypt's
   64-day step (10 February 2027) and that hstspreload.org now advises
   against preloading. Two cards; 371 in the brain.

### Card 65 · System-design brain, HTTP caching: personal responses and static assets (R-059) · 2026-12-04

1. **WHERE WE ARE.** The brain (367 cards) has CDN cost and placement
   (sdi.cdn-cost, sdi.static-files-far-users) and server-side caches
   (bl-caching), but nothing on which HTTP responses a shared cache may store.
2. **WHAT WE ARE DOING.** Write two cards from RFC 9111 (HTTP Caching) and
   MDN's "HTTP caching" guide (fetched after this card), quotes checked by
   audit.py. Recall frozen first (experiments/http-recall/memory.md).
3. **WHY.** A CDN put in front of an app can serve one user's page to
   another; it is not known which of the standard's defaults Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/http.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is at least 90%, the cards centre on
   the decisions; if lower, they correct the defaults Claude gets wrong.
6. **CONSEQUENCE OF NOT DOING IT.** The brain recommends a CDN without the
   one header rule that keeps it from leaking accounts.

   **Result.** Recall 9 of 9; two cards built around the decisions, with
   Valve's 2015 Steam cache leak as the case. 369 cards in the brain.

### Card 64 · System-design brain, choosing and installing dependencies (R-058) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (364 cards) covers build
   provenance (bsrs.*) and CI action pinning, but nothing on choosing a
   package, installing exactly what was reviewed, or packages a model invents.
2. **WHAT WE ARE DOING.** Write two or three cards from Spracklen et al.'s
   package-hallucination paper (arXiv 2406.10279), Russ Cox's "Our Software
   Dependency Problem", npm's `npm ci` and pip's secure-installs pages and the
   NVD record for CVE-2024-3094 (fetched after this card), quotes checked by
   audit.py. Recall frozen first (experiments/deps-recall/memory.md).
3. **WHY.** Code written by models adds packages freely, sometimes ones that
   do not exist; it is not known which of the paper's numbers Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/deps.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall of the numbers is at least 90%,
   the cards centre on the practices; if lower, they correct the numbers.
6. **CONSEQUENCE OF NOT DOING IT.** An AI-built product's largest body of
   code, its dependencies, stays outside every brain.

   **Result.** Recall 9 of 11 fully supported, 2 partly; the paper's numbers
   were right (19.7%, 5.2%, 21.7%, 205,474, 58%). Three cards; 367 in the brain.

### Card 63 · System-design brain, web product quality: Core Web Vitals and accessibility (R-057) · 2026-12-04

1. **WHERE WE ARE.** No brain covers how a web product performs for users
   in the field or whether people with disabilities can use it.
2. **WHAT WE ARE DOING.** Write two or three cards from web.dev's Core Web
   Vitals pages and W3C's WCAG 2.2 (fetched after this card), quotes checked
   by audit.py. Recall frozen first (experiments/webq-recall/memory.md).
3. **WHY.** AI-generated front ends often ship slow, shifting layouts and
   inaccessible controls; these are measurable and, for accessibility, often
   legally required. It is not known which thresholds Claude misstates.
4. **WHAT IS AFFECTED.** system-design-brain (cards/webq.md, WEB, sources,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, the cards centre on the
   thresholds and measurement rules; if lower, the cards correct them.
6. **CONSEQUENCE OF NOT DOING IT.** The brain designs back ends well and
   says nothing about the part of the product users see.

   **Result.** Recall held on the thresholds (LCP 2.5 s, INP 200 ms, CLS 0.1
   at the 75th percentile; contrast 4.5:1 and 3:1; 24×24 px targets; 4.1.1
   removed), one date partly. Two cards; 364 cards in the brain.

### Card 62 · System-design brain, payments webhooks and email deliverability (R-056) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (359 cards) has idempotency in
   general (ddia, aip) but nothing specific to receiving payment events, and
   nothing on getting email delivered.
2. **WHAT WE ARE DOING.** Write two or three cards from Stripe's docs
   (webhooks; idempotent requests) and Google's email sender guidelines,
   quotes checked by audit.py. Process note: the sources were fetched, and
   the Stripe page keyword-scanned, before this card and its recall file
   were written; recall SW1–SW3 are marked as not clean.
3. **WHY.** Lost or doubled payment events and email landing in spam are
   early, costly failures for a small product.
4. **WHAT IS AFFECTED.** system-design-brain (cards/pay.md, WEB, sources,
   source-urls.tsv, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** Cards with the providers' own rules; recall
   reported only for the clean claims.
6. **CONSEQUENCE OF NOT DOING IT.** The brain cannot check the two
   integrations almost every product has.

   **Result.** Three cards with the providers' own rules (verify signatures on
   the raw body; dedupe by event ID and object ID; no ordering; keys reused
   per operation and compared on parameters; Gmail's SPF/DKIM/DMARC, 0.3%
   spam ceiling, one-click unsubscribe above 5,000 a day). Clean recall 4/5
   and 1 partly. 362 cards. Process lapse recorded on the card.

### Card 61 · System-design brain, requirements as specification (R-055) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (358 cards) has outside-in
   acceptance testing (goos.*) and "done done" (aad), but nothing on how to
   write acceptance criteria or split stories.
2. **WHAT WE ARE DOING.** Write two or three podeswa.* cards from The Agile
   Guide to Business Analysis and Planning (Podeswa, 2021), page-cited,
   quotes checked by audit.py. Recall frozen first (experiments/req-recall/).
3. **WHY.** When a model writes the code, the written requirement is the
   specification it follows; it is not known which of the book's specific
   techniques Claude omits unprompted.
4. **WHAT IS AFFECTED.** system-design-brain (cards/req.md, BOOKS, verified,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, cards centre on specific
   techniques and examples; if lower, on the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain cannot help turn an idea into
   a specification a model, or a tester, can check.

   **Result.** One card (acceptance criteria written first, as examples,
   agreed three ways, run as tests); the local copy lacks the splitting
   chapters, so the second card was not written. 359 cards.

### Card 60 · System-design brain, cloud account basics and rate limiting at the edge (R-054) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (357 cards) has secrets and
   CI hardening but nothing on protecting the cloud account itself or on
   rate limiting at the web server.
2. **WHAT WE ARE DOING.** Write two or three cards from Practical Cloud
   Security (Dotson, 2019; a 90-page local excerpt) and the NGINX books
   (Apress From Beginner to Pro; Corona's Practical Guide, 2015), page-cited,
   quotes checked by audit.py. Recall frozen first (infra-recall/memory-3.md).
3. **WHY.** A compromised cloud account or an unthrottled endpoint ends a
   small product faster than most design flaws; it is not known which of the
   books' specific settings Claude omits.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, BOOKS,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, the cards centre on concrete
   settings and mechanisms; if lower, on the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain secures the application but
   not the account and edge it runs behind.

   **Result.** One card (privileged-account 2FA: SMS falling out of favour,
   TOTP secrets to be forgotten or locked away, email accounts as recovery
   keys). The NGINX books did not cover rate limiting, so no card; logged as
   a branch needing a source. 358 cards.

### Card 59 · Company brain, structuring problems and three-point estimates (R-053) · 2026-12-04

1. **WHERE WE ARE.** The company brain's decide.* branch has three cards
   (estimate from the outside view, feedback and delays, circle of
   competence); none on framing a problem before solving it, or on stating an
   estimate as a range.
2. **WHAT WE ARE DOING.** Write two decide.* cards from Cracked It! (2018),
   Problem Solving 101 and The Clean Coder (2011), quotes checked by
   company_audit.py. Recall frozen first (memory-7.md, d9d10ee8…).
3. **WHY.** A founder using AI tools can jump to solutions very fast; it is
   not known which of these books' specific safeguards Claude omits.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, SKILL.md, lookup.py,
   verified.tsv); company_audit.py.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, the cards centre on less-known
   mechanisms (TOSCA, the bias risk in hypothesis-driven solving, PERT's
   sigma); if lower, on the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The judgement branch lacks the two tools
   a founder uses most often: framing and estimating.

   **Result.** Recall held on every claim checked; two cards on less-known
   mechanisms (TOSCA; hypothesis-driven solving's exposure to confirmation
   bias outside consulting firms; "try" as an implied commitment; PERT's
   spread). No 2025–2026 evidence attached to the first card, said so.
   79/79 quotes; 17 company cards.

### Card 58 · System-design brain, networking for app builders (R-052) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (354 cards) has load-balancer
   health checks but nothing on round trips, DNS caching or queueing at the
   network level.
2. **WHAT WE ARE DOING.** Write two or three kurose.* cards from Computer
   Networking: A Top-Down Approach, 7th ed., page-cited, quotes checked by
   audit.py. Recall frozen first (experiments/net-recall/memory.md, b1ef4138…).
3. **WHY.** Latency from round trips and stale DNS during a migration are
   common surprises for a small team; it is not known which of the book's
   specific points Claude omits unprompted.
4. **WHAT IS AFFECTED.** system-design-brain (cards/net.md, BOOKS, verified,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, cards centre on the book's
   numbers; if lower, on the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain cannot explain why a page is
   slow for distant users or why a DNS change "didn't take".

   **Result.** Recall held on the 4 claims checked; three cards on the
   book's numbers (two RTTs per new connection; caches often keep DNS answers
   two days; traffic intensity at most 1). All on page; 357 cards.

### Card 57 · System-design brain, ML project hygiene (R-051) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (351 cards) evaluates LLM
   features and search ranking, but has nothing on classical ML pitfalls
   (data snooping, skewed classes, data mismatch, model decay).
2. **WHAT WE ARE DOING.** Write three geron.* cards from Hands-On Machine
   Learning, 2nd ed. (Géron, 2019), page-cited, quotes checked by audit.py.
   Recall frozen first (experiments/ml-recall/memory.md, d3dbc04e…).
3. **WHY.** A founder adding a prediction feature (churn, fraud, scoring)
   meets these traps first; it is not known which Claude omits unprompted.
4. **WHAT IS AFFECTED.** system-design-brain (cards/ml.md, BOOKS, verified,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, cards centre on the book's
   specific numbers and mechanisms; if lower, on the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain cannot catch a model that
   looks accurate in testing and fails in production.

   **Result.** Recall held on every claim checked (6), so the first branch:
   cards centre on the book's mechanisms (train-dev set to separate
   overfitting from data mismatch; the 90%-accurate never-5 classifier;
   monitoring for slow decay). Three cards, all on page; 354 cards.

### Card 56 · Infrastructure part 2: Kubernetes probes and resources; CI security (R-050) · 2026-12-04

Opened after the work began (see the process note on R-050). Question: which
Kubernetes and CI defaults does Claude omit? Result: three cards, all quotes
found (351 cards); recall supported for the six claims checked.

### Card 55 · Company brain, leading the first team (R-049) · 2026-12-04

1. **WHERE WE ARE.** The company brain (13 cards) covers whom to hire first
   but not how to lead the people once hired, or how to hand authority to
   them (or to AI agents acting for the founder).
2. **WHAT WE ARE DOING.** Write two or three company.* cards from The Five
   Dysfunctions of a Team and Turn the Ship Around!, set against measured
   2025–2026 evidence (Gallup's State of the Global Workplace 2025 if it can
   be fetched), quotes checked by company_audit.py. Recall frozen first
   (experiments/company-recall/memory-6.md, 7386456a…).
3. **WHY.** It is not known whether these books' less-known mechanisms
   (vulnerability-based trust, "I intend to") hold up against current
   measured data on managers and teams.
4. **WHAT IS AFFECTED.** company-brain (cards/team.md, SKILL.md, lookup.py,
   verified.tsv); company_audit.py; BRANCHES.md.
5. **CONCLUSION IF WE DO IT.** If the evidence fits, the cards say so; if it
   cuts against the books, the cards say where.
6. **CONSEQUENCE OF NOT DOING IT.** A founder who grows past one person has
   no card on the next decision after hiring.

   **Result.** The evidence fits and shifts the emphasis: Gallup 2025 finds
   the engagement drop concentrated in managers, the people Lencioni's model
   relies on. Marquet's "I intend to" is read onto AI-agent checkpoints
   (inferred). One recalled statistic (70% of variance) was not found and
   not used. Two cards, 74/74 quotes.

### Card 54 · System-design brain, infrastructure for a small team (R-048) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (344 cards) has no cards from
   infrastructure books: nothing on infrastructure-as-code state, container
   images, or load-balancer health checks and timeouts.
2. **WHAT WE ARE DOING.** Write four to six cards from Terraform in Action
   (Winkler, 2021), Docker Deep Dive (Poulton, 2020) and Load Balancing with
   HAProxy (Ramirez, 2016), page-cited, quotes checked by audit.py. Recall
   frozen first (experiments/infra-recall/memory.md, ceb2c894…; its Terraform
   claims were written about Brikman's book, whose local copy is unreadable,
   so they are checked against Winkler instead where the topic overlaps).
3. **WHY.** A solo founder deploying an AI-built product meets these
   defaults first (local state files, fat images with secrets in layers, load
   balancers with no timeouts); it is not known which specific warnings
   Claude omits unprompted.
4. **WHAT IS AFFECTED.** system-design-brain (cards/infra.md, BOOKS,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, cards centre on specific
   mechanisms; if lower, on the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain designs systems it cannot
   help deploy or keep running at the infrastructure level.

   **Result.** Recall could be checked for only 8 of 15 claims (6 found,
   2 partly), because the Brikman copy is unreadable; the cards centre on the
   books' mechanisms and numbers. Four cards, all on page; 348 cards.

### Card 53 · System-design brain, flow and delivery (R-047) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (339 cards) has delivery
   metrics, branch lifetime and test ownership from Accelerate and DORA, but
   nothing on flow: overproduction, stopping to fix, unplanned work, queueing
   at a busy person, or what "done" means.
2. **WHAT WE ARE DOING.** Write four to six cards (ids tps.*, phoenix.*,
   aad.*) from Toyota Production System, The Phoenix Project and The Art of
   Agile Development (1st ed., 2007), page-cited, quotes checked by audit.py.
   Recall frozen first (experiments/flow-recall/memory.md, 9571be79…).
3. **WHY.** A solo founder with AI tools can produce work far faster than
   they can integrate, test or sell it; it is not known which of these
   books' flow rules Claude omits unprompted.
4. **WHAT IS AFFECTED.** system-design-brain (cards/flow.md, BOOKS, verified,
   SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, cards centre on the books'
   specific mechanisms and numbers; if lower, they card the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain can design the system but not
   warn when the way the work is run (too much in progress, no stopping on
   defects) is the bottleneck.

   **Result.** Recall 15/16 (one well-known Ohno line is not in this book),
   so the first branch: cards centre on the books' mechanisms and numbers.
   Five cards, all on page; 344 cards.

### Card 52 · System-design brain, database depth (R-046) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain (333 cards) covers index design,
   replication and restoring from loss at the level of DDIA and BSRS, but
   nothing from engine-level books on how queries, keys and schema changes
   behave in a running database.
2. **WHAT WE ARE DOING.** Write five to seven db.* cards from High
   Performance MySQL (3rd ed.), SQL Cookbook (2nd ed.) and SQL Queries for
   Mere Mortals (3rd ed.) on measuring before optimising, composite index
   order, primary-key choice, online schema changes, deep pagination and NULL
   traps, each with a book page and failure story, quotes checked by
   audit.py. Recall frozen first (experiments/db-recall/memory.md, 417f2caa…).
3. **WHY.** These are the database decisions an AI-written backend makes by
   default (random UUID keys, OFFSET pagination, NOT IN subqueries, blocking
   ALTERs) and it is not known which of the books' specific warnings Claude
   omits unprompted.
4. **WHAT IS AFFECTED.** system-design-brain (cards/db.md, lookup.py BOOKS,
   verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall ≥ 90%, the cards centre on the
   books' numbers and less-known rules; if lower, they card the basics.
6. **CONSEQUENCE OF NOT DOING IT.** The brain designs data models but cannot
   warn about the defaults that make them slow or unsafe to change in
   production.

   **Result.** Recall 11/12 checked (1 partly; 4 unchecked), so the first
   branch: cards centre on the books' numbers and less-known rules. Six
   cards, all on page; 339 cards in the brain.

### Card 51 · System-design brain, web-app security checklist (R-045) · 2026-12-04

1. **WHERE WE ARE.** The system-design brain's security cards come from
   BSRS, multi-tenant SaaS guidance and the OWASP LLM Top 10; none covers
   the everyday web checklist (authorization per request, object references,
   secrets, passwords and sessions, injection, uploads). The company brain
   records two 2025–2026 failures of exactly this kind (Moltbook, CVE-2025-48757).
2. **WHAT WE ARE DOING.** Write five to seven websec.* cards from the OWASP
   Cheat Sheet Series (ten sheets fetched 2026-12-04), each with a sourced
   failure story, every quote checked by audit.py. Recall frozen first
   (experiments/security-recall/memory.md, sha256 282ffab3…).
3. **WHY.** It is not known which of the cheat sheets' specific rules Claude
   omits unprompted; for a solo founder building with AI these are the
   checks a model does not run on their behalf (Wiz, 2026).
4. **WHAT IS AFFECTED.** system-design-brain (cards/websec.md, lookup.py WEB,
   sources/, source-urls.tsv, verified.tsv, SKILL.md); BRANCHES.md; README.
5. **CONCLUSION IF WE DO IT.** If recall is ≥ 90%, the cards centre on the
   sheets' less-known rules and on the build-or-buy point (use a provider);
   if lower, they card the basics. Either way the checklist exists.
6. **CONSEQUENCE OF NOT DOING IT.** The brain can design a multi-tenant
   system but not catch the common holes that leaked real AI-built apps.

   **Result.** Recall 20/21 (1 partly), so the first branch: the cards
   centre on the sheets' less-known rules (do not rely on defaults; secrets
   fetched by the running service; framework escape hatches) and tie them to
   the two 2025–2026 failures. Six cards, all quotes found; 333 cards.

### Card 50 · Coding-styles brain, testing branch (R-044) · 2026-12-04

1. **WHERE WE ARE.** The coding-styles brain has 13 cards, none on testing;
   the system-design brain covers testing only at the architecture level
   (outside-in slices, isolation, misbehaving dependencies).
2. **WHAT WE ARE DOING.** Write four style.* cards on code-level testing
   choices where schools differ (test first or after; mocks or real
   collaborators; changing untested code; examples or properties) from Clean
   Code ch. 9, GOOS, Working Effectively with Legacy Code, Extreme
   Programming Explained, the QuickCheck paper and Fowler's "Mocks Aren't
   Stubs", every quote checked by style_audit.py. Recall frozen first
   (experiments/coding-recall/memory-testing.md, sha256 5b722b3a…).
3. **WHY.** When an AI writes most of the code, the tests are the part of the
   specification a person still controls; it is not known which of these
   schools' less-known points Claude omits unprompted.
4. **WHAT IS AFFECTED.** coding-styles-brain (cards/testing.md, SKILL.md,
   lookup.py, verified.tsv); style_audit.py; BRANCHES.md row; README.
5. **CONCLUSION IF WE DO IT.** If recall is near-complete again (≥ 90%), the
   cards centre on disagreements and niche points; if below, they card the
   basics too. Either way the branch exists with checked quotes.
6. **CONSEQUENCE OF NOT DOING IT.** The brain advises how to write code but
   not how to pin its behaviour down, which is the main safeguard for code a
   model wrote.

   **Result.** Recall 23/24 (the 24th was flagged doubtful in advance), so
   the first branch: the cards centre on niche points and disagreements
   (classical vs mockist, examples vs properties). Four cards, 16 quotes,
   55/55 checked.

### Card 49 · Is the brain's advice better, judged blind? (E-036) · 2026-12-04

1. **WHERE WE ARE.** E-035: consulting the company brain raised card-only
   points per brief from 1.67 (plain) and 1.33 (placebo) to 3.17 of 4, with
   one answer per cell, scored by a rubric drawn from the cards and a hand
   pass by the cards' author.
2. **WHAT WE ARE DOING.** Collect a second answer per brief and condition
   (18 calls), then have a separate Claude session, blind to condition,
   score the three answers to each brief from 1 to 10 and pick the best,
   twice per brief and sample with the order reversed (24 calls).
3. **WHY.** It is not known whether the brain's extra content makes the
   advice better, or only better-sourced, nor how much one condition's
   answers vary between samples.
4. **WHAT IS AFFECTED.** experiments/company-test/ (run.py gains --sample;
   new judge.py, design-e036.md); results.md; README's sentence on E-035.
5. **CONCLUSION IF WE DO IT.** If B's mean blind score beats both A's and
   P's by at least 1.0 and B is picked best in at least 12 of 24 judgments
   (chance: 8), the brain improves the advice as judged blind. Otherwise
   "no quality advantage detected at this size", and the README says the
   brain delivers its content without a measured gain in quality.
6. **CONSEQUENCE OF NOT DOING IT.** The only evidence for the brain is a
   rubric made from its own cards, which a reviewer would call circular.

   **Result.** Second branch, and stronger than it: a blind judge scored
   the brain answers 5.71 against 8.58 (plain) and 7.38 (placebo), picked
   plain best in 23 of 24 judgments and the brain in 0, and put the brain
   below plain in 24 of 24. Delivery replicated (card-only points 3.33
   against 0.83 and 1.00). The judge's reasons: citations and case stories
   took the place of situation-specific advice. README corrected to say
   the brain delivers its content but, as now used, made answers worse.
   $2.69.

### Card 48 · Does the company brain change founder advice? (E-035) · 2026-12-04

1. **WHERE WE ARE.** The company brain has 13 cards (68 quotes verified) and
   no test of whether consulting it changes an answer. Recall checks showed
   Claude already knows the books' main claims (77 of 80 frozen claims fully
   supported, 3 partly, across four checks), so the brain can only add niche points and
   dated 2025–2026 evidence.
2. **WHAT WE ARE DOING.** Write six founder briefs with gold cards and a
   scoring rubric (classic points and brain-specific points, each a regex),
   freeze them by hash, run the free retrieval part now, and prepare the
   billed part (plain A, placebo P, brain B; one answer each per brief) for
   the user's approval.
3. **WHY.** It is not known whether the brain's niche points and recent
   cases reach the answer, or whether Claude already brings them unaided.
4. **WHAT IS AFFECTED.** experiments/company-test/ (new); README's claim
   about the company brain; T-018 if retrieval misses.
5. **CONCLUSION IF WE DO IT.** Retrieval: if a gold card is in the top 3 for
   at least 5 of 6 briefs, search is adequate for this brain; if not, T-018
   applies here too. Usefulness (after approval): if B beats both A and P by
   at least 1 brain-specific point per brief on average, with classic points
   no more than 0.5 lower than A, the brain adds something; otherwise "no
   effect detected at this size", and the cards are reference material only.
6. **CONSEQUENCE OF NOT DOING IT.** Thirteen cards whose value to an answer
   is assumed; more batches would add to an untested asset.

   **Result.** Retrieval: a gold card in the top 3 for 6 of 6 briefs.
   Answers: the brain condition carried 3.17 card-only points per brief
   against 1.17 (plain) and 1.17 (placebo) by regex, 3.17 against 1.67 and
   1.33 after a hand pass; basics level (2.67 against 2.50 by hand). So the
   first branch: the brain adds something, measured as delivery of its
   content. It named a 2025–2026 case in 6 of 6 answers, plain and placebo
   in 0 of 12, and changed one estimate verdict (plausible -> best case).
   One sample per cell; not a blind quality judgement. $1.96.

### Card 47 · Company brain, deciding under uncertainty (R-043) · 2026-12-04

1. **WHERE WE ARE.** The company brain has 10 cards (49 quotes verified) on
   what to decide; none on how to judge under uncertainty, though founders
   estimate, forecast and read feedback in every one of those decisions.
2. **WHAT WE ARE DOING.** Write two or three cards (ids prefixed decide.) from
   Thinking, Fast and Slow, Thinking in Systems and The Great Mental Models,
   each set against 2025–2026 evidence (studies preferred to success
   stories), with every quote checked by company_audit.py. Recall frozen first
   (memory-5.md, sha256 90bc9344…).
3. **WHY.** It is not known whether these books' warnings (inside-view
   estimates, delayed feedback, quick fixes that weaken the system) show up in
   measured 2025–2026 evidence on building with AI, or only in anecdotes.
4. **WHAT IS AFFECTED.** company-brain (cards/deciding.md, SKILL.md,
   lookup.py, verified.tsv); company_audit.py; BRANCHES.md row "deciding
   under uncertainty" from proposed to built; README; recall tally.
5. **CONCLUSION IF WE DO IT.** If measured studies match the books' warnings,
   the cards can say "measured, not just argued" and the brain gains its first
   cards backed by controlled evidence. If the studies contradict them (for
   example developers' estimates of AI speed-up prove accurate), the cards say
   so and the warning is narrowed.
6. **CONSEQUENCE OF NOT DOING IT.** The brain tells a founder what to decide
   but not how far to trust their own estimate of it, which is where a solo
   founder with no one to disagree with is weakest.

   **Result.** First branch: measured evidence matches the books' warnings.
   METR's trial: developers 19% slower with early-2025 AI tools while
   believing they were 20% faster (the 2026 follow-up is inconclusive by
   METR's own account). DORA 2025: throughput up, instability still up.
   Moltbook and CVE-2025-48757: building outside the circle of competence
   with no feedback until an outside review. No study contradicted a
   warning; one narrowed it (base rates for AI work age within a year).
   Recall 23/23. 68/68 quotes checked.

### Card 46 · Company brain, batch 4: what not to build, raise or bootstrap (R-042) · 2026-12-04

1. **WHERE WE ARE.** The company brain has 8 cards (35 quotes verified). Of
   eight pieces of classic advice tested, two broke against 2026 cases
   (compete-or-avoid, team size); the rest held with a changed form.
2. **WHAT WE ARE DOING.** Write two cards (company.what-not-to-build,
   company.raise-or-bootstrap) from Theory of Constraints, The 80/20
   Principle, The Personal MBA, Zero to One and The Hard Thing About Hard
   Things, each set against sourced 2025–2026 cases, with every quote checked
   by company_audit.py. Recall frozen first (memory-4.md, sha256 66250def…).
3. **WHY.** It is not known whether advice to build only what relieves the
   constraint and to avoid outside money until needed holds when AI makes
   building cheap (so founders can build everything) and seed rounds reach
   record sizes.
4. **WHAT IS AFFECTED.** company-brain (new cards file, SKILL.md, lookup.py
   sources, verified.tsv); company_audit.py; BRANCHES.md rows ("what not to
   build; buy instead" from proposed to built); README; recall tally.
5. **CONCLUSION IF WE DO IT.** If both hold, the tally becomes 2 broken of 10
   and the claim "advice about customers and focus ages slowly" strengthens.
   If either breaks, money joins competition and team size as the advice that
   AI changed, and the SKILL.md workflow should flag those three cards.
6. **CONSEQUENCE OF NOT DOING IT.** A solo founder with cheap building
   capacity has no card on what to leave out, and no card on whether to raise
   at all, which are the two decisions that cheap AI building makes easiest to
   get wrong.

   **Result.** Both held, so the first branch: 2 broken of 10, and "advice
   about customers and focus ages slowly" strengthens. What not to build:
   Goldratt's moving constraint fits cheap building; the cases add a kind the
   books do not name (products a platform absorbs: Relay, Huxe). Raise or
   bootstrap: Kaufman's hierarchy holds at both ends (Base44 bootstrapped then
   sold; Thinking Machines raised $2B for compute). Recall 16/17, 1 partly.
   49/49 quotes checked.

### Card 45 · Company brain, batch 3: pricing, pivot or persevere, first hires (R-041) · 2026-12-04

1. **WHERE WE ARE.** The company brain has 5 cards (17 quotes verified). Of the
   classic advice tested, test-demand, first-customers and distribution held;
   compete-or-avoid and team-size broke against 2026 cases.
2. **WHAT WE ARE DOING.** Write three cards (company.pricing,
   company.pivot-or-persevere, company.first-hires) from The Personal MBA,
   The Lean Startup, The Hard Thing About Hard Things and Zero to One, each set
   against sourced 2025–2026 cases, with every quote checked by
   company_audit.py. Claims written from memory are frozen first
   (experiments/company-recall/memory-3.md, sha256 3919a352…).
3. **WHY.** It is not known whether the books' advice on pricing (by value),
   pivoting (by evidence, at set intervals) and hiring (for strength, with
   equity) holds for AI companies in 2026, where pricing is moving to usage
   and outcomes and teams stay small.
4. **WHAT IS AFFECTED.** company-brain (cards/people.md new, SKILL.md,
   lookup.py sources, verified.tsv); company_audit.py; the recall tally;
   BRANCHES.md row; README count.
5. **CONCLUSION IF WE DO IT.** If the 2026 cases mostly fit, the brain's
   claim is "the classic advice moves slowly; only competition and team size
   broke". If two or more of the three break, the claim becomes "advice about
   money and people dated faster than advice about customers". Recall: if
   more than 2 of the 21 frozen claims are wrong, the brain should card more of
   the basics for these books, not only niche points.
6. **CONSEQUENCE OF NOT DOING IT.** The brain covers what to build and who
   buys it, but not what to charge, when to change course, or who to hire,
   which are the next decisions a solo founder hits.

   **Result.** 3 of 3 cards fit the classic advice with a changed form; none
   broke outright, so the first branch holds: "the classic advice moves
   slowly; only competition and team size broke". Pricing moved its unit
   (seat to usage or outcome: Fin, Cursor); pivots got cheaper in code
   (Melius); first hires shifted toward people who deploy inside customers
   (forward-deployed engineers, an interested source). Recall 21/21, so the
   cards stay on niche points. 35/35 quotes checked.

### Card 44 · One entry point across the three brains (E-034) · 2026-12-03

1. **WHERE WE ARE.** Three brains: system design (327 cards), coding styles
   (13), company (5). Each has its own lookup; nothing searches them together.
   The user's aim is a brain "like an API" callable from any part of a project.
2. **WHAT WE ARE DOING.** Build crafter/, a skill whose lookup searches every
   brain's cards at once and reports the top cards per brain, and delegates
   `show` to the owning brain; test it on three mixed questions with the
   expected cards written here first.
3. **WHY.** It is not known whether one ranked search across brains of very
   different sizes surfaces the right card from each brain, or whether the
   327-card brain drowns the small ones.
4. **WHAT IS AFFECTED.** A new skill; README; BRANCHES.md.
5. **CONCLUSION IF WE DO IT.** Expected cards (any one per brain counts):
   Q1 "solo founder building an AI app builder: validate demand, keep each
   customer's data separate, control model costs" -> company.test-demand-first;
   saas.isolation-not-auth or saas.silo-pool-bridge; llm.unbounded-consumption
   or gpu.count-tokens-not-requests.
   Q2 "make this payment retry code more functional and testable with mocks"
   -> style.errors or style.effects-at-the-edges; sre.retry-behavior or
   ddia.retry-twice.
   Q3 "find first enterprise customers for a legal AI tool and keep client data
   isolated" -> company.first-customers; saas.isolation-not-auth or
   llm.retrieval-permissions.
   - If every expected brain has an expected card in its top 5 for all three
     questions: ship it.
   - If not: rank within each brain separately (top 5 each) and retest once.
6. **CONSEQUENCE OF NOT DOING IT.** The user must know which brain to ask,
   which defeats one brain callable from anywhere.

**Result.** Second branch, and it did not recover. Ranking within each brain
was already the design. The small brains passed: the expected company and
coding cards were in the top 5 for all three questions. The system-design
brain missed its expected cards in all three before the one permitted retest
(clause-by-clause search) and in two of three after it (Q1 found
llm.unbounded-consumption; the isolation and retry cards stayed out). A
diagnostic, not a further retest, showed the cause is vocabulary and word
form: phrased as "retries" and "isolation tenants", the expected cards rank
3rd to 5th and 1st to 3rd. Shipped with the limit written into SKILL.md
(rephrase into the brain's terms, or read its index); stemming and synonyms
opened as T-018. The retest also used the test questions, so they are no
longer a clean test.



### Card 43 · Company brain, batch 2: first customers and distribution (R-040) · 2026-12-03

1. **WHERE WE ARE.** Three company cards (R-039): the 2026 cases broke the
   classic advice on competing with incumbents and on founding alone, and
   changed the form of testing demand. The user is away and asked for the
   plan to continue.
2. **WHAT WE ARE DOING.** Card two more founder decisions: which customers to
   win first (Crossing the Chasm's beachhead, Zero to One's small market) and
   how the product reaches people (Zero to One on distribution, The Lean
   Startup's engines of growth), each against sourced cases of companies
   funded in 2025–2026.
3. **WHY.** It is not known whether 2026 companies still start with one narrow
   segment and plan distribution, or go broad and rely on the product to
   spread.
4. **WHAT IS AFFECTED.** company-brain/cards; company_audit.py sources.
5. **CONCLUSION IF WE DO IT.**
   - If the cases show a narrow first segment and deliberate distribution, the
     classic advice held; card it with the cases as current examples.
   - If they show broad launches that spread by themselves, card that as a
     break, with the survivorship warning.
6. **CONSEQUENCE OF NOT DOING IT.** The company brain stops before the two
   decisions that follow a first test of demand.

**Result.** First branch fired: the classic advice held on both decisions.
Harvey followed the beachhead playbook closely (one elite segment, a trial at
Allen & Overy with 3,500 lawyers, Big Law attorneys hired into product and
sales) and raised at $11B and $15.5B in 2026. Every distribution case has one
deliberate main channel, as Thiel advises; what moved is that for tools whose
output is public, the product itself carries the channel (Lovable's co-founder:
"The growth of Lovable hinged on word of mouth"). Two cards; 17 of 17 quotes on
the five company cards checked. Abridge was dropped: its sources could not be
fetched.



### Card 42 · Company & product, batch 1: classic advice against companies funded in 2026 (R-039) · 2026-12-03

1. **WHERE WE ARE.** Two brains built (system design, coding styles); the
   method (freeze recall, card the niche, check quotes) works. The user wants a
   Company & product brain for building a company proof of concept alone, with
   case studies of companies funded in 2026, because classic startup advice may
   have moved.
2. **WHAT WE ARE DOING.** Freeze Claude's recall of five local books (The
   Lean Startup, Sprint, Zero to One, Crossing the Chasm, The Innovator's
   Dilemma); collect sourced case notes on companies that raised money in
   2026 (what they built first, how they found demand, team size, time to
   revenue); then write cards that set each book's advice against the cases,
   with checked quotes.
3. **WHY.** It is not known whether founders funded in 2026 follow the
   classic advice (small test first, narrow beachhead, avoid competition) or
   break it, and on which decisions.
4. **WHAT IS AFFECTED.** A new brain, company-brain/; BRANCHES.md; the router
   idea.
5. **CONCLUSION IF WE DO IT.**
   - If the 2026 cases break the classic advice on at least two decisions (for
     example building a complete product before testing demand, or entering a
     crowded market head on), card those as "then versus now" with both sides.
   - If they mostly fit it, say the advice has held, with the cases as current
     examples.
   Either way the cards state that funding is not evidence of success.
6. **CONSEQUENCE OF NOT DOING IT.** A solo founder gets 1991 to 2014 advice
   with no sign of where it has aged.

**Result.** First branch fired: the 2026 cases break the classic advice on two
decisions. Cursor entered a market GitHub Copilot already served and was
bought for $60B (against Zero to One's advice to avoid competition), and a
solo founder with no employees raised $30M at $250M (against Thiel's line
that building alone is even harder than in a big organisation). On testing
demand the advice held but its form moved: an open-source tool as the test
(Lovable), paid revenue within three months (YC Winter 2026: 70% applied with
zero revenue, 14 reached $1M annualised revenue). The vanity-metrics warning
applies unchanged (Polsia's disputed run rate). Three cards, 11 of 11 quotes
checked (6 book pages, 5 articles). Recall of the five books before reading:
17 of 19 claims supported, 2 partly ("competition is for losers" is not in
the book; Sprint's phrase differs), 0 invented. Skill at company-brain/.



### Card 41 · Mock-heavy pilot: sync task, plain vs placebo vs brain (E-033) · 2026-11-28

1. **WHERE WE ARE.** The sync task and the tests-as-specification measure are
   validated by dry run (E-032). The user approved a pilot: Opus 5.5, $2 cap
   per call, conditions A, P, B, 2 samples each, 18 calls, at most $36.
2. **WHAT WE ARE DOING.** Run the six trajectories and read every measure.
3. **WHY.** It is not known whether this task escapes the ceiling the pricing
   task hit: whether correctness, bugs caught by Claude's own tests, false
   alarms and broken old tests vary between runs, and what the placebo does.
4. **WHAT IS AFFECTED.** The full-run design (task mix, samples, cap); T-017.
5. **CONCLUSION IF WE DO IT.** No claim about conditions from 2 runs each.
   - If at least one test-quality or correctness measure varies across the six
     runs (not every run at 20/20 bugs caught with no false alarms and every
     held-out test passing): the task can discriminate; size the full run from
     its cost.
   - If every run is at the ceiling on every measure: this task is too easy
     too; make the changes harder before any full run.
6. **CONSEQUENCE OF NOT DOING IT.** The full run would be bought without
   knowing whether its main task can show any difference.

**Result.** First branch fired by the letter, with a caveat. Correctness and
bugs caught are at the ceiling: all 6 runs passed every held-out test at
every step, and every run's own tests caught all 20 seeded bugs. What varies
is elsewhere: tests of behaviour beyond the spec (1 to 7 per step), old tests
broken by each change, and change size (brain runs +24/-10 to +74/-34 at
step 3, wider than the gap between conditions). Total $11.19 of the $36 cap.
The user's concern about complex unit tests did not show on this task, where
fakes are passed in; library patching is the next thing to test.



### Card 40 · Mock-heavy benchmark task and the tests-as-specification measure (E-032) · 2026-11-28

1. **WHERE WE ARE.** The pricing pilot ran cleanly but hit a ceiling: every
   run passed every held-out test, and no old test broke (E-031). The user
   asked for test scenarios that need mocked services and flows.
2. **WHAT WE ARE DOING.** Write a three-step task whose tests need fakes or
   mocks of an external API, a store and a sleep function (pagination,
   retries with backoff, idempotent updates, then batching and
   de-duplication), with held-out acceptance tests, reference solutions, and
   seeded-bug versions of each reference; generalise run.py to N steps and add
   a measure that runs Claude's own tests against the reference (false
   alarms) and against each seeded bug (bugs caught). Validate by dry run.
3. **WHY.** It is not known whether a mechanical measure of test quality
   (coupling to internals, bugs caught) can be built that does not depend on
   reading the tests by hand.
4. **WHAT IS AFFECTED.** run.py; the full-run design; T-017.
5. **CONCLUSION IF WE DO IT.**
   - If every seeded bug fails the acceptance tests (so each is a real bug),
     the references pass, and the dry run reports false alarms and bugs
     caught for the reference tests: propose a mock-heavy pilot.
   - If seeded bugs slip past the acceptance tests, or the measure needs
     hand reading: fix the task before any spend.
6. **CONSEQUENCE OF NOT DOING IT.** The benchmark cannot see the weakness the
   user reports (complex unit tests), and its first task already has a
   ceiling.

**Result.** First branch fired. References pass their own and earlier
acceptance tests; all 20 seeded bugs fail at least one held-out test; the dry
run reports, per step, false alarms on the reference and bugs caught. The
stand-in mock tests caught 7/7, 5/6 and 5/7 and broke once per change (a
whole-dict comparison, an `upsert` assertion), which shows the measure
separating thorough tests from thin ones without hand reading. A flaw was
fixed before any spend: tests that fail to import against the reference
no longer count every bug as caught. Next: a billed pilot on this task.



### Card 39 · Change-cost pilot: 4 billed trajectories, plain vs brain (E-031) · 2026-11-28

1. **WHERE WE ARE.** Harness and pricing task validated by dry run (E-030);
   user approved a pilot: Opus 5.5, $2 cap per call, 8 calls, at most $16.
2. **WHAT WE ARE DOING.** Run run.py for conditions A and B, samples 1 and 2,
   on the pricing task, and read the results.
3. **WHY.** It is not known whether real runs produce code and every measure,
   whether condition B actually consults the brain, or what a trajectory
   costs, which sizes the full run.
4. **WHAT IS AFFECTED.** Whether the full run (36 trajectories) goes ahead and
   at what cap; run.py if anything breaks.
5. **CONCLUSION IF WE DO IT.** No claim about the brain is made from 4 runs.
   - If all 4 trajectories finish with every measure, and both B runs name
     the cards they used: write the other three tasks and propose the full run
     with a cost estimate from the pilot.
   - If any run fails (no files, budget cut-off, denied tools) or B ignores
     the brain: fix the harness or the prompt before any further spend.
6. **CONSEQUENCE OF NOT DOING IT.** The full run would be sized and debugged
   blind, at 9 times the pilot's spend.

**Result.** First branch fired: all 4 trajectories finished with every
measure, and both brain runs named the cards they used (types vs operations,
parse at the boundary, duplication or abstraction, build for now, errors,
data or objects). Total cost $3.50 ($0.66 and $0.72 plain, $0.89 and $1.23
with the brain). No claim from 4 runs, but three observations shape the full
run: every run passed every held-out test for both specs, and change sizes
overlap (plain +46/-5 and +58/-8, brain +46/-8 and +41/-11), so this task
has a ceiling; no run's old tests broke, so the brittleness measure was not
exercised; the brain runs parsed orders into typed records first (the
parse-at-the-boundary card) and wrote fewer tests (19 and 21 against 31 and
27). Next: harder tasks with a sequence of changes before the full run.



### Card 38 · Change-cost benchmark: design and harness, no billed runs (E-030) · 2026-11-28

1. **WHERE WE ARE.** 13 coding-styles cards, 39 quotes checked; recall tests
   show Claude already knows the headlines; nothing shows the cards change the
   code Claude writes (T-014).
2. **WHAT WE ARE DOING.** Design a benchmark that measures code quality as
   the cost of the next change, and build its harness with one complete
   pilot task (two specs, held-out acceptance tests, reference solutions that
   pass them), proven end to end with a dry run that uses the reference
   solutions instead of a model.
3. **WHY.** It is not known whether a fair, cheap, mechanical measure of
   "cheaper to change" can be built for this project; without it, no claim
   about code quality can be checked.
4. **WHAT IS AFFECTED.** T-014; whether the next step is a billed pilot (needs
   the user's approval) or a redesign.
5. **CONCLUSION IF WE DO IT.**
   - If the dry run produces every metric (acceptance pass rates, change diff,
     functions modified, brittle tests) and the acceptance tests pass on the
     references and fail on a deliberately wrong solution: ask the user to
     approve a small billed pilot.
   - If any metric cannot be computed mechanically, or the tests cannot tell a
     wrong solution from a right one: fix the design before any spend.
6. **CONSEQUENCE OF NOT DOING IT.** The coding-styles brain grows without
   evidence that it changes code, which is the claim that matters.

**Result.** First branch fired. The dry run produced every measure
(acceptance pass rates, regressions, lines changed, functions modified and
added, old tests failing on new code, cost fields), and the acceptance tests
separate right from wrong: references pass, the version 1 reference fails the
version 2 tests (8 errors), a shipping mutant fails 3 tests, a banker's
rounding mutant fails exactly the rounding test. Writing the tests caught my
own error in the rounding expectation (0.04, not 0.05). A placebo condition
was added to the full-run design to separate "the cards" from "a longer,
more deliberate prompt". Next: a billed pilot, which needs the user's approval.



### Card 37 · Coding-styles brain, batch 3: the simplicity dial (R-038) · 2026-11-28

1. **WHERE WE ARE.** Ten cards; the layers, modularity and function-size
   cards push toward more structure (DRY, Open-Closed, small functions,
   stratification), and only Kent Beck's "parasitic indirection" pushes back.
2. **WHAT WE ARE DOING.** Freeze from-memory claims about five free sources
   that argue for simplicity (Hickey, "Simple Made Easy"; Metz, "The Wrong
   Abstraction"; Fowler, "Yagni"; Carmack on inlined code; tef, "Write code
   that is easy to delete, not easy to extend"), read them, and add cards or
   counter-voices where they disagree with existing cards, with checked
   quotes.
3. **WHY.** It is not known whether the simplicity writing gives specific,
   checkable conditions for when to stop abstracting, or only slogans.
4. **WHAT IS AFFECTED.** style.function-size, style.layers,
   style.modularity-glue (new counter-voices); the card count.
5. **CONCLUSION IF WE DO IT.**
   - If at least 3 sources give a concrete condition or procedure (when to
     inline, how to back out of an abstraction, which costs to count) that is
     not among the frozen claims: card them as the simplicity dial.
   - If they give only slogans: record that, and keep simplicity as
     [inferred] tune lines.
6. **CONSEQUENCE OF NOT DOING IT.** The brain leans toward more structure,
   and "simpler" has the fewest sources behind it of any direction.

**Result.** First branch fired: all five sources give a concrete condition or
procedure not among the frozen claims: Metz's diagnostic (parameters and
conditional paths through shared code mean the abstraction is wrong) and
her inline-back procedure's finding; Fowler's limit (no added complexity
now, no YAGNI objection) and its dependency on malleable code; Carmack's
comment blocks and braced scopes inside one function, and flags to keep work
in one place; tef's "easier to delete all of the code than to delete it
piecewise"; Hickey's who/what/when/where/why/how. Recall of the five essays
before reading: 15 of 15. Three new cards (duplication-or-abstraction,
simple-not-easy, build-for-now) and Carmack added to function-size; 39 of 39
quotes on 13 cards at their place.



### Card 36 · Coding-styles brain, batch 2: functional voices (R-037) · 2026-11-28

1. **WHERE WE ARE.** Six cards from SICP, Clean Code and Refactoring; all
   carry niche points. Functional programming is represented only by SICP,
   which is silent on errors, validation and where effects belong.
2. **WHAT WE ARE DOING.** Freeze from-memory claims about six free functional
   sources (Hughes 1990; Moseley & Marks 2006; King 2019; Minsky on Effective
   ML; Wlaschin on railway-oriented programming and its limits; Seemann on
   the impure-pure-impure sandwich), then read them and write cards for the
   decisions they answer (errors, validation at boundaries, where effects
   go, what makes code modular), each with tune lines and checked quotes.
3. **WHY.** It is not known whether the functional writing adds niche,
   checkable guidance on decisions the first batch left to one school, or
   only restates what recall already has.
4. **WHAT IS AFFECTED.** The card count; the checker (new sources);
   style.where-state-lives and style.types-vs-operations if the new sources
   disagree with them.
5. **CONCLUSION IF WE DO IT.** Niche = not among the claims in
   experiments/coding-recall/memory-fp.md.
   - If at least 3 of the new cards carry a verified niche point and at least
     one source qualifies its own idea (says when not to use it): card them
     and treat functional writing as a rich vein.
   - If fewer than 3: these sources are well absorbed; move to rarer ones.
6. **CONSEQUENCE OF NOT DOING IT.** "More functional" in the brain means only
   SICP's 1985 view; errors, validation and effects have no functional voice.

**Result.** First branch fired: 4 of 4 new cards carry verified niche points,
and two sources qualify their own idea (Wlaschin lists eight cases against
his railway-oriented programming; King says making an illegal state
unrepresentable is sometimes impractical). Recall of the six sources before
reading: 14 of 16 claims correct, 2 partly (applicative validation is not in
Wlaschin's "Against" article; "ports and adapters" is from a Seemann article
not fetched), 0 invented. All 29 quotes on the ten cards at their place (18
on page, 9 in section, 2 in the article). Cards: style.errors,
style.parse-at-the-boundary, style.effects-at-the-edges,
style.modularity-glue.



### Card 35 · Coding-styles brain, first batch: six decisions as tuning dials (R-036) · 2026-11-28

1. **WHERE WE ARE.** E-029: Claude's recall of SICP, Clean Code and
   Refactoring is 94% accurate at the headline level, so restating the books
   adds little. The user wants cards that let someone tune code in a direction
   (simpler, more abstract, more functional, more object-oriented, more
   architecture), carrying knowledge that rarely surfaces in coding models.
2. **WHAT WE ARE DOING.** Write six cards (types vs operations, where state
   lives, data vs objects, layers of abstraction, function size, recursion
   vs loops) in a new format: what each school recommends, how to tune in
   each direction, when each choice is right, and the niche points; every
   quote checked against its page or section.
3. **WHY.** It is not known whether the books hold specific, less-surfaced
   guidance on each decision that differs by school, or only the headlines
   recall already has.
4. **WHAT IS AFFECTED.** Whether the coding-styles brain continues with these
   books or moves to niche functional and simplicity writing; T-006.
5. **CONCLUSION IF WE DO IT.** A niche point is a specific claim, condition
   or technique from the text that is not among the 36 claims in
   experiments/coding-recall/memory.md.
   - If at least 5 of 6 cards carry a verified niche point, and at least 4 of
     6 have schools pointing in different directions: the format works; go on
     to functional sources.
   - If fewer than 4 cards carry one: these books' value is mostly headline
     level; move to niche sources first.
6. **CONSEQUENCE OF NOT DOING IT.** The coding brain stays an idea, and the
   "tune the style" use the user wants has no material.

**Result.** First branch fired: 6 of 6 cards carry verified niche points, and
6 of 6 have schools pointing in different directions. 18 quotes, all at
their cited place (6 in the cited SICP section, 12 on the cited page); the
checker rejects a right quote on a wrong page or section and an invented
quote. Examples of niche points: message passing allows only one-argument
generic operations (SICP note 48); Fowler's own exception, "polymorphism is
overkill" for a few stable cases; the Law of Demeter does not apply to plain
data structures (Clean Code p. 98); Fowler's test is semantic distance, not
length; loops are syntactic sugar under tail recursion (SICP §1.2.1); Fowler
rejects the one-exit-point rule. Skill at coding-styles-brain/, installed.



### Card 34 · Coding-styles brain: does Claude already know what the books say? (E-029) · 2026-11-28

1. **WHERE WE ARE.** T-006 open since 2026-11-27; nothing built. The user
   wants a map of how different programming schools answer the same coding
   questions, functional programming among them, to absorb into practice.
   Local: Clean Code, Refactoring, Legacy Code, Pragmatic Programmer, GOOS;
   not local: SICP and the functional canon (free online).
2. **WHAT WE ARE DOING.** Fix 12 everyday coding decisions; write from
   memory what SICP, Clean Code and Refactoring each say about them, with
   chapter or section (36 claims), and freeze that by hash before opening any
   of the three texts; then check every claim against the texts.
3. **WHY.** It is not known whether Claude's recall of these books is
   accurate enough that a brain would only restate it, or wrong or blurred
   enough that cards would correct it.
4. **WHAT IS AFFECTED.** Whether to build a full coding-styles brain or a
   small one centred on where the schools disagree; T-006.
5. **CONCLUSION IF WE DO IT.** Content-accurate = right at the stated place,
   right but elsewhere, or correctly silent.
   - 80% or more content-accurate with at most one claim wrong or invented:
     recall is good; build a small brain centred on disagreements and exact
     citations.
   - Under 60%: recall is not good enough; a full brain is justified,
     starting with SICP.
   - Between: report the number and decide with the user.
6. **CONSEQUENCE OF NOT DOING IT.** A coding brain built on the assumption
   that the model needs it, which E-004 suggests it may not.

**Result.** First branch fired: 34 of 36 claims content-accurate (94%), 0
wrong, 0 invented; 28 correct at the stated chapter or section, 6
correctly silent, 2 partly (SICP does give a naming convention, §1.1.7
note 22; Refactoring ch. 2 does weigh indirection). Recall of these three
canonical books is good, so a brain that restates them adds little. Build a
small brain centred on where the schools disagree, with exact citations.
The check also showed the three books meeting on one trade-off: adding new
types versus new operations (SICP §2.4.3 and exercise 2.76, Clean Code ch. 6,
Refactoring's Replace Conditional with Polymorphism), with different
defaults. Details in experiments/coding-recall/check.md.



### Card 33 · Search cut: top 15 or top 20, from E-024's ranks (E-025) · 2026-11-28

1. **WHERE WE ARE.** E-024: at 327 cards whole-point search found 31% of
   E-016's links (39% before the 45 new cards) and 65% of links to the new
   cards; the five displaced links all sit at rank 19.
2. **WHAT WE ARE DOING.** Recompute recall at 20 from the same queries,
   cards and gold as E-024 (no new queries), and the extra tokens per search;
   change lookup.py's cut if the rule below says so.
3. **WHY.** Exact recall at 20 for the other links is not known. Known in
   advance: the five displaced links will count at 20, so the E-016 figure
   will reach at least 39%; this card is a cost decision, not a discovery.
4. **WHAT IS AFFECTED.** lookup.py search output; SKILL.md's search line;
   tokens per search.
5. **CONCLUSION IF WE DO IT.**
   - If recall at 20 is at least 39% on E-016's links and at least 65% on
     E-024's set, at no more than about 300 extra tokens per search, switch
     to 20.
   - Otherwise keep 15.
6. **CONSEQUENCE OF NOT DOING IT.** Five or more relevant older cards per
   41 design points stay one screen below the cut.

**Result.** First branch: switched to 20. At 20, E-016's links 24/61 = 39%
(the pre-crowding level; known in advance from the five rank-19 links),
gold_new 42% (unchanged), gold_newer 71% (from 65%), E-024's set 18/26 =
69% (from 65%). Cost: about 140 characters a line, so five lines are about
175 tokens per search. lookup.py and SKILL.md changed; skill reinstalled.



### Card 32 · Search check on the 45 cards added since E-019 (E-024) · 2026-11-28

1. **WHERE WE ARE.** E-019 at 282 cards: whole-point search found 39% of
   E-016's links and 59% of links to the then-new web cards (top 15). 45
   cards added since (applied 8, genai 5, azai 7, awsai 8, ir 5, gpu 12).
2. **WHAT WE ARE DOING.** (A) Rerun E-019's frozen 41 points at 327 versus
   the same cards minus the 45 (crowding). (B) Query with design points from
   two answers written before these cards existed (the E-020 Glean answer,
   the first ChatGPT answer), parentheses and code spans removed, gold = the
   cards the E-021/E-023 deltas tied to those points (ir.* and the two
   batching cards judged now, before the run); top-15 recall, BM25 as
   shipped. Gold hashed before running.
3. **WHY.** It is not known whether search finds the new AI and GPU cards,
   or whether adding them pushed older cards out of the top 15.
4. **WHAT IS AFFECTED.** SKILL.md's search guidance and its 43%/24%
   figures; whether card questions need rewording.
5. **CONCLUSION IF WE DO IT.**
   - (B) at least 50%: the new cards are as reachable as E-019's web cards.
     Under 40%: harder to reach; list the misses and reword those cards'
     questions. Between: report.
   - (A) a drop of 5 points or more on E-016's links: crowding is real; say
     so in SKILL.md. Less: no crowding.
6. **CONSEQUENCE OF NOT DOING IT.** 45 cards may be unreachable by search
   with nobody knowing.

**Result.** Both conditions fired. (B) 17/26 = 65% of links to the new
cards in the top 15 (at least 50%: as reachable as E-019's web cards).
(A) E-016's links fell from 24/61 = 39% at the 282 subset to 19/61 = 31%
at 327: crowding, 8 points. All five lost links fell from ranks 8-12 to
19, under new AI and GPU cards, some of which may themselves bear on those
points (the old gold never judged them). gold_new held at 42%; gold_newer
went from 71% to 65%. SKILL.md search line updated. Misses in (B):
applied.hitl-and-risk (not ranked), applied.eval-from-day-one (94),
azai.gateway-costs-and-risks (54), gpu.cap-reply-length (48),
genai.pii-before-external-api (37), applied.look-at-the-data (28),
awsai.derived-data (26), genai.model-gateway (26), gpu.prompt-caching (19).



### Card 31 · How batching works: Orca and vLLM (R-034) · 2026-11-28

1. **WHERE WE ARE.** 325 cards; E-023 left one GPU gap: the cards cover the
   effects of batching (slower time between tokens, memory caps batch
   size) but not how a serving layer batches requests.
2. **WHAT WE ARE DOING.** Read Orca (OSDI 2022, request scheduling per
   step) and vLLM (SOSP 2023, GPU memory per request), and card the
   decisions a team serving its own models, or choosing a serving engine,
   makes from them, page-cited.
3. **WHY.** It is not known whether the batching papers yield decisions
   above the kernel level, or only engine internals.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's GPU "not covered" line;
   gpu.cap-reply-length and gpu.memory-per-conversation if they disagree.
5. **CONCLUSION IF WE DO IT.**
   - If they yield decisions (engine choice, reply caps, sampling several
     answers, what happens when memory runs out), card them and mark the
     gap closed.
   - If only engine internals, record that and leave batching mechanics
     out of the brain on purpose.
6. **CONSEQUENCE OF NOT DOING IT.** Teams self-hosting models get no card
   for the choice that most sets their throughput.

**Result.** First branch fired, narrowly: 2 cards, both engine choices for
teams serving their own models (skip when using a provider API). Per-step
batching (Orca: 36.9x throughput at the same latency, p. 2); memory handed
out as replies grow instead of reserved for the maximum (vLLM: only
20.4-38.2% of reserved memory was used, p. 2; 2-4x throughput, p. 1); what
happens when memory runs out (newest requests preempted first, p. 8).
Skill at 327; audit clean (324 on page, 2 run onto next, 1 by eye). The
E-023 batching gap is closed at the decision level; kernels stay out.



### Card 30 · Rerun the ChatGPT-at-scale answer against the 10 GPU cards (E-023) · 2026-11-28

1. **WHERE WE ARE.** The first ChatGPT answer (saved as agents/engineer/
   workspace/ai-rerun/chatgpt-baseline.md) used no GPU cards and listed
   "how one GPU serves many users at once" as not covered. 10 gpu.* cards
   exist now.
2. **WHAT WE ARE DOING.** Mark each of the 10 cards against the baseline
   text: skip / confirm / sharpen / new point / change, and mark the
   not-covered item closed, partly closed or open.
3. **WHY.** It is not known whether the GPU cards change what the brain says
   about a GPU-bound product, or only add detail.
4. **WHAT IS AFFECTED.** The R-032/R-033 claim that the cards bridge GPU
   facts to app decisions; SKILL.md's GPU paragraph.
5. **CONCLUSION IF WE DO IT.**
   - If at least one baseline point changes or the not-covered item closes
     (fully or partly), the GPU cards change the design.
   - If neither, they add detail only.
6. **CONSEQUENCE OF NOT DOING IT.** Ten cards' value stays asserted.

**Result.** First branch fired. 1 change, 4 sharpen, 4 new points, 1 skip.
The change: the baseline said a demand jump leaves only "limit it or
refuse it"; gpu.capacity-over-the-day shows capacity moving between serving
and deferrable work. The not-covered item is partly closed: reuse of shared
text is covered, how batching works is not. Not blind. Delta in
agents/engineer/workspace/ai-rerun/chatgpt-delta.md.



### Card 29 · App side of the bridge: provider limits, prompt caching, deferred processing, reply length (R-033) · 2026-11-28

1. **WHERE WE ARE.** 321 cards; 6 gpu.* cards give the serving side
   (latency targets, overload, tokens as the unit, state reuse, memory,
   capacity over the day). Nothing says what an application calling a model
   provider should do about token-based limits, caching, deferred
   processing or reply length.
2. **WHAT WE ARE DOING.** Read two providers' public documentation on rate
   limits, prompt caching and batch processing, and the AWS lens's
   inference cost and performance sections (already saved); card the
   decisions an application team makes, neutral words, cited by section or
   page.
3. **WHY.** It is not known whether provider documentation states design
   decisions (ordering, limits, deferral) or only API parameters.
4. **WHAT IS AFFECTED.** The card count; gpu.count-tokens-not-requests and
   gpu.conversation-state-reuse (an inferred branch there may gain or lose
   support); SKILL.md's GPU paragraph.
5. **CONCLUSION IF WE DO IT.**
   - If the docs state decisions with numbers (limit units, cache lifetime,
     price differences, deferral windows), card them; mark where the two
     providers differ.
   - If they give only API parameters, card nothing from them and rely on
     the AWS lens.
6. **CONSEQUENCE OF NOT DOING IT.** The GPU cards stop at the serving side;
   an app team still has no card for the limits it hits first.

**Result.** First branch fired. 4 cards, every quote in its cited section
or page; skill at 325; audit clean (322 on page, 2 run onto next, 1 by
eye). The docs state decisions with numbers: limits on three meters
(requests, input tokens, output tokens) with whichever fills first
binding; a ramp limit (grow at most 50% per 15 minutes above 1M input
tokens a minute); per-user limits are the application's job; prompt layout
for caching, and trimming history resets cache reuse; batch at half price
within 24 hours. The inferred "keep the opening stable" branch on
gpu.conversation-state-reuse is now stated by a provider; a new tension
recorded on gpu.memory-per-conversation (trimming saves context but resets
reuse). Providers differ on whether cached input counts toward limits.



### Card 28 · GPU side of the bridge: production serving write-ups (R-032) · 2026-11-28

1. **WHERE WE ARE.** 315 cards, 0 mention GPUs. [R-031] found two
   production write-ups that reach four bridge rows each by their search
   summaries (Mooncake for Kimi; DeepSeek's inference overview).
2. **WHAT WE ARE DOING.** Read the primary copies of those two and card
   the decisions they show for an application built on GPU serving
   (overload and admission, conversation state, the two phases of a reply,
   load over the day, shared-prompt reuse), page- or section-cited.
3. **WHY.** It is not known whether production write-ups state design
   decisions an application team can act on, or only kernel and hardware
   tuning.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's not-covered line ("how
   one GPU serves many users"); llm.unbounded-consumption, sdi.rate-limit-*,
   releaseit.behaviour-when-overloaded and genai.cache-layers if they
   disagree; [R-031]'s row marks.
5. **CONCLUSION IF WE DO IT.**
   - If they state decisions an app team makes (admission, limits, routing,
     state placement, pricing), card them in neutral words.
   - If they are mostly kernel and hardware tuning, record which rows they
     do not reach and move to the app-side card.
6. **CONSEQUENCE OF NOT DOING IT.** Designs for AI products keep treating
   the model as a uniform request/response service.

**Result.** First branch fired. 6 cards in neutral words, every quote on
its cited page or in its cited section; skill at 321; audit clean (318 on
page, 2 run onto next, 1 by eye). Scope narrowed mid-card at the user's
request: a third write-up was dropped, and the two cards that leaned on it
(conversation-state reuse, memory per conversation) were rebuilt on
Mooncake. Cards: two latency targets, overload admission (early rejection
cut rejections 4,183 -> 3,771 -> 3,589 with prediction), counting tokens
not requests (DeepSeek balances input tokens and per-conversation memory,
not request counts), conversation-state reuse, memory per conversation,
capacity over the day. Kernel, parallelism and hardware sections not carded.



### Card 27 · Enumerate free sources on designing AI applications around GPU limits (R-031) · 2026-11-28

1. **WHERE WE ARE.** 0 of 315 cards mention GPUs; none counts capacity in
   tokens. ~/code/books has no book on serving language models (AIMA 3E,
   Géron 2019, Goodfellow 2017, TensorFlow 2.0 all predate them).
2. **WHAT WE ARE DOING.** List free sources on GPU serving and on how its
   limits shape application design, check each exists and is free, and mark
   which rows of the six-row bridge table (cost in tokens; prompt vs reply
   phases; memory per conversation; batching; shared-prefix reuse; slow
   capacity) each covers.
3. **WHY.** It is not known which free sources bridge GPU facts to app
   decisions, as opposed to covering only one side.
4. **WHAT IS AFFECTED.** Which sources the next two cards read; the bridge
   table's rows.
5. **CONCLUSION IF WE DO IT.**
   - If at least two free, citable sources cover four or more rows from
     production systems, card those first.
   - If sources cover only GPU internals or only provider docs, the bridge
     cards must be built from both halves, and say so.
6. **CONSEQUENCE OF NOT DOING IT.** Sources picked from memory; the
   wrong ones get carded.

**Result.** First branch fired, tentatively: two production write-ups from
chat products reach four rows each by their search summaries (Mooncake for
Kimi: rows 2, 3, 5, 6; DeepSeek's inference overview: rows 1, 4, 5, 6).
Row marks come from search results, not from reading; several figures
(DeepSeek) were seen only through secondary coverage. List in
[R-031]. Next card: read and card the production write-ups first.



### Card 26 · Blind test: map the user's own AI design points to cards (E-022) · opened 2026-11-28 · PARKED 2026-11-28

1. **WHERE WE ARE.** 315 cards. Every design test so far (E-016, E-020,
   E-021) used design points I wrote, against cards I wrote, judged by me.
   E-020's Glean run: 19 points, 13 sharpened, 1 changed, 3 added.
2. **WHAT WE ARE DOING.** The user picks an AI system and writes 10-15 design
   points without opening the cards. I map each point with the skill
   workflow (search with the whole point, then the index), mark it confirm /
   sharpen / change / no card with the card and page, and add points from an
   index scan. The user then strikes any "sharpen" or "change" mark they think
   added nothing to their point; the user's marks are the score.
3. **WHY.** It is not known how much of the brain's measured value came from
   my writing both the points and the cards.
4. **WHAT IS AFFECTED.** The claim in SKILL.md and [E-016]/[E-020]/[E-021]
   that the cards sharpen most points; whether the next work is more sources
   or better retrieval and wording.
5. **CONCLUSION IF WE DO IT.** Thresholds set before seeing the points:
   - If at least half the user's points end sharpened or changed after the
     user's strikes, or one decision changes, the brain helps a design it did
     not write; the earlier results stand.
   - If under a third end sharpened or changed and none changes, the earlier
     numbers were inflated by my writing both sides; say so in SKILL.md and
     shift effort to how cards are found and worded.
   - Between the two: report the number without a claim.
6. **CONSEQUENCE OF NOT DOING IT.** The brain's value rests on tests where
   the same author wrote the questions, the answers and the grades.

**Parked.** Waiting on the user's design points; thresholds above stay as
written. Parked so Card 27 (GPU sources) can open. Resume by pasting points.



### Card 25 · Ranking and search-quality evaluation sources (R-030) · 2026-11-28

1. **WHERE WE ARE.** 310 cards. E-021 left ranking quality open: no card
   says how to tell whether search results come back in a better or worse
   order, and judging answers when staff may not read customer data is only
   partly covered.
2. **WHAT WE ARE DOING.** Read the evaluation chapter of Manning, Raghavan
   and Schütze, "Introduction to Information Retrieval" (free chapter PDF),
   and two free papers on measuring ranking without people reading the data
   by hand (clicks as feedback, Joachims et al.; model-written relevance
   labels, Thomas et al.); card the decisions, page-cited.
3. **WHY.** It is not known whether search-evaluation sources give design
   decisions that fit a product whose staff cannot read customer data, or
   only metric definitions.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's "still uncovered" line;
   applied.eval-from-day-one if they disagree on model judges; E-021's
   "ranking quality: still open".
5. **CONCLUSION IF WE DO IT.**
   - If they yield decisions (what to measure, where relevance labels come
     from, how clicks mislead), card them and mark ranking quality closed or
     partly closed.
   - If they give metric definitions without design choices, record that and
     keep the gap open.
6. **CONSEQUENCE OF NOT DOING IT.** AI search designs ship ranking changes
   with no card-backed way to tell better from worse.

**Result.** First branch fired. 5 cards, 5/5 quotes on the cited page; skill
at 315; audit clean (312 on page, 2 run onto next, 1 by eye). The IR book
came from the user's local copy (nlp.stanford.edu was unreachable). Ranking
quality is now covered: a test set of at least 50 needs, with tuning kept
off it (p. 152-153); judges agree only moderately, but which system wins
barely changes (p. 166); intranet search should be judged by time spent
finding information (p. 169); clicks are biased toward the top result and
are read as relative preferences, 80.8% agreement against 89.5% between
judges (Joachims, p. 6); model labels selected against searchers' own
labels beat crowd labels at Bing (+28% accuracy, 1/20 the cost; Thomas,
p. 8). Evaluation under privacy stays partly open: one inferred branch.



### Card 24 · Rerun the Glean-style design against the 28 new AI cards (E-021) · 2026-11-28

1. **WHERE WE ARE.** E-020 ran the Glean-style enterprise search design at
   282 cards: 4 confirmed, 13 sharpened, 1 changed, 3 added, and three items
   "not covered" (answer quality when staff may not read customer data,
   ranking quality, hallucination and grounding). 28 AI cards have been
   added since (applied 8, genai 5, azai 7, awsai 8).
2. **WHAT WE ARE DOING.** Check each of the 28 new cards against the E-020
   design text (saved as agents/engineer/workspace/ai-rerun/
   e020-glean-baseline.md), marking each skip / confirm / sharpen / new point
   / change, and marking each "not covered" item closed, partly closed or
   still open.
3. **WHY.** It is not known whether the AI expansion changes what the brain
   says about an AI design, or adds cards that this design does not use.
4. **WHAT IS AFFECTED.** E-020's "not covered" list; SKILL.md's not-covered
   paragraph; the [E-020] claim that the value came mostly from the
   operations and security books.
5. **CONCLUSION IF WE DO IT.**
   - If at least one "not covered" item closes or one decision changes, the
     expansion fills gaps the books left on AI designs.
   - If neither, it adds breadth this design does not use, and further
     source work should aim at what is still uncovered.
6. **CONSEQUENCE OF NOT DOING IT.** The expansion's value stays asserted
   rather than checked.

**Result.** First branch fired. Of 28 new cards: 13 new points, 9 sharpen,
3 confirm, 3 skip, 0 change. "Not covered" in E-020: hallucination and
grounding closed (applied.hallucination-guardrails); answer quality under
privacy partly closed (methods carded, the privacy conflict named on both
sides, not resolved); ranking quality still open. No decision changed. The
new points are mostly security and plumbing the E-020 answer lacked:
conversation ownership, permission-aware answer caching (an inferred
branch), private model traffic, combined access, agent run limits. Not a
blind test: I wrote the design and the cards. Delta in
agents/engineer/workspace/ai-rerun/glean-delta.md.



### Card 23 · Enterprise AI systems, part 4: AWS Well-Architected Generative AI Lens (R-029) · 2026-11-28

1. **WHERE WE ARE.** 302 cards. llm.*, applied.*, genai.* and azai.* cover
   agents, prompt injection, evals, the gateway, chargeback, conversation
   ownership and private model traffic. Still uncovered: handoff design
   beyond "escalate to a human".
2. **WHAT WE ARE DOING.** Read the AWS Well-Architected Generative AI Lens
   (PDF, saved with URL and fetch date) and card decisions not already on a
   card, cited by PDF page.
3. **WHY.** It is not known whether a pillar-by-pillar lens adds design
   decisions beyond the 33 AI cards, or mostly restates them in checklist
   form.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's uncovered line; any
   llm.*, applied.*, genai.*, azai.* card it disagrees with.
5. **CONCLUSION IF WE DO IT.**
   - If it yields decisions not on a card, card them in vendor-neutral words.
   - If it restates existing cards, record the overlap and add nothing; the
     enterprise-AI expansion then ends at 302.
6. **CONSEQUENCE OF NOT DOING IT.** The expansion stops at three sources
   with no whole-lifecycle check; gaps between them stay unknown.

**Result.** 8 cards in vendor-neutral words, 8/8 quotes on the cited page;
skill at 310; audit clean (307 on page, 2 run onto next, 1 by eye). First
branch fired. The handoff gap closed with awsai.handoff-with-context
(escalate on low confidence, pass history, context and a suggested next
step). Two cards came from risks no earlier source named: permissions on
combinations of sources (awsai.combined-access) and false facts spreading
through shared memory (awsai.memory-contamination). Two disagreements
recorded on both sides: logging content vs metadata only
(applied.look-at-the-data), and guardrails skipping "verified" retrieved
text (llm.tool-permissions). Multi-region guidance restated sre.site-loss;
load testing, prompt and model catalogs, right-sizing and agent least
privilege restated existing cards; not carded.



### Card 22 · Enterprise AI systems, part 3: Azure Architecture Center AI guidance (R-028) · 2026-11-28

1. **WHERE WE ARE.** 295 cards. genai.* covers the gateway's purpose;
   nothing covers enterprise plumbing for model traffic: private networking,
   identities instead of keys, chargeback per team, several model deployments
   behind one gateway, regional failover.
2. **WHAT WE ARE DOING.** Read Azure Architecture Center's gateway guidance
   (gateway guide, multiple-backends guide) and the baseline enterprise chat
   reference architecture, saved with URL and fetch date; card decisions not
   already on a card.
3. **WHY.** It is not known whether vendor reference architectures add
   design decisions beyond genai.model-gateway, or mostly product
   configuration.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's uncovered line;
   genai.model-gateway and bl.avoid-fallback if they disagree.
5. **CONCLUSION IF WE DO IT.**
   - If they yield vendor-neutral decisions (networking, identity, metering,
     multi-backend routing), card them in neutral words.
   - If they are mostly Azure product settings, record that and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** Enterprise AI designs stop at "use a
   gateway" without the questions security and finance teams will ask.

**Result.** 7 cards in vendor-neutral words, 7/7 quotes in the saved pages;
skill at 302; audit clean. First branch fired: gateway costs and risks (it
can be a single point of failure and sees all prompts), chargeback and
quota, conversation ownership checks (a broken object-level authorization
flaw when client IDs are trusted), chat state and recovery, agents as code
(answers T-008), agent permission boundaries, private model traffic with
per-component identities. Multiregion guidance restated sre.site-loss; not
carded.


### Card 21 · Enterprise AI systems, part 2: Chip Huyen, "Building A Generative AI Platform" (R-027) · 2026-11-28

1. **WHERE WE ARE.** 290 cards. llm.* and applied.* cover agents, prompt
   injection, evals and grounding; nothing covers the platform layer between
   applications and models (gateway, router, guardrail placement, caching
   layers, observability of model calls).
2. **WHAT WE ARE DOING.** Read Chip Huyen's "Building A Generative AI
   Platform" (huyenchip.com, 2024), saved with URL and fetch date, and card
   platform decisions not already on a card.
3. **WHY.** It is not known whether the article adds platform decisions or
   restates llm.* and applied.* cards.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's uncovered line (model
   traffic plumbing); bl.cache-modes and applied.api-or-self-host if it
   disagrees.
5. **CONCLUSION IF WE DO IT.**
   - If it yields platform decisions, card them.
   - If it restates existing cards, record the overlap and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** Designs with several AI features each
   reinvent routing, caching and guardrails per feature.

**Result.** 5 cards, 5/5 quotes in the saved source; skill at 295; audit
clean. First branch fired: gateway, router, masking before outside APIs,
guardrails vs streaming (with handoff to people), cache layers. One
disagreement recorded on both sides: Huyen's gateway falls back to
alternative models on provider failure; Amazon's bl.avoid-fallback argues
against fallback paths that only run during failures. Observability, write
actions and orchestration restate applied.*, llm.* and
microservices.trace-every-request; not carded.


### Card 20 · Enterprise AI systems, part 1: applied-llms.org (R-026) · 2026-11-28

1. **WHERE WE ARE.** 282 cards; three AI-service designs (E-020) each hit the
   same gap (evaluating model output, hallucination), and the user notes the
   brain lacks enterprise-AI system design material generally. Planned
   sources, in order: applied-llms.org (this card), Chip Huyen's "Building A
   Generative AI Platform", Azure's RAG guide and baseline chat and gateway
   architectures, AWS's Well-Architected Generative AI Lens.
2. **WHAT WE ARE DOING.** Read applied-llms.org (Yan, Bischof, Frye, Husain,
   Liu, Shankar, 2024), saved with URL and fetch date, and card the decisions
   on evaluation, hallucination, retrieval, guardrails, model versions and
   cost that no card covers.
3. **WHY.** It is not known whether practitioner write-ups give decisions a
   design brainstorm can use on evaluation and grounding, or only prompting
   advice.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's "still uncovered" line;
   llm.* cards if this source disagrees.
5. **CONCLUSION IF WE DO IT.**
   - If it yields evaluation and grounding decisions, card them and shrink
     the uncovered line.
   - If it is mostly prompt-level advice, record that and move to part 2.
6. **CONSEQUENCE OF NOT DOING IT.** Every AI design keeps the same blind
   spot, and the enterprise-AI questions rest on 7 cards.

**Result.** 8 cards, 8/8 quotes in the saved source; skill at 290; audit
clean (289 + 1 by eye). First branch fired: evaluation and grounding now
have cards (evals from day one, hallucination guardrails), plus model
pinning, retrieval baseline, daily data review, human-in-the-loop and risk,
buying generic LLM features, API vs self-hosting. SKILL.md's uncovered line
now names only human handoff and enterprise model-traffic plumbing, which
parts 2 and 3 address.


### Card 19 · The brain on three AI-service architectures (E-020) · 2026-11-28

1. **WHERE WE ARE.** 282 cards. Real use so far: one BuildOps design (22
   points: 9 confirmed, 11 sharpened, 1 changed, 1 no card; 5 added). The 36
   web-source cards (llm, saas, bl, localfirst, aip, dora) have never been
   used on a real design.
2. **WHAT WE ARE DOING.** For three AI services rising in popularity
   (enterprise AI search, cloud coding agent, ambient clinical scribe),
   ground the offering in public sources, write my own design points first,
   then run the skill workflow and record per point: confirm / sharpen /
   change / no card, plus points added from the index.
3. **WHY.** It is not known whether the brain changes AI-heavy designs, or
   only decorates them with citations.
4. **WHAT IS AFFECTED.** The coverage note in SKILL.md (what is still
   uncovered for AI systems); the case for new sources.
5. **CONCLUSION IF WE DO IT.**
   - If at least one point per design changes, or several are added, the
     brain earns its place on AI systems.
   - If points are only confirmed, the brain mostly adds citations there.
6. **CONSEQUENCE OF NOT DOING IT.** The newest cards stay untested on the
   kind of system they were added for.

Limit stated up front: I wrote the cards and have read the index many times,
so "my own points first" is contaminated; the tally overstates how much a
fresh agent would bring unaided and understates nothing.

**Result.**

| Design | Points | Confirm | Sharpen | Change | No card | Added |
|---|---|---|---|---|---|---|
| Enterprise AI search (Glean-style) | 19 | 4 | 13 | 1 | 1 | 3 |
| Cloud coding agent | 19 | 3 | 14 | 1 | 1 | 2 |
| Ambient clinical scribe | 19 | 3 | 14 | 0 | 2 | 4 |
| Total | 57 | 10 | 41 | 2 | 4 | 9 |

First branch fired for each design (a change, or several added). The two
changes came from 2017–2018 books (SRE Workbook empty-list deletion; DDIA
fencing tokens), and most additions from the SRE Workbook, BSRS and DDIA. The
new llm.* cards mostly confirmed my AI-specific points, which is weak
evidence because I wrote both. Every design hit the same gap: evaluating
model output, and hallucination or grounding. That is the next source to
look for.


### Card 18 · Search at 282 cards, and short keyword queries (E-019) · 2026-11-28

1. **WHERE WE ARE.** Card 9: with BM25 and whole-point queries, top-15
   recall of E-016's 61 links was 41% at 234 cards (48% at 132); new-card
   recall 42%. Since then 48 cards were added, 36 of them from web sources.
2. **WHAT WE ARE DOING.** Re-run card 8/9's test at 282 cards, and add a
   second query style: for each of E-016's 41 frozen points, the 3 words most
   specific to that point (highest inverse frequency across the 41 points, so
   chosen without looking at any card). Gold = E-016's 61 links, gold_new.md
   (24 links to cards added by 234), and gold_newer.md (links to the 48 cards
   added since), judged from index lines and hashed before any run.
3. **WHY.** It is not known whether growth to 282 crowds search again,
   whether agents' short queries find what whole sentences find, or whether
   the web-source cards are reachable by search at all.
4. **WHAT IS AFFECTED.** SKILL.md step 3 (how to query); lookup.py ranking.
5. **CONCLUSION IF WE DO IT.**
   - Crowding: if whole-point recall of E-016's links at 282 is 10 points or
     more below 41%, growth is crowding again; if not, it is not.
   - Query style: if 3-word recall is 10 points or more below whole-point
     recall on all gold, SKILL.md tells agents to search with the whole
     design point, not keywords; if within 10 points, either works.
   - Web cards: if fewer than half the gold_newer links reach the top 15
     with whole-point queries, their wording is hard to reach by search and
     the index scan stays the only reliable route to them.
6. **CONSEQUENCE OF NOT DOING IT.** Search guidance rests on a test run on
   a smaller brain with one query style agents do not use.

**Result.** Top-15 recall with BM25:
- Crowding: whole-point queries on E-016's 61 links: 39% at 234 (re-measured;
  card 9 had 41% before later edits to card text) and 39% at 282. No drop:
  the 48 new cards did not crowd the old ones.
- Query style, all 102 gold links at 282: whole points 43% (44/102), three
  mechanically chosen keywords 24% (24/102). A 19-point gap, past the
  10-point line: SKILL.md now tells agents to search with the whole design
  point, and lookup.py cleans queries the way the test did.
- Web-source cards: 10 of 17 gold links (59%) reach the top 15 with
  whole-point queries, above the 50% line; the misses are
  aip.long-running-operations (rank 153 for A7), llm.simplest-that-works
  (36, 174), bl.avoid-fallback (16, 76) and llm.tool-permissions (32, 79).
Limits: the three keywords were picked by a rule (rarest across the 41
points), which chose some poor words ("decision", "become", "stay"); an agent
picking keywords would likely do better than 24%. Gold for the new cards is
my judgement from index lines, hashed before the run.


### Card 17 · Google API Improvement Proposals (R-025) · 2026-11-28

1. **WHERE WE ARE.** 277 cards; API design rests on Hunter's 2017 chapters
   (error-contract, api-change-policy, consumer-access) and scattered DDIA
   cards.
2. **WHAT WE ARE DOING.** Read the AIPs on resource-oriented design,
   long-running operations, request identification, pagination, backwards
   compatibility, versioning, errors, freshness (etags) and soft delete, from
   the AIP repository; card decisions not already on a card.
3. **WHY.** It is not known whether Google's current API guidance adds
   decisions beyond Hunter's, or disagrees with them.
4. **WHAT IS AFFECTED.** The card count; microservices.* API cards if the
   AIPs disagree.
5. **CONCLUSION IF WE DO IT.**
   - If AIPs add or contradict decisions, card them and note differences.
   - If they restate Hunter, record the overlap and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** API questions rest on one 2017 book.

**Result.** 5 cards, 5/5 quotes found in the saved AIPs; skill at 282; full
audit 281 on page or in source, 1 by eye. Both kinds of outcome: new
decisions (long-running operations, etags, pagination from the first
release, soft delete, three kinds of compatibility), and restatements not
carded (errors vs microservices.error-contract, versioning vs
microservices.api-change-policy, request IDs vs ddia.retry-twice,
resource-oriented design vs microservices.split-by-nouns-and-verbs). No
outright disagreement with Hunter; Google exposes only major versions.


### Card 16 · DORA research after Accelerate (R-024) · 2026-11-28

1. **WHERE WE ARE.** 274 cards; the 11 accelerate.* cards rest on survey
   data up to 2017.
2. **WHAT WE ARE DOING.** Read the most recent DORA report available free
   from dora.dev (and, if needed, its capability pages), saved with URL and
   fetch date; card findings that change a delivery or platform decision;
   add "books differ" notes where newer data disagrees with an accelerate.*
   card.
3. **WHY.** It is not known whether DORA's later data (AI adoption, platform
   engineering, newer metrics) changes any decision the Accelerate cards
   support.
4. **WHAT IS AFFECTED.** The card count; accelerate.delivery-metrics and
   other accelerate.* cards if the later data disagrees.
5. **CONCLUSION IF WE DO IT.**
   - If the report adds or revises a decision, card it and note the change
     on the older card.
   - If it repeats Accelerate, record that and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** The delivery cards stay on 2017 data
   while teams adopt AI tools and internal platforms the data never saw.

**Result.** Used the 2024 report (the 2025 report sits behind a Google
Cloud form). 3 cards, 3/3 quotes on the cited page; skill at 277; full
audit 276 on page, 1 by eye. Both kinds of outcome: new decisions (AI
adoption needs small batches and strong tests, internal platforms run as
products and not mandatory, cloud migration only with redesign), and a
revision recorded on accelerate.delivery-metrics (five metrics; throughput
and stability starting to separate).


### Card 15 · LLM features: OWASP 2025 + Anthropic agents (R-023) · 2026-11-28

1. **WHERE WE ARE.** 267 cards. SKILL.md admits the books predate LLM
   systems (prompt injection, model output as untrusted, agents, cost abuse)
   and tells agents to improvise from timeout and trust-boundary cards.
2. **WHAT WE ARE DOING.** Read the design-relevant OWASP 2025 entries
   (prompt injection, sensitive information disclosure, improper output
   handling, excessive agency, system prompt leakage, vector and embedding
   weaknesses, unbounded consumption) and Anthropic's "Building effective
   agents" (Dec 2024). Save copies; write cards with verified quotes.
3. **WHY.** It is not known whether these give decisions a design brainstorm
   would use, or only security checklists and prompt-level advice.
4. **WHAT IS AFFECTED.** The card count; SKILL.md's "not covered by the
   books" paragraph (it should point at the new cards); bsrs.* trust-boundary
   cards if these restate them.
5. **CONCLUSION IF WE DO IT.**
   - If they yield design decisions for LLM features, card them and shrink
     the "not covered" paragraph to what is still uncovered.
   - If they are checklists without decisions, record that and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** The brain stays silent on the kind of
   feature most new products now include.

**Result.** 7 cards, 7/7 quotes found in the saved sources; skill at 274;
full audit 273 on page or in source, 1 by eye. First branch fired: the
OWASP entries carry design decisions (tool scope and permissions,
authorization outside the model, output encoding, permission-aware
retrieval, per-user cost limits), not only checklists. SKILL.md's "not
covered" paragraph now names the llm.* cards and leaves hallucination,
evaluation of non-deterministic output and human handoff as uncovered.


### Card 14 · AWS Builders' Library, selected articles (R-022) · 2026-11-27

1. **WHERE WE ARE.** 259 cards. Fallback, overload and deployment safety come
   from Release It! (2007/2018) and the SRE Workbook (2018); nothing covers
   static stability, shuffle sharding or cache failure modes.
2. **WHAT WE ARE DOING.** Read eight Builders' Library articles (avoiding
   fallback; static stability; shuffle sharding; caching challenges; queue
   backlogs; rollback safety; fairness in multi-tenant systems; constant
   work), saved with URL and fetch date, and write cards with verified quotes.
   Skip articles already covered (retries and backoff, idempotent APIs, load
   shedding, hands-off deployments).
3. **WHY.** It is not known whether Amazon's practice adds decisions, or
   disagrees with the books (fallback is the likely disagreement).
4. **WHAT IS AFFECTED.** The card count; releaseit.business-rules-when-
   dependency-down (a "books differ" note if Amazon disagrees);
   saas.noisy-neighbour (shuffle sharding, fairness).
5. **CONCLUSION IF WE DO IT.**
   - If articles yield decisions not on existing cards, or disagree with
     them, card them and record the disagreement on both sides.
   - If they restate the books, record the overlap and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** The brain's reliability material stays
   pre-2019 and one-sided where practitioners disagree.

**Result.** 8 cards, 8/8 quotes found in the saved articles; skill at 267;
full audit 266 on page or in source, 1 by eye (unchanged). Both kinds of
outcome occurred: six new decisions (static stability, shuffle sharding,
cache modes, queue backlogs, rollback safety, quota experience, constant
work) and one disagreement (fallback), now recorded on both
bl.avoid-fallback and releaseit.business-rules-when-dependency-down.
Author names are left out of the citations because the saved pages do not
show all of them in full.


### Card 13 · Local-first software (R-021) · 2026-11-27

1. **WHERE WE ARE.** 253 cards. Offline work is covered by one card,
   ddia.offline-or-multi-region-writes, plus the clock and event-time cards;
   the BuildOps technician app needed more than that.
2. **WHAT WE ARE DOING.** Read "Local-first software: You own your data, in
   spite of the cloud" (Kleppmann, Wiggins, van Hardenberg, McGranaghan,
   Onward! 2019), the PDF from the first author's site, saved with its URL and
   fetch date. Write cards in the existing format, page-cited, quotes verified
   against the saved copy.
3. **WHY.** It is not known whether the paper adds decisions about offline
   and sync design beyond the DDIA card, or only restates it.
4. **WHAT IS AFFECTED.** The card count; the saas/web source mechanics
   (one more [doc] key); ddia.offline-or-multi-region-writes if the paper
   sharpens or contradicts it.
5. **CONCLUSION IF WE DO IT.**
   - If it yields offline/sync decisions not on the DDIA card, card them and
     re-check the BuildOps sync answer.
   - If it restates DDIA, record the overlap and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** Offline-first apps, a common modern
   requirement, rest on one card from a 2017 book.

**Result.** 6 cards, 6/6 quotes on the cited page; skill at 259; full audit
258 on page, 1 by eye (unchanged). First branch fired: new decisions are
where the primary copy lives, who writes the merge, how much to invest in
conflicts (with the paper's exploratory evidence stated), history growth,
offline-by-default testing, and revoking copies already on devices. The DDIA
card is sharpened, not contradicted: it warns that last-write-wins loses data;
the paper finds field-level generic merging was enough in its prototypes.
Web PDFs are now read as plain text (two-column layout); the AWS cards still
verify.


### Card 12 · Multi-tenant SaaS: AWS and Azure tenancy guidance (R-020) · 2026-11-27

1. **WHERE WE ARE.** 246 cards, all from books. None covers tenancy models;
   the BuildOps design's first open question (one shared database or separate
   ones per contractor) could only point at bsrs.blast-radius.
2. **WHAT WE ARE DOING.** Read AWS's "SaaS Tenant Isolation Strategies" and
   "SaaS Architecture Fundamentals" whitepapers and Azure's multitenant
   architecture guide (tenancy models, noisy neighbours). Write cards in the
   existing format; cite URL, section and fetch date; keep a saved copy of
   every source and verify each quote against it.
3. **WHY.** It is not known whether these sources add tenancy decisions the
   brain lacks, or only restate blast radius and bulkheads in SaaS words.
4. **WHAT IS AFFECTED.** The card count; a new card file for web sources;
   lookup.py `page` (web sources have no printed pages); the skill
   description (it should trigger on multi-tenant SaaS questions).
5. **CONCLUSION IF WE DO IT.**
   - If they yield tenancy decisions not on existing cards, card them and
     re-answer the BuildOps open question with them.
   - If they restate bsrs.blast-radius and releaseit.protect-critical-callers,
     record the overlap and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** The most common design question in SaaS
   today has no card, and the brain's sources stop at 2020.

**Result.** 7 cards, 7/7 quotes found on the cited page (AWS PDFs) or in the
named section (Azure pages); skill at 253; full audit 252 on page, 1 by eye
(unchanged). First branch fired: new decisions are silo/pool/bridge per
resource, isolation as separate from login and roles, the control plane, one
version for all tenants, tenant lifecycle with subscription state kept apart,
and what counts as a tenant. Noisy neighbour overlaps the bulkhead and
rate-limit cards but adds per-tenant telemetry and governance. Sources are
saved in the skill's sources/ folder and `page` opens them.


### Card 11 · Do the cards cite the page their quote is on? (R-019, T-009) · 2026-11-27

1. **WHERE WE ARE.** 246 cards. verify.py accepted a quote found on the cited
   page or either neighbour, and in R-018 that hid one off-by-one cite.
2. **WHAT WE ARE DOING.** For every card, look for its evidence quote on the
   exact page `lookup.py page` would open (the same BOOKS offsets), and
   classify it: on the page; starts on the page and runs onto the next; only
   on a neighbouring page; elsewhere; not found.
3. **WHY.** It is not known how many cards send a reader to the wrong page.
4. **WHAT IS AFFECTED.** The source line of any miscited card (both card
   files); verify.py's tolerance; the skill's claim that every card is
   page-cited.
5. **CONCLUSION IF WE DO IT.**
   - If no card is off, the tolerance was harmless; still make the check
     exact so it cannot hide one later.
   - If some are off, correct each source page and make the check exact. The
     page numbers inside those cards' branches carry no quote and cannot be
     checked mechanically, so they are flagged as unverified rather than
     silently trusted.
6. **CONSEQUENCE OF NOT DOING IT.** `page` may open the wrong page for an
   unknown number of cards, and the skill tells agents to run `page` before
   relying on a card.

**Result.** 246 cards checked against the page `lookup.py page` opens. 244
quotes are on the cited page (2 of them start there and run onto the next);
1 is on the cited page but only confirmed by eye, because a pull-quote copy
interleaves with the sentence in both text extractions
(releaseit.per-visitor-server-state, p. 155); 1 was on the neighbouring page
and is fixed (ddd.rule-as-object, written in R-017: quote and one branch on
pdf p. 206, not 205). So the second branch fired, with one card. verify.py is
now exact. Limit: only the evidence quote's page is checked; the page numbers
inside branches and stories paraphrase the book and were not checked, except
on the one miscited card, where each was located by text search.


### Card 10 · The two small books: Accelerate and Advanced Microservices (R-018) · 2026-11-27

1. **WHERE WE ARE.** 234 cards; search re-ranked with BM25 (card 9).
   Accelerate gives 6 cards, all from ch. 4–5 (architecture, version control);
   Advanced Microservices gives 4, all from ch. 1.
2. **WHAT WE ARE DOING.** Read Accelerate's remaining delivery capabilities
   (Appendix A first, then the chapters behind the ones that change a
   decision) and Advanced Microservices ch. 2–9 section by section; write
   cards in the existing format and verify every quote.
3. **WHY.** It is not known whether these two books add decisions the brain
   lacks (change approval, delivery metrics, API design details, service
   discovery) or only repeat what SRE, Release It! and SDI already say.
4. **WHAT IS AFFECTED.** The card count; the accelerate.* and
   microservices.* card files; the "books differ" notes if they disagree with
   cards already in the brain.
5. **CONCLUSION IF WE DO IT.**
   - If a chapter yields decisions not already on a card, card them.
   - If it only repeats existing cards, record which ones and add nothing.
6. **CONSEQUENCE OF NOT DOING IT.** Two books stay mostly unread, and the
   brain's delivery and API-design questions rest on fewer sources.

**Result.** 12 cards, 12/12 quotes found on the cited page (Accelerate 5,
Advanced Microservices 7); skill at 246. Both branches fired. New decisions:
change approval, branch lifetime, delivery metrics, always-deployable, test
ownership; error contract, service discovery, request tracing, API change
policy, consumer access, language count, patches welcome. Repeats not carded:
Accelerate's monitoring and proactive-notification capabilities (SRE
monitoring cards), Hunter's when-to-use-which-store (ddia.data-relationships,
sdi.relational-or-not) and alerting (SRE pager cards). One disagreement
recorded: Hunter's short language list against accelerate.team-tool-choice.


### Card 9 · Does BM25 ranking undo the crowding? (E-018) · 2026-11-27

1. **WHERE WE ARE.** Card 8: search recall on E-016's links is 30% at 234
   cards (48% at 132); new-card recall is 38%.
2. **WHAT WE ARE DOING.** Re-rank with BM25 over the same substring matching
   (term count = occurrences of the query word in the card text; k1 = 1.2,
   b = 0.75, the textbook defaults; ties by id ascending) and re-run card 8's
   test unchanged: same 41 queries, same gold, both card sets. One run, no
   parameter changes after seeing the numbers.
3. **WHY.** It is not known whether the drop comes from the ranking (common
   words like "data" or "account" scoring as much as rare ones, plus the
   alphabetical tie-break) or from the cards themselves becoming harder to
   tell apart.
4. **WHAT IS AFFECTED.** lookup.py search; SKILL.md step 3; card 8's
   conclusion that growth crowds search.
5. **CONCLUSION IF WE DO IT.**
   - If BM25 beats the current ranking on both old@234 (30%) and new@234
     (38%), it replaces the ranking in lookup.py.
   - If BM25 also keeps old@234 within 10 points of its own old@132, the
     crowding was a ranking problem, not a size problem, and card growth can
     continue with search fixed.
   - If BM25 does not beat the current ranking, the ranking stays and the
     next step is cutting the index scan's cost instead (a phase filter).
6. **CONSEQUENCE OF NOT DOING IT.** Search keeps getting worse with every
   card added, and the skill leans entirely on reading all 234+ index lines.

**Result.** One run each, nothing tuned. BM25: old@132 48% (29/61), old@234
41% (25/61), new@234 42% (10/24). The current ranking: 48%, 30%, 38%. BM25
wins on both lines, so it replaced the ranking in lookup.py. Its own drop from
132 to 234 cards is 7 points, inside the 10-point line, so most of card 8's
crowding came from the ranking, not from the cards. Two limits on that: the
new-card gain is one card of 24, and search alone still finds fewer than half
the right cards, so reading the full index stays step 3 of the skill.


### Card 8 · Does lookup still find the right cards at 234? (E-018) · 2026-11-27

1. **WHERE WE ARE.** The brain grew from 132 cards (when E-016 tested it) to
   234. `search` ranks cards by how many query words appear anywhere in the
   card and breaks ties by id in reverse alphabetical order, which favours sre.*
   and sdi.*, the two groups that grew most. The `index` printout is now
   33,084 characters.
2. **WHAT WE ARE DOING.** Take E-016's 41 frozen brainstorm points. For each,
   run `search` with the point's own content words (stopwords removed, no
   hand-picked keywords), once over the 132 original cards and once over all
   234, and record the rank of every card E-016 linked to that point. Also
   record the rank of each of the 102 new cards judged relevant to the point,
   with relevance judged from the index lines before any search runs.
3. **WHY.** It is not known whether keyword search still puts the right card
   in the top 15 now that the brain is 1.8x larger, or whether the new cards
   can be reached by search at all rather than only by reading the whole index.
4. **WHAT IS AFFECTED.** SKILL.md steps 3–4 (search, index scan); the
   ranking in lookup.py; [E-017] (ship the brain as a lookup skill).
5. **CONCLUSION IF WE DO IT.**
   - If top-15 recall of E-016's cards falls by 10 points or more from 132 to
     234 cards, growth is crowding search: fix the ranking (weight rare words,
     drop the alphabetical tie-break) before adding more cards.
   - If it falls by less than 10 points, growth is not hurting search, and
     adding cards can continue.
   - Separately: if fewer than half the relevant new cards reach the top 15,
     they are reachable only through the full index scan, so that scan stays a
     required step and its cost (characters / 4 tokens) is the thing to cut.
6. **CONSEQUENCE OF NOT DOING IT.** Cards keep being added with no evidence
   that an agent using the skill will ever surface them.

**Result.** Top-15 recall of E-016's 61 card links, same 41 queries:
48% (29/61) over the 132 original cards, 30% (18/61) over all 234. An
18-point drop, past the 10-point line: growth is crowding search. New cards:
9 of 24 relevant ones (38%) reach the top 15, under the 50% line, so the full
index scan stays a required step. Also visible: search was weak before the
growth (48%), so E-016's results came from reading the index, not from search.
Limit: the queries are every content word of the point, not the 2–4 keywords
an agent would pick, and relevance of new cards is my judgement from index
lines (gold_new.md, hashed before the run).



### Card 7 · Grow the brain chapter by chapter (R-004 to R-017) · 2026-11-27

Closed with a number: 132 → 234 cards, 102 added, every evidence quote
verified on its cited page (102/102). Sources: SRE Workbook everyday-work
chapters (46), DDIA (19), SDI ch. 4–15 (18), DDD (12), BSRS (7). No
chapter was dropped for yielding only generic advice; the SRE organisation
chapters were left out by the user as outside system design ([R-012]).

### Card 6 · Brainstorm with the books attached (E-016) · 2026-11-27

Opened late: this card was written after the lookups ran, so no thresholds
were fixed in advance and the result is descriptive. The brainstorm itself
was frozen before any lookup (brainstorm/frozen.sha256).

**Closed:** 2026-11-27. Of 41 design points, 35 found a book source, 22 were
sharpened, 1 decision changed (a contradiction in my own wallet plan, caught
by DDIA p.248), and 11 points were added. It worked about as well for the
LLM assistant as for the payments wallet. See findings [E-016].

### Card 5 · T-004 would engineers use a book-sourced write-up? · opened and closed 2026-11-27

1. **WHERE WE ARE.** The ledger condition produced real ledgers with book
   sources for 9 chats (turns 1–2). The source index came from cards checked
   against the PDFs (132/132, [R-003]).
2. **WHAT WE ARE DOING.** Check every "Source:" line in those ledgers against
   the index, then put two ledgers into a one-page handout with three
   questions for 2–3 engineers.
3. **WHY.** We don't know whether the model copies sources faithfully, or
   whether engineers would act on book-sourced open questions.
4. **WHAT IS AFFECTED.** Whether the 132 cards are worth keeping as
   citations for people, now that they did not help the model ([E-004],
   [E-012]).
5. **CONCLUSION IF WE DO IT.**
   - Source accuracy is a number now: if under 90% of lines match the index,
     a ledger can't be trusted to cite, and the cards need a stricter format.
   - The engineers' verdict arrives later. If most entries they would act on
     are ones they would also open the source for, the books earn a place as
     citations. If not, the asset is the question, not the book.
6. **CONSEQUENCE OF NOT DOING IT.** The cards' only remaining use stays
   untested.

**Closed:** 2026-11-27 on its first branch. 120 of 120 cited sources match
the verified index exactly, so a ledger can be trusted to cite. 13 further
entries are project-specific questions with no book source. The engineers'
verdict waits on people. The handout is in engineer/workspace/handout/, and
T-004 is parked until answers come back. See findings [E-015].

### Card 4 · T-003 a rubric the model did not write · opened and closed 2026-11-27

1. **WHERE WE ARE.** Every rubric so far was model-written. Plain notify
   answers scored 0.81 critical recall on theirs. Xu's System Design Interview
   ch. 10 designs the same kind of system and gives its own list of points.
2. **WHAT WE ARE DOING.** Turn Xu's ch. 10 into 16 checkable points and
   fix a keyword test for each before reading answers. Then count coverage in
   the 6 test-1 notify answers by condition.
3. **WHY.** We don't know whether model-written rubrics hide points the model
   never raises.
4. **WHAT IS AFFECTED.** [E-004]'s "plain answers are already strong" claim on
   this brief, and T-003.
5. **CONCLUSION IF WE DO IT.**
   - If plain covers at least 80% of Xu's points: on this brief the
     model-written rubric did not flatter plain answers.
   - If plain covers under 65%, and the missed points are ones Xu treats as
     central: rubric source matters, and [E-004] is partly an artifact.
   - Either way it is one brief, and the rubric writer had seen this chapter,
     so it is weak evidence. The strong test is a rubric from the user.
6. **CONSEQUENCE OF NOT DOING IT.** [E-004]'s headline rests on rubrics from
   the same model, with no outside check at all.

**Closed:** 2026-11-27, no branch selected. Plain answers covered 0.75 of
Xu's 16 points, between the 0.65 and 0.80 thresholds. Every point plain
missed except horizontal scaling had already been marked down by the
model-written rubric, so Xu's list found no hidden weak spot. One brief only,
and the rubric writer had seen this chapter. See findings [E-014]. T-003 is
parked until the user writes a rubric.

### Card 3 · T-002 build-or-buy crowd-out · opened and closed 2026-11-27

1. **WHERE WE ARE.** In test 1, fleet build-or-buy credit fell 1.0 → 0.75 →
   0.5 across plain, list and cards (n=2 each). In T-001's pilot, framed first
   replies dropped build-or-buy in both conditions (0 of 8).
2. **WHAT WE ARE DOING.** Pool every build-or-buy rubric item in test 1
   (clinic R1, fleet R1, food-bank R1, drop R7, notify R6; 36 answers graded
   blind) and compare credit by condition. Then measure mechanically whether
   and where each answer first names a buy option.
3. **WHY.** We don't know whether the fleet drop is noise or a pattern across
   briefs.
4. **WHAT IS AFFECTED.** The T-002 answer. Whether any list-based asset needs
   build-or-buy as a separate, first rule (feeds T-005). The suggestive note
   in [E-004].
5. **CONCLUSION IF WE DO IT.**
   - If cue conditions score lower on at least 4 of the 5 items and the mean
     drop exceeds the sample gap: crowd-out is supported at this n, and any
     list asset must put build-or-buy first.
   - If not: the fleet drop was noise, and the build-or-buy loss is about the
     user's framing (T-001), not the list.
6. **CONSEQUENCE OF NOT DOING IT.** T-005 gets designed without knowing
   whether the list itself makes this worse.

**Closed:** 2026-11-27, second branch. Credit was lower with cues on only
2 of 5 build-or-buy items (needed at least 4). All 30 test-1 answers named a
buy option, earlier with cues (median 7–8% into the answer vs 14% plain). The
list does not crowd it out. The user's framing does (T-001: 0 of 16). See
findings [E-013].

### Card 2 · T-001 framed chat test · opened and closed 2026-11-27

1. **WHERE WE ARE.** Asked for a whole design in one reply, plain answers
   already raised 0.898 of the critical rubric items (weighted recall 0.816).
   A book-derived question list and cards added nothing beyond run-to-run
   noise (0.069). See findings [E-004].

2. **WHAT WE ARE DOING.** Run the same 6 briefs as scripted five-turn chats in
   which the user opens with their own plan and asks concrete how-to
   questions (user side written by an agent that has not seen the rubrics),
   under 2 conditions — plain, and a ledger skill that tracks design questions
   and cites the books — 3 samples each, and grade blind against the frozen
   rubrics.

3. **WHY.** We don't know whether design knowledge drops out when a chat
   follows the user's plan, which is the setting of the original complaint,
   or whether keeping a ledger of questions holds it in.

4. **WHAT IS AFFECTED.** The claim "the knowledge is there but gets buried in
   discussion", still an intuition. Whether any asset is built. What the 132
   verified cards are for: prompt material, or citations for people (T-004).
   T-002 (build-or-buy crowd-out) gets a second look on the fleet and
   food-bank chats.

5. **CONCLUSION IF WE DO IT.** Measures and noise are defined in
   `agents/shared/decisions.md` [E-005]. "Noise" is the mean gap between two
   samples of the same brief and condition, on the same measure.
   - If framed plain keeps the critical items (critical recall across the
     chat within noise of the same grader's single-shot score): the complaint
     does not reproduce with these briefs and openings. No asset; the next
     step is a real chat of the user's where it happened.
   - If framed plain drops by more than noise and the ledger recovers it
     (ledger minus plain above noise) without worse proportionality: build
     the ledger skill, with the cards as its citations.
   - If framed plain drops and the ledger does not recover it: material in
     context is not the fix; next to try is a reviewer that interrupts at
     fixed points.
   - A ledger gain that comes with worse proportionality counts against the
     ledger.

6. **CONSEQUENCE OF NOT DOING IT.** The complaint that started the project
   stays untested. We would either drop the project on a test of the wrong
   setting, or build an asset on an intuition.

**Closed:** 2026-11-27, stopped early on token cost (subagent runs cost
64–89K tokens per turn). No branch is selected: only reply 1 was graded,
inline and not independently. Pilot reading: when the user opened with their
own plan, 0 of 8 clinic and fleet first replies asked whether an existing
product would do, against 4 of 4 single-shot answers. Critical-item credit
was 0.694 framed plain and 0.644 framed with the ledger, against 0.894
single-shot (sample gap 0.054). The ledger did not bring build-or-buy back.
See findings [E-012]; next candidate is T-005.

### Card 1 · greenfield cue test · opened and closed 2026-11-27

1. **WHERE WE ARE.** Nothing measured yet. The working hypothesis from the
   2026-11-27 discussion: architecture knowledge from the books in
   `~/code/books` is already in the model, but a greenfield design brainstorm
   doesn't surface it because nothing in a product-language brief cues it.

2. **WHAT WE ARE DOING.** Run 6 product-language project briefs through a fresh
   agent under 3 nested conditions — (1) plain, (2) plus a one-page design
   question list drawn from the books, (3) plus the full question cards with
   branches and sources — 2 samples each, 1,000-word cap, and score every
   answer blind against a rubric written before any run.

3. **WHY.** We don't know whether a short list of questions recovers most of
   the gain, or whether the book-specific content in the cards adds something
   beyond the cue. That decides whether the greenfield asset is a few pages or
   a full extraction of ~20 books.

4. **WHAT IS AFFECTED.** The plan to extract 300–500 cards from ~20 books; the
   choice of first slice (greenfield vs legacy-code); the claim "the knowledge
   is there but not cued", which so far is only an intuition.

5. **CONCLUSION IF WE DO IT.**
   - If (2) ≈ (3) and both clearly beat (1) on rubric recall without losing
     proportionality: the greenfield asset is a question list plus a
     proportionality rule; cards are reference depth only.
   - If (3) clearly beats (2) and (2) beats (1): the book content carries
     weight, and the extraction is worth doing.
   - If neither beats (1), or the gain comes with worse proportionality
     (over-engineering): cueing is not the bottleneck, or it is harmful, and the
     KB plan needs rethinking before any extraction.

6. **CONSEQUENCE OF NOT DOING IT.** We would build hundreds of cards without
   knowing whether they change a single design conversation, and could not
   tell a working asset from a decorative one.

**Closed:** 2026-11-27 — third branch. Weighted rubric recall 0.816 plain,
0.824 with the question list, 0.848 with list and cards; two runs of the same
prompt differ by 0.069 on average, so neither beats plain beyond noise.
Proportionality did not get worse overall (4.67 → 4.92 → 4.83), though on the
food-bank brief the card answers leaned toward building (4.0 vs 5.0, n=2).
Cueing is not the bottleneck for single-shot design answers; the setting the
complaint was about — a discussion that follows the user's framing — was not
tested. See `agents/shared/findings.md` [E-004]. No extraction until that is
tested (threads.md T-001).
