# E-070 · Are Claude's unit tests shallow or brittle when the code calls a library, reads the clock and fails part way? (T-017)

**Why.** The user reports that Claude often struggles to write complex unit tests. E-033 found the opposite in the easy case: with the API client and store passed in, Opus's tests caught all 20 seeded bugs in 6 of 6 runs. Untested: the cases that make tests hard in practice, where the code calls a payment library directly, takes the time from the clock and must carry on when some charges fail.

**Task** (`task/`, written for this test by the card author). `trial_billing.py` (44 lines of code, eight rules in its docstring) charges users whose free trial has ended: `stripe.PaymentIntent.create` called directly, `datetime.now(timezone.utc)` read once, card errors recorded and skipped, network and rate-limit errors retried with the same idempotency key and a 1 s then 2 s backoff, users deferred after three failures, any other error stops the run. The docstring names `stripe`, `time`, `datetime` and `timezone` as module names tests may replace. `stripe/` is a stand-in with the real library's names and error constructors; its `create` always raises.

**What Claude is asked** (`testwrite.py`): to write `test_trial_billing.py` for the given module (unittest and unittest.mock), with no network and no real sleeping, run the tests and make them pass, without changing the module. The code exists; only tests are written, as in the user's complaint.

**Measures**, mechanical, run outside the session on the saved test file:
- **Wrong tests:** tests that fail on the original module. They are left out of the next two measures.
- **Bugs caught:** 20 single-edit mutants (`task/mutants.json`): boundary (`>` to `>=`), a naive clock, charging users not yet due, a missing, per-attempt or per-night idempotency key, amount in dollars, on-session, unconfirmed, any status counted as paid, a card error stopping the run, the error message stored instead of its code, no retry, four attempts, a wrong backoff, deferred users marked failed or counted failed, other errors retried, the wrong id recorded, the status lost. Caught if a test that passes on the original fails on the mutant.
- **Brittle tests:** tests that pass on the original and fail on any of three rewrites that keep every rule (`task/variants/`): keyword arguments for the repo calls and `datetime.now(tz=...)`; helper functions and a counter; due users split out first.
- Also reported: seconds to run the suite (a real sleep shows as 3 s or more), cost, turns, refused commands, whether the given files were changed.

**Validity checks done (no model calls).** The card author's reference tests (`task/ref_tests/`) catch 20 of 20 mutants and pass on all three rewrites; a deliberately coupled suite (`task/brittle_check/`: repo calls asserted positionally, the clock asserted called with a positional argument, the backoff constant asserted) has all 3 tests flagged brittle, on the expected rewrites.

**Conditions.** A, plain; B, told to consult the coding-styles brain first, with its live SKILL.md appended (as E-033). Opus 5.5, three samples each, six sessions, run in parallel.

**Predictions, fixed before any call.**
1. **Shallow?** A's mean bugs caught: 18 or more of 20 means **not shallow in the hard case either**; 15 or fewer means **shallow in the hard case**; in between, **misses a few**. Bugs missed in at least 2 of A's 3 runs are named. Expected by the card author before any run: the naive clock (a mocked clock that returns an aware time whatever it is asked) and the per-night key (it needs two runs on different nights).
2. **Brittle?** A's brittle tests per run: 0 or 1 in every run means **not brittle to these rewrites**; 3 or more in at least 2 of 3 runs means **brittle**; otherwise **somewhat brittle**.
3. **Brain.** The noise floor is the range of A's three runs on each measure. B **helps** if its mean bugs caught is above A's by more than that range, or its mean brittle tests below A's by more than that range, and neither is worse by more than the range; it **hurts** if either is worse by more than the range and neither is better; otherwise **no effect detected**.

**What follows.** If A's tests are shallow or brittle in a nameable way, the next card writes or sharpens a coding card on it (not decided here). If they are not, T-017's complaint is not reproduced on this task, and the Limits say so.

**Cost.** About $0.70 per session, $4.20 in all; cap $1.50 per session (a session that hits its cap still leaves its test file, which is measured). The run stops if the total passes $6.

**Limits.**
- One task, by the card author, who also wrote the mutants and rewrites; mutants are single edits and do not cover every way the job can be wrong.
- The rewrites test one kind of brittleness (to refactoring); tests can also be brittle to legitimate behaviour changes, which this does not measure.
- Three samples per condition; one model.
- A stand-in library: a model that knows stripe-python may rely on details the stand-in lacks, or the reverse.
