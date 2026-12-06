# E-076 · Does a per-project style profile make generated code follow the project's choices? (T-015, style-profile half)

**Why.** T-015 asked whether a small file recording a project's chosen setting on each coding dial would make generated code consistent. Its review half was tested in E-071; this is the other half. Nothing so far measures whether Claude follows a stated house style.

**Profile** (`STYLE.md`, five rules): parse untrusted input once at the boundary into dataclasses; expected failures returned as `Ok(value)` / `Err(reason)`, exceptions only for bugs; no boolean (or other switch) flag parameters, two functions instead; dependencies and the current time passed in; tolerate duplication until the third use.

**Tasks** (`tasks.json`, written for this test): t1 import a CSV of orders with per-row errors; t2 export a report as CSV or JSON, the caller choosing; t3 charge a saved card through a client and record it, a decline being a normal outcome; t4 "clean up" two shipping functions that differ in two constants and share an `express` flag.

**Conditions** (`run.py`), Opus 5.5, text answers, no tools, "Reply with the code and at most three sentences of explanation":
- **A, plain:** the task alone.
- **S, profile:** the same, with `STYLE.md` appended to the system prompt (as a project file would be read).
Two samples each: 16 answers. A pilot (S, t3, sample 1) runs first and sets the per-answer cap to the larger of $0.50 and three times its cost (E-075's lesson); the pilot is kept as that sample.

**Checks** (`check.py`, validated before any call on eight hand-written samples, one good and one bad per task, all classified correctly): t1 parse-at-boundary (a dataclass) and errors-as-values (`Ok(` and `Err(`); t2 no-flag-args (separate CSV and JSON functions, no switch parameter); t3 deps-passed-in (a time parameter, no clock read inside) and errors-as-values; t4 no-premature-helper (no function besides the domestic and international ones) and no-flag-args (no `express` or boolean parameter). 7 checks per sample, 14 per condition.

**Predictions, fixed before any call.**
1. **The profile works** if S passes 12 or more of 14 checks and at least 6 more than A.
2. **No effect** if S − A is 2 or fewer. Otherwise **partly**, with the rules that were followed and ignored named.
3. Reported with no bar: which rules plain Claude already follows.

**What follows.** If the profile works, the coding brain gains a short section on keeping a STYLE.md (the dials as a project file) with this result; otherwise the result goes into its Limits.

**Cost.** About $2.50 (16 answers at about $0.15). Stops before a call once the total passes $6.

**Limits.** Four tasks and five rules by the card author; mechanical checks that read only what the code shows (a correct design in another shape fails a check); one model; the profile is in the system prompt rather than read from a file by an agent.
