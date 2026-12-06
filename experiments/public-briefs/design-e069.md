# E-069 · Should a coding brain session show the code it ran? (T-030)

**Why.** In E-051 the coding brain's sessions could run `python3`, and their answers sometimes said they had run or timed code without showing it. Sonnet 5.5, judging blind, doubted those answers ("unverifiable timings", "claims it ran code it didn't") while Opus 5.5 scored the same answers above plain. It is not known whether showing what was run removes the doubt, or whether the judges then distrust the output too.

**Baseline, counted before any call** from E-051's saved coding answers and verdicts:
- Explicit run claims (the answer says, in the first person, that it ran, executed, tested, timed, measured or confirmed by running the code): 2 of 8 C answers (301067, 301774). Of those 2, 0 show both what was run and its output (301067 gives timings without the command; 301774 shows neither). Plain: 0 claims; one plain and one placebo answer say they did not run code.
- Sonnet judgments whose reason doubts that the brain answer ran, measured or confirmed something: 4 of 16 (301067 twice, 303622 twice). In 303622 the C answer made no explicit claim; Sonnet read a stated result ("your original returns 2 here") as one.

**The change** (`skill-s.md`): coding-styles-brain/SKILL.md as E-051 ran it (commit 28afb6f; the cards are unchanged since) with one Workflow step added, nothing else:

> 7. **If you ran code, show it:** the command or snippet you ran and the lines of its output that matter, in a short block. If you did not run it, do not say it was run, tested, timed or confirmed.

**Condition S** (`run.py --domain code --cond S`): E-051's brain prompt, tools and folders word for word, with `skill-s.md` appended in place of the live SKILL.md; Opus 5.5; the same eight Code Review Stack Exchange posts; one answer each. Answers kept local, as E-051's are.

**Judging** (`judge.py --domain code --third S`): E-051's prompt and seeded orders, with S in C's slot, against the saved A and P answers; Opus 5.5 and Sonnet 5.5, two orders each, 32 judgments.

**Predictions, fixed before any call.**
1. **Shown when claimed.** Every S answer with an explicit run claim shows what was run and at least one line of its output. Reported as k of n; holds if k = n. If n = 0, the line worked by stopping claims rather than by showing runs, and the result says so.
2. **Doubt removed.** At most 1 of 16 Sonnet judgments doubt that the S answer ran, measured or confirmed something (C: 4 of 16). Two or more: showing the run does not remove the doubt.
3. **No harm, judged against the noise.** Under each judge, S − A is no more than 1.0 below C − A (Opus +0.44, Sonnet −0.75). With eight questions, the standard error of the difference between two such cells is about 0.5 (E-068), so 1.0 is about two standard errors; score changes smaller than that are reported but not read as effects.

**What ships.** If 1, 2 and 3 hold, step 7 goes into the live coding-styles-brain/SKILL.md Workflow. Otherwise the result goes into its Limits.

**Cost.** About $1.90 for answers (cap $1.00 each) and $1.60 for judgments (cap $0.30 each). The run stops if the total passes $6.

**Limits.**
- The JSON log does not record which commands ran, so a shown output cannot be checked against a real run; refused commands are counted.
- Counting claims and doubts is done by hand by the card author, under the rules above.
- Eight questions, one sample; both judges are Claude models.
- The baseline came from answers the card author has read; the step was written after reading them.
