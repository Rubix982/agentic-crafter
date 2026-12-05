# E-060 · Does the round trip beat simply asking for a first release? (T-036)

**Why.** E-059 cut one company's design from 16 modules to 4 through a round trip of the three brains, but had no control: a plain session asked once to "cut this to a first release for a small team" might do as well. The user approved about $5 to find out.

**Companies.** co9 (the E-059 pilot) and one drawn from the other eight E-058 companies with `random.Random("E-060").choice` (sorted list in `rt_test.py`): co3.

**Two arms, same inputs, same output** (`rt_test.py`, Opus 5.5, `claude -p --bare` in an empty folder). Input to both: the company's E-056 analysis and its E-058 system definition (sections 1 to 9, appendix removed). Both are told a founding team of two to four engineers starts next month, and both must write the final first-release design between fixed markers, at most 1,500 words with a Mermaid diagram: what gets built, bought, done by hand and deferred (with reasons), the decisions kept grouped by the failure each prevents, and questions left to the founders.
- **R, round trip:** the three brains' SKILL.md files appended, their lookup tools allowed (one plain command per lookup); the session runs E-059's steps (F2 coding, F3 company, B1, B2, each a handoff of at most 300 words) before the final design. Cap $2.50.
- **P, plain cut:** no brains, no tools; asked for the final design directly. Cap $0.80.

**Judging** (blind). Only the text between the markers is judged, after removing card IDs and [changed]/[added] marks. Opus 5.5 and Sonnet 5.5 each judge each company twice (X/Y order swapped), given the company's E-056 analysis for context: which design is more useful to hand the founding team (builds first what is most uncertain or costly to get wrong; keeps the decisions that prevent serious money, security or legal failures; concrete enough to start from; leaves out what is not needed yet), a 1–10 score each and a pick. Cap $0.40 each. 8 judgments.

**Predictions** (frozen with this file). R − P mean score over the 8 judgments:
- at least +0.5, and R picked in at least 6 of 8: the round trip adds something beyond asking for a first release, and ships into crafter;
- between −0.5 and +0.5: the value was in asking the stage question; the workflow ships as that one question (plus the company brain's check), not six steps;
- −0.5 or lower: the round trip makes the result worse; nothing ships.

**Cost.** About $5; the run stops if E-060's total passes $6.

**Limits.** Two companies and 8 judgments; one sample per arm; Claude judges; the judge prompt states the stage, which both arms were also given.

**Correction (before any call).** The second company was typed as co3 before the draw ran; `random.Random("E-060").choice` over the sorted list gives co10, which `rt_test.py` uses. The companies are co9 and co10.

**Second correction (after the first run).** The earlier correction was also wrong: it came from drawing over an unsorted list typed by hand. `rt_test.py` draws over the sorted list, which gives co5, and co5 is what ran. The companies are co9 and co5.

**Rerun (approved by the user after the failed first run; changes fixed before any new call).** Every prompt now says to write the whole answer as text in the reply, with no files and no word counting. The plain arm and the judges run with no tools at all (`--tools ""`). The round-trip arm gets the three brains' indexes in its prompt and may call `show` at most twice per brain, with only Bash allowed for `python3` lookups. Caps: round trip $4.00, plain cut $1.50, judge $0.40; the rerun stops if its own total passes $10 (first-run files moved to `runs/rt-test/run1/`). Companies, judging and the frozen bands are unchanged.
