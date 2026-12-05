# E-047 · Does the system-design brain crowd out answers? (T-022)

**Why.** Answers that followed the company brain's old workflow (cite books and cases, give both sides) were judged blind 2.4 to 2.9 points below plain answers out of 10, and a revised workflow (answer first, cards only where one changes what to do, one closing sources line) closed the gap (E-036, E-046). The system-design brain already asks for a brainstorm before the cards, but its Output section asks for sourced points cited in the body, an open-questions list with sources and a "not covered" line, and it has never been judged blind against plain answers. The user's report that it "vastly improved output quality" (2026-11-28) was not a blind comparison.

**Briefs.** The six greenfield briefs of E-001 (`experiments/greenfield-cue-test/briefs`, written 2026-11-27, copied unchanged into `briefs.json`): a physiotherapy booking app, a file-drop service, fleet tracking, a product waitlist, a food bank's volunteer system, a notification service. None was used to build a card. None involves a language model, so the brain's LLM cards are not exercised.

**Conditions** (`run.py`). Opus 5.5, `claude -p --bare` in an empty temporary folder, at most 600 words, two samples per brief:
- **A, plain:** the brief, then "Answer as an experienced software architect, in at most 600 words."
- **P, placebo:** told to list the main design decisions and the trade-offs between options first.
- **B, brain:** told to run the brain's `index`, `show` the cards that bear on the design and follow its workflow, with the live SKILL.md appended to the system prompt.
- **C, revised** (stage 2 only): B's prompt word for word with `skill-c.md` appended: the live SKILL.md with Workflow and Output rewritten as in E-046 (design from the team's situation first; keep the build-or-buy step; then check the design against the cards; change it only where a card changes what to do, in your own words; give both sides only where sources disagree on a choice that matters here; books, pages and failure stories out of the body unless one is the reason for a decision; open questions only where the user must decide; one closing line of sources; never mention the brain). The coverage notes stay, marked as being for choosing cards.

**Judging** (`judge.py`). E-036's judge prompt with only the domain words changed (a founder's question becomes a request for the design of a software system; "founder" becomes "team"; "a better decision" becomes "a better design"). Seeded order, each brief-sample judged twice with the order rotated: 24 judgments per condition set.

**Stages.**
1. A, P and B, two samples (36 answers), and 24 judgments of (A, P, B).
2. Only if stage 1 gives B − A of −0.5 or worse: C, two samples (12 answers), and 24 judgments of (A, P, C), against the same saved A and P answers.

**Predictions, fixed before any call.**
1. **Crowd-out.** Over the 24 (A, P, B) judgments: B − A above −0.5 means **no crowd-out detected**, and the current workflow stays; −1.0 < B − A ≤ −0.5 is **a smaller loss**; B − A ≤ −1.0 means the brain **crowds out answers** as the company brain did.
2. **Revision** (stage 2). Over the 24 (A, P, C) judgments: C − A above −0.5 means the gap is **closed**; the revision is **credited** if (C − A) − (B − A) is at least 1.0.
3. **Still using the cards** (stage 2). At least 10 of C's 12 answers cite a page or name one of the brain's books (`score.py`). Otherwise a C result cannot be credited to checking the design against the cards.

**What ships.** If stage 2 runs and predictions 2 (closed and credited) and 3 hold, the revised Workflow and Output replace the live ones in system-design-brain/SKILL.md. Otherwise the SKILL.md stays and the result goes into its Limits.

**Cost.** Brain answers read a 62 KB index, so about $0.50 each; plain and placebo about $0.10; judgments about $0.06. Stage 1 about $9, stage 2 about $7.50. Caps per call: $1.50 for brain answers, $0.40 for plain and placebo, $0.30 for judgments. The run stops if the total passes $25.

**Limits.**
- The briefs, the revised workflow and this design are by the card author, who wrote the revision after seeing E-036's judge reasons on a different brain.
- One judge model, of the answerers' family, which scores an answer next to the other two; compare scores only within a judgment set.
- The 600-word cap makes every condition spend the same space, which is where crowding shows; in real use there is no cap and the user reads the design over several turns.
- Two samples of six briefs; no team built anything from these designs.
