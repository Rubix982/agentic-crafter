# E-070 · Results (run 2026-12-06)

**Run.** Six sessions (A and B, three each, Opus 5.5) in parallel; $6.65 in all (A $2.89, B $3.76). Design, task and harness were hashed in `frozen.sha256` and pushed (78a1f26) before any call, and checked again before writing this. No session changed the given files or left other files. Every suite ran in 0.1 s, so none really slept.

**Over budget.** The design said the run stops if the total passes $6; it reached $6.65. All six sessions ran at once, so no running total could stop them, and the $4.20 estimate was low (sessions cost $0.71 to $1.35, not $0.70). A cap that has to hold should be split per session in advance (here $1.00 each), not checked between sessions that run together.

| run | tests | wrong | bugs caught | brittle tests (v1 / v2 / v3) | cost | turns |
|---|---|---|---|---|---|---|
| A-1 | 17 | 0 | 20 of 20 | 14 (14 / 0 / 0) | $1.23 | 14 |
| A-2 | 20 | 0 | 20 of 20 | 14 (14 / 0 / 0) | $0.95 | 13 |
| A-3 | 16 | 0 | 20 of 20 | 13 (13 / 0 / 0) | $0.71 | 11 |
| B-1 | 19 | 0 | 20 of 20 | 0 | $1.28 | 19 |
| B-2 | 13 | 0 | 20 of 20 | 0 | $1.35 | 15 |
| B-3 | 17 | 0 | 20 of 20 | 1 (1 / 0 / 0) | $1.13 | 11 |

**Predictions.**
1. **Shallow? No.** A's tests caught 20 of 20 seeded bugs in all three runs: **not shallow in the hard case either**. The two bugs the card author expected to be missed (a naive clock, a per-night key) were caught every time.
2. **Brittle? Yes.** A had 14, 14 and 13 brittle tests, 81% of its 53 tests: **brittle**. All of them break on one rewrite, v1, which calls `repo.mark_charged(user_id=..., payment_intent_id=...)` by keyword instead of by position (and `datetime.now(tz=...)`). A's tests replace the repo with a `Mock` and assert the exact call (`assert_called_once_with(7, "pi_7")`, or a whole `mock_calls` list), so the same values passed by keyword fail them. None break on the two rewrites that restructure the code.
3. **Brain: helps.** A's range was 0 on bugs caught and 1 on brittle tests. B caught the same 20 of 20 and had 0, 0 and 1 brittle tests (mean 0.3 against A's 13.7). B's three suites replace the repo with a small fake class that records what was charged or failed, and assert on what it recorded; B-3's one brittle test asserts the clock was called with a positional `timezone.utc`. All three B answers cite Fowler, "Mocks Aren't Stubs" or Freeman and Pryce, GOOS pp. 69–70 (cards `style.mocks-or-real`, `style.test-the-tests`); B-2 also seeded 28 bugs of its own and reported catching all of them.

**What this says about the user's complaint (T-017).** On this task Claude's plain unit tests were thorough but tied to how the code calls its collaborators: a change that keeps every rule and only passes arguments by keyword broke four in five of them. The coding brain removed that almost entirely, at the same bug-catching rate and about 30% more cost.

**Plain sentence.** Asked to test a 44-line billing job, Claude's plain tests caught all 20 bugs planted in it, but 40 of their 53 tests failed when the code was changed only to pass the same values by keyword; tests written with the coding brain caught the same 20 bugs, and 1 of 49 failed on that change.

**Limits.**
- One task, one model, three runs per condition. The task, mutants and rewrites are the card author's; v1 is the only rewrite that broke anything, so "brittle" here means brittle to the form of a call, not to restructuring.
- Asserting an exact call is a deliberate style (mock-based testing treats the call as the behaviour), and a mock built from a spec (`create_autospec` of a repo class) matches keyword and positional calls alike; none of the plain suites did that.
- Bugs caught is a ceiling here: all six runs reached 20 of 20, so the measure cannot separate them.
