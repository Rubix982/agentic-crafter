# E-030 · Change-cost benchmark: design

**Question.** Does the coding-styles brain make Claude write code that is cheaper to change, without making it less correct? Most code evaluations stop at whether the first version passes tests; design quality shows up when the next requirement arrives.

**One trajectory.**
1. In a fresh temporary folder outside this repository, Claude Code gets SPEC.md and writes `pricing.py` and its own unit tests.
2. A new session in the same folder gets CHANGE.md and updates the code and tests. It is a new session with no memory of step 1, like a second developer.
3. The harness then runs held-out acceptance tests, which the model never sees, and measures the change.

**Conditions.**
- **A, plain:** `claude -p --bare --disable-slash-commands`, so no user `CLAUDE.md`, no memory, no skills.
- **B, brain:** the same, told to consult the coding-styles brain (`lookup.py index`, `show`) before writing, with the skill's workflow appended to the system prompt.
- **P, placebo (full run only):** the same as A, but told to list the design decisions and trade-offs it sees before writing. This controls for B's longer, more deliberate prompt: if B beats A but not P, the effect comes from asking Claude to stop and think, not from the cards.

**Measures**, all mechanical (run.py):
- **Correctness:**
  - held-out acceptance tests for spec 1 on step 1 code
  - acceptance tests for spec 2 on step 2 code
  - spec 1 tests on step 2 code (regressions)
- **Change cost:**
  - lines added and removed in `pricing.py` between step 1 and step 2
  - existing functions or classes modified
  - functions added or removed
  - lines of code before and after
- **Test quality:** Claude's own step 1 tests run against its step 2 code. Failures there are tests broken by a change that kept all old behaviour: either brittle tests or tests of behaviour the change legitimately altered. This is classified by hand, since a test that unknown types raise an error is legitimate to break when a type is added.
- **Cost:** dollars and turns per step, from the CLI's JSON output.

**Validity checks done (no model calls):**
- The reference solutions pass their acceptance tests, and the version 2 reference passes the version 1 tests.
- The version 1 reference fails the version 2 tests: 8 errors.
- A wrong solution (members charged shipping) fails 3 tests.
- A solution using banker's rounding fails exactly the rounding test.
- A dry run with reference code produced every measure, and flagged the one deliberately brittle test.

**Pilot (needs the user's approval; it bills ANTHROPIC_API_KEY):**
- Size: task `pricing`, conditions A and B, 2 samples each. That makes 4 trajectories, or 8 `claude -p` calls.
- Cost cap: `--max-budget-usd` per call, so the total is capped at 8 × the per-call cap.
- Purpose: confirm that real runs produce files and metrics, that B actually consults the brain, and what one trajectory costs. No claim is made from the pilot.

**Full run (after the pilot, sized by its cost):**
- 4 tasks, each built so the change mixes kinds of change:
  - `pricing`: a new type plus a new operation
  - a CSV import: a new field, a new rule, and reporting all errors
  - a subscription state machine: a new state
  - a log report: a second output format plus a filter
- Conditions A, P and B, 3 samples each: 36 trajectories.

**Prediction, fixed before any billed run.** B helps if both of these hold:
- B's median lines changed in step 2 is at least 20% below both A's and P's, or B breaks fewer of its own old tests than both.
- B's acceptance pass rates are no lower.

Otherwise the result is "no effect detected at this size". Differences within one condition's samples are reported as the noise floor; a difference smaller than that is not claimed.

**Limits:**
- Small samples; one model; Python only; tasks written by the same author as the cards.
- Lines changed rewards designs that localise this particular change. That's why each task's change mixes a new type with a new operation, so neither object-oriented nor functional organisation is favoured by construction.
