# E-080 · Does a check the reader can do themselves earn the trust "I ran it" did not? (T-043)

**Why.** In E-069, answers that showed the code they ran were doubted by the Sonnet judge as often as bare claims (4 of 16 judgments each, "unverifiable 'what I ran' output"). A judge, like a reader, cannot rerun the session. It is not known whether a check the reader can do themselves (an input, the output to expect, and why) avoids that.

**Condition V** (`e080.py answers`): E-051's coding-brain condition word for word (prompt, tools, folders, 600-word cap), with `skill-v.md` appended: the coding SKILL.md as E-051 ran it (28afb6f) plus one step: "Give the reader a check they can do themselves. Include one small case the reader can work through by hand or paste and run: an input, the output to expect, and why (an assert with its value, or a short trace). Do not say that code was run, tested or timed." The same eight Code Review questions, one answer each. A pilot (the first question, cap $1.50) sets the cap for the rest at the larger of $1.00 and twice its cost.

**Judging** (`e080.py judge`): Sonnet 5.5 only (the judge that doubted), E-051's prompt and seeded orders with V in C's slot, against the saved plain and placebo answers, two orders: 16 judgments.

**Baselines** (Sonnet, from E-051 and E-069): doubting reasons 4 of 16 for C (bare claims) and 4 of 16 for S (shown runs); S credited for its checks in 5.

**Predictions, fixed before any call** (counts first, per E-079):
1. **Compliance.** 7 or more of 8 V answers contain a reader-checkable case (an input with its expected output, an assert with its value, or a trace) and none says code was run, tested or timed (read by hand).
2. **Doubt.** Sonnet reasons that doubt the V answer ran, measured or verified something, or call its claims or output unverifiable or fabricated: 1 or fewer of 16, **reader checks avoid the doubt**; 3 or more, **they do not**; 2, partly.
3. **Credit.** Reasons that credit a concrete check or worked example in the V answer: reported against S's 5, no bar.
4. **Scores.** V − A under Sonnet reported against C −0.75 and S −0.50. With 8 requests × 1 sample × 2 orders the smallest detectable difference against plain is about 1.1 (E-079), so only a change of that size is read as an effect.

**What ships.** If 1 and 2 hold, step 7 goes into the live coding-styles-brain Workflow; otherwise the result goes into its Limits.

**Cost.** About $3 (answers about $0.35 each, judgments about $0.02). Stops before a call once the total passes $5. Answers are kept local, as E-051's are.

**Limits.** Eight questions, one sample, one judge model; doubt, credit and compliance read by the card author, who knows which answer is V.
