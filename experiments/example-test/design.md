# E-084 · Do the coding cards' runnable examples change the code Claude writes? (T-016, part 2)

**Why.** E-083 gave 28 coding cards a runnable before-and-after example. Several cards carry an [inferred] line on habits of generated code (fallback values, call-asserting mocks, flag arguments, clients created inside functions). It is not known whether reading an example, on top of the card, makes Claude avoid those habits in its own code.

**Tasks** (tasks.json): four requests for new code, each touching one card and one habit: a currency conversion function (style.fail-fast; silent fallbacks), unit tests for a function with two collaborators (style.mocks-or-real; call assertions), an export function with CSV/JSON options (style.function-arguments; boolean flag parameters), and a welcome-email sender with its test (style.dependencies-in; SMTP clients built inside the function, and patching). Written by the card author; the requests do not name the cards or the habits.

**Arms.** Opus 5.5, `claude -p --bare --no-session-persistence`, each in an empty folder, "in at most 400 words, code included"; two samples per task and arm.
- **A (plain):** no tools.
- **B (brain, no examples):** a copy of the coding brain without examples/ and without the `example` line in SKILL.md (so neither the command nor the pointer appears), told to read the index, `show` the cards that bear on the task and follow the workflow.
- **E (brain with examples):** the same, with examples/, and told also to run `example` for each card it opens.

**Measure** (detect.py, automatic, frozen): per answer, the count of the task's habit in its Python code: dict `.get()` with a default plus except handlers that do not raise (t1); `assert_called*`, `assert_has_calls`, `assert_any_call`, `assert_not_called`, `call_args`, `call_count` (t2); parameters defaulting to True or False outside tests (t3); SMTP clients constructed inside non-test functions plus uses of `patch()` or `monkeypatch.setattr` (t4). Each detector was checked on a hand-counted sample before any call.

**Cost and stops.** A pilot (t1, E, sample 1, cap $1.50) sets the brain arms' cap to max($1.00, 2 × its cost); plain's cap is $0.40. One call at a time; none starts once the total passes $5.

**Prediction** (totals over 4 tasks × 2 samples), fixed before any call:
- If B's total is under 4, there is **no room**: the brain already avoids these habits and the test cannot show an effect of examples.
- Otherwise, **examples help** if E's total is at most half of B's; **no effect** if E is at least B − 1; **partial** in between.
A's total is reported, to show how much the brain alone changes.

**What follows.** If examples help, `show` prints the example under each card and the SKILL.md line stops saying "not yet tested". If no effect or no room, examples stay behind the separate command, for human readers, and the coding brain's Limits record the result. T-016 is answered either way.

**Limits.** Four tasks, two samples; tasks and detectors by the card author; the detectors count a habit's surface form (a `.get` default can be right; a call assertion can be the point of a test), so a count is a proxy for the habit, not a verdict on each line.
