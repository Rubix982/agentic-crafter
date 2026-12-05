# E-050 · Does the coding-styles brain crowd out code answers? (T-026)

**Why.** The company and system-design brains lost to plain answers under a blind judge when their answers cited sources in the body (−2.87 and −2.46 out of 10) and tied or won when the answer was written first and only checked against the cards (E-046, E-047). The coding-styles brain's workflow asks the answer to say which school each change comes from, to name both schools where they differ, and to bring in the cards' niche points. Its only billed test measured the cost of the next change, where every condition was at the ceiling (E-030 to E-033); no judge has compared its answers with plain ones.

**Requests** (`tasks/`, `briefs.json`, written for this test by the card author, not used to build any card), each with one line of team context:
- t1-functional: make a Python invoice-summary function more functional.
- t2-review: review a TypeScript checkout module before merging.
- t3-split: how to split a Python report class that every new report touches.
- t4-test: how to test a nightly job that charges expired trials through Stripe.
- t5-ai-code: whether to merge an AI-written Go retry helper for payment calls.
- t6-simplify: simplify an over-built TypeScript notification factory when only email is sent.

**Conditions** (`run.py`), Opus 5.5, `claude -p --bare` in an empty temporary folder, at most 600 words with code, two samples per request:
- **A, plain:** the request, then "Answer as an experienced software engineer, in at most 600 words, code included."
- **P, placebo:** told to list the main design decisions in the code and the trade-offs first.
- **B, brain:** told to run the coding-styles brain's `index`, `show` the cards that bear on the code and follow its workflow, with the live SKILL.md appended to the system prompt.
- **C, revised** (stage 2 only): B's prompt word for word with `skill-c.md`: the live SKILL.md with its Workflow rewritten as in E-046 and E-047 (write the change from the code and situation first; move it in any direction the user named; then check it against the cards, using tune lines and choose-when conditions; change it only where a card changes what to do; both schools in a sentence each only where they disagree on a choice that matters here; books, authors and schools out of the body unless one is the reason for a change; one closing line of sources; never mention the brain).
- Brain sessions may run `python3`, `cd` and Read (E-049: E-047's sessions were refused `cd`); refused commands are counted.

**Judging** (`judge.py`): E-047's prompt worded for code ("a developer's request about their code"; "likely to leave them with better code"; "named authors" in place of "named companies"). Seeded order, each request-sample judged twice with the order rotated: 24 judgments per condition set.

**Stages.**
1. A, P and B, two samples (36 answers), and 24 judgments of (A, P, B).
2. Only if stage 1 gives B − A of −0.5 or worse: C, two samples (12 answers), and 24 judgments of (A, P, C), against the same saved A and P answers.

**Predictions, fixed before any call.**
1. **Crowd-out.** Over the 24 (A, P, B) judgments: B − A above −0.5 means **no crowd-out detected** and the workflow stays; −1.0 < B − A ≤ −0.5 is **a smaller loss**; B − A ≤ −1.0 means the brain **crowds out answers** as the other two did.
2. **Revision** (stage 2). Over the 24 (A, P, C) judgments: C − A above −0.5 means the gap is **closed**; the revision is **credited** if (C − A) − (B − A) is at least 1.0.
3. **Still using the cards** (stage 2). At least 10 of C's 12 answers name at least one of the brain's sources (`score.py`). Otherwise a C result cannot be credited to checking the code against the cards.

**What ships.** If stage 2 runs and predictions 2 (closed and credited) and 3 hold, the revised Workflow replaces the live one in coding-styles-brain/SKILL.md. Otherwise the SKILL.md stays and the result goes into its Limits.

**Cost.** The coding index is 7 KB, so brain answers should cost about $0.30; plain and placebo about $0.10; judgments about $0.07. Stage 1 about $8, stage 2 about $5. Caps per call: $1.00 for brain answers, $0.40 for plain and placebo, $0.30 for judgments. The run stops if the total passes $20.

**Limits.**
- The requests, the code in them, the revised workflow and this design are by the card author. T-027 asks the same question with requests and a judge the author did not choose.
- One judge model, of the answerers' family, which scores an answer next to the other two; compare scores only within a judgment set.
- The judge reads the code but does not run it; a fix that looks right and is wrong may be scored as right.
- 600 words with code is tight for a refactor; every condition has the same budget.
- Six requests, two samples.
