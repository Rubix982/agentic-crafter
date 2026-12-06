# E-076 · Results (run 2026-12-06)

**Run.** A pilot (S, t3, $0.03) set the per-answer cap to $0.50; then 15 more answers, one at a time, all successful. $0.74 in all. Design, profile, tasks, checker and harness were hashed in `frozen.sha256` and pushed (596c803) before any call, and checked again before writing this.

| check | A, plain (2 samples) | S, with STYLE.md (2 samples) |
|---|---|---|
| t1 parse at the boundary (a dataclass) | 2 of 2 | 2 of 2 |
| t1 expected failures as `Ok`/`Err` | 0 of 2 | 2 of 2 |
| t2 no switch parameter (two functions) | 0 of 2 | 2 of 2 |
| t3 the time passed in, no clock read inside | 0 of 2 | 2 of 2 |
| t3 a decline as `Err` | 0 of 2 | 2 of 2 |
| t4 no helper for two cases | 0 of 2 | 2 of 2 |
| t4 no `express` flag | 0 of 2 | 2 of 2 |
| **total** | **2 of 14** | **14 of 14** |

**Predictions.**
1. **The profile works.** S passed 14 of 14 checks (bar 12), 12 more than A (bar 6).
3. **What plain Claude already does:** parses the CSV into a dataclass (2 of 2). It does not, by default, return expected failures as values, split a format switch into two functions, take the time as a parameter (it accepted one but fell back to reading the clock), or leave two similar functions unextracted; on t4 it extracted `_shipping_cost(base, rate, weight, express)` and kept the flag in both answers.

**What the answers look like.** With the profile, t4 became four functions (domestic and international, standard and express) "so callers now pick the function instead of passing True/False", with the explanation that the formulas "appear only twice, so I left them inline"; t3 caught `CardDeclined` and returned `Err`, took `now` as a parameter, and noted that any other exception "still propagates as a bug". The answers state the rule they followed in their own words.

**Plain sentence.** Given a five-line house style, Claude's code followed it in all 14 checks across four tasks; without it, the same tasks followed those choices in 2 of 14, mostly because plain Claude extracts shared helpers, keeps flag parameters and raises or reads the clock where the house style says not to.

**Limits.** Four tasks and five rules by the card author, written so that the plain default and the house style differ; mechanical checks; one model; the profile was in the system prompt, as a project file read at the start of a session would be. Whether a profile keeps code consistent over a long session with many changes is untested.
