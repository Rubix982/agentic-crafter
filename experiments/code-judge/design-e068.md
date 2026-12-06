# E-068 · Does a "keep behaviour" line close the refactoring gap? (T-028)

**Why.** In E-050 the revised coding workflow (C) came out level with plain answers overall (C − A = −0.33) but lost all four judgments on t1-functional (−2.75): asked to make a function "more functional", C's answers also changed what callers see (a new `year` argument, a NamedTuple return, Decimal money, last-wins on duplicate customer ids), while plain answers kept behaviour and flagged the bugs as separate changes. The workflow's first step asks what is wrong with the code, which pushed the fixes into the refactor. It is not known whether one line fixes this without costing the other five requests.

**The change** (`skill-d.md`): `skill-c.md` with one passage added to Workflow step 2, nothing else:

> **A refactor keeps behaviour:** keep what callers see (signature, return value, results, bugs included) unless the user asked for a change, and list each bug or risk you found after the refactor as a separate change with its fix, for the developer to take or leave.

**Condition D** (`run.py --cond D`): C's prompt word for word, with `skill-d.md` appended; same model (Opus 5.5), tools, 600-word limit, six requests and two samples. 12 answers.

**Judging** (`judge.py --conds A,P,D`): unchanged from E-050, against the same saved A and P answers; 24 judgments, written to `runs/judge-D/`.

**Predictions, fixed before any call.**
1. **The refactoring request.** On t1-functional, D − A (mean of its four judgments) is −0.5 or above, against C's −2.75: the line **closes the refactoring gap**. Below −0.5 but at least 1.0 above −2.75: **narrows it**. Otherwise: **no effect**.
2. **No cost elsewhere.** Over the other five requests (20 judgments), D − A is −0.25 or above (C's was +0.15): the line **costs nothing elsewhere**; below −0.25 it **costs elsewhere**.
3. **Overall.** Over all 24 judgments, D − A is reported against C's −0.33, with no bar of its own.
4. **Behaviour kept, by hand.** Both t1 D answers keep the signature `monthly_summary(orders, customers, month)` and its return shape (a dict keyed by customer id with name, orders, revenue), and list the month-without-year and float-money bugs as separate changes. Reported as a count out of 2, with C's two t1 answers counted the same way for comparison.

**What ships.** If 1 (closes or narrows) and 2 (costs nothing) hold, the line goes into coding-styles-brain/SKILL.md step 2, and the Limits line about refactoring is updated with the result. Otherwise SKILL.md stays and the result goes into its Limits.

**Cost.** About $2.60 for answers (cap $1.00 each) and $1.70 for judgments (cap $0.30 each). The run stops if the total passes $6.

**Limits.**
- The line, the requests and this design are by the card author, who saw E-050's t1 answers when writing the line; t1 is the request it was written for, so prediction 1 is a check that it works where aimed, not a fresh test. Prediction 2 is the part that could surprise.
- One judge model, of the answerers' family. E-067 found a person disagreeing with Claude judges on designs; no person judges here.
- Two samples per request; one request carries prediction 1, so it rests on four judgments.
- The judge reads the code but does not run it.
