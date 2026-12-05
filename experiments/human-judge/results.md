# E-067 results · a person judges the round-trip designs blind (T-029)

_2026-12-06. Design frozen in 934ccb9; page builder and the hash of the label key committed in f0c292c before rating; the key's hash matched at scoring. The user's ratings are in [ratings.json](ratings.json) (labels only); the mapping is in [result.txt](result.txt)._

| Company | Round trip (R) | Plain cut (P) | Plain, told the criteria (C) | Best |
|---|---|---|---|---|
| co9 | 5 | 7 | 9 | C |
| co5 | 8 | 8 | 5 | R |

**Mixed: the round trip won 2 of 4 comparisons** (frozen band: exactly 2). For co5 the person agreed with the Claude judges (R beat C on score, and tied P, decided by the best pick); for co9 the person ranked the round trip last of three. The Claude judges had preferred R in all four comparisons (16 of 16 judgments), by +1.5 for co5 and +0.6 for co9.

**What the person said.** For co9, the preferred design was chosen "because the language is easier to read", and the round-trip design "dives right in without preparing the reader" about what the platform is. For co5, the design scored lowest (C, the one told the criteria) "starts with the hardest things first and makes the setup harder to measure". Both notes weigh readability and pacing, which the Claude judges' criteria did not name; and the second marks down the very behaviour one criterion asked for (build first what is most uncertain).

**What follows.** crafter's round-trip section and the README now say that the 8-of-8 results came from Claude judges and that a person judging blind split 2 of 4. The round trip stays shipped as a workflow, without a claim that people prefer its output.

**Limits.** One person, two companies, four comparisons; the person knew the experiment's purpose; the person read for an hour, the judges' criteria were stated on the page.
