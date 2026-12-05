# E-051 results · revised brain workflows on public questions, two judges (T-027)

_2026-12-05. Design and predictions: [design.md](design.md), frozen in 00f0825. Question selection: [selection.json](selection.json), frozen with the harness in 8511c54. Cost $15.10: answers $11.51, judgments $3.60._

Eight public questions per brain, picked by the rule in design.md: Ask HN posts asking for advice on the poster's own company or product decision (company brain), Software Engineering Stack Exchange design questions (system design), and Code Review Stack Exchange posts (coding styles), all from 2026. Each question was answered once as plain (A), placebo (P, "list decisions and trade-offs first") and brain (C, the shipped SKILL.md with its revised workflow), using each earlier experiment's prompts unchanged. Opus 5.5 and Sonnet 5.5 each judged every question twice (two orders of the three answers), blind, with each earlier experiment's judge prompt unchanged.

## Scores (mean of 16 judgments, out of 10)

| Brain | Judge | Plain A | Placebo P | Brain C | C − A | Best A / P / C | Cell holds (C − A > −0.5) |
|---|---|---|---|---|---|---|---|
| company | Opus 5.5 | 7.69 | 6.69 | 7.88 | +0.19 | 6 / 0 / 10 | yes |
| company | Sonnet 5.5 | 7.50 | 6.66 | 7.59 | +0.09 | 6 / 0 / 10 | yes |
| system design | Opus 5.5 | 8.00 | 7.44 | 7.94 | −0.06 | 7 / 0 / 9 | yes |
| system design | Sonnet 5.5 | 7.62 | 7.06 | 7.94 | +0.31 | 3 / 1 / 12 | yes |
| coding | Opus 5.5 | 8.00 | 7.19 | 8.44 | +0.44 | 3 / 2 / 11 | yes |
| coding | Sonnet 5.5 | 8.06 | 7.50 | 7.31 | −0.75 | 10 / 1 / 5 | **no** |

**Prediction 1** (five of six cells hold, or "hold beyond the author's questions"): **five of six hold**, so the frozen rule reads "hold". Averaged over the six cells the brain's answers were +0.04 against plain: level, not better. The placebo was below plain in all six cells (by 0.5 to 1.0), as in the earlier experiments.

**Prediction 2** (at least six of eight brain answers per brain cite a page or name a source from that brain): **holds**. System design 8 of 8 (sd-judge/score.py), coding 8 of 8 (code-judge/score.py), company 7 of 8 by an ad hoc list ([company_sources.py](company_sources.py), written after the answers existed; all 8 company answers ended with a sources line). Plain answers: 0, 0 and 2 of 8. No answer mentioned the brain or its cards; every match for "card" in the answers is a payment card.

**Prediction 3** (judge agreement, reported with no bar): the two judges picked the same best answer in 12 of 16 company judgments, 9 of 16 system design and 8 of 16 coding. Each judge's agreement with itself across the two orders of the same question: Opus 6, 5 and 7 of 8; Sonnet 4, 4 and 4 of 8.

## Where it failed: coding under Sonnet

Sonnet scored the coding brain's answers 7.31 against 8.06 for plain, and picked plain best 10 times against 5. Opus scored the same answers 8.44 against 8.00. Of the 9 Sonnet judgments where the brain answer scored below plain, 7 reasons mention its citations ("decorative citations", "named citations that change nothing the developer should do"), and 3 doubt that it ran or timed the code as it said. The brain sessions were allowed to run `python3`, so 5 of 8 coding brain answers say they ran or checked code (plain: 1 of 8); the judge cannot tell whether the claim is true. Plain and placebo sessions had no tools; 4 plain coding sessions tried to run code and were refused (6 refusals).

## Refused commands (E-049)

`--add-dir <brain folder>` did not stop refusals: 28 in the 24 brain answers (company 14, system design 6, coding 8). In the company brain 12 of the 14 were card look-ups written as one compound command (`cd <brain> && for id in …; do python3 lookup.py show $id; done`); the rest were variable assignments, files written to /tmp and `mkdir`. No `Bash(prefix:*)` rule matches a command that starts with `cd` and continues with a loop, so the earlier explanation (Claude Code refusing `cd` outside the working folder) was at most part of it. The sessions recovered by calling `python3` directly.

## Limits

- Eight questions per brain and one answer per condition. Per question, C − A ranged from −2.0 to +1.5, so one question can move a cell by 0.25.
- Both judges are Claude models, as is the answering model. A judge from another model family, or a person, is still untested.
- The questions were posted from January to November 2026, so some may be in the models' training data with their published answers; plain and brain answers would both benefit.
- Only the brain sessions could run code and read files. This is part of what the brain condition is in real use, but it means C differs from A in more than the cards.
- The selection rule was fixed in advance, but the screen ("asks for advice on their own decision") was applied by the card author.

## Files

- `runs/log.txt`: one line per answer (domain, id, condition, cost, turns, refusals) and per judgment.
- `runs/<domain>/judge-<model>/<id>-r<k>.json`: each verdict, with the label map.
- `runs/<domain>/{A,P,C}/`: the answers. They are kept local (gitignored) because answers to Code Review posts rework the posters' code; [answers.sha256](answers.sha256) lists their hashes.
- `sources/`: the questions as fetched (gitignored, third-party text).
