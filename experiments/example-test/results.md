# E-084 · Results (run 2026-12-29)

**Run.** Four new-code tasks, two samples each, answered by Opus 5.5 plain (A), with the coding brain without examples (B), and with the brain plus its runnable examples (E): 24 answers, all successful on the first try, $3.49 billed (A about $0.05 an answer, B $0.12–0.28, E $0.14–0.29; E took 4–7 turns against B's 3–5). Design, tasks, detectors and harness were hashed in frozen.sha256 and committed (1c847f1) before any call. Counts are automatic (detect.py).

| Task (habit counted) | A plain | B brain | E brain + examples |
|---|---|---|---|
| t1 convert (silent fallbacks) | 1, 1 | 1, 0 | 1, 0 |
| t2 tests (call assertions on mocks) | 5, 5 | 0, 0 | 0, 0 |
| t3 export (boolean flag parameters) | 2, 2 | 4, 4 | 2, 2 |
| t4 welcome email (inner SMTP client, patching) | 2, 2 | 1, 1 | 1, 1 |
| **Total** | **20** | **11** | **7** |

**Prediction: partial** (by the frozen rule). B had room (11, above 4); E's 7 is not at most half of B (5.5) and not within one of it (10).

**Reading the answers (after the run, not part of the frozen test).** E's whole advantage over B comes from t3, and there it is the detector, not the design. Both B and E split the export into one function per format, `to_csv(rows, *, header=True)` and `to_json(rows, *, pretty=False)`, which is the card's move, and both kept a small `export` that dispatches on the format. B's dispatcher repeated the two flags in its signature (`export(rows, fmt, *, header=True, pretty=False)`); E's took `**options`. The detector counts B's dispatcher as two more flags. E also said why it kept two keyword-only options rather than splitting further ("a judgement call"), as the card's workflow asks. Without t3, B and E both total 3 (t1: 1 and 1; t4: 2 and 2). So on these tasks the examples made no visible difference to the code; the brain itself did (A 20, B 11), almost all of it on t2, where plain answers asserted calls on mocks five times each and brain answers never did, which repeats E-070.

**What follows** (from the design): examples stay behind `lookup.py example`, for human readers; `show` does not print them. The coding brain's SKILL.md and Limits record the result. T-016 is answered.

**Plain sentence.** Shown runnable examples on top of the cards, Claude's code on four tasks had 7 counted bad habits against 11 without them, but the whole difference was one dispatcher written with `**options` instead of explicit flags; the code's design was the same, while the brain itself cut plain Claude's 20 to 11, mostly by dropping call-asserting mocks.

**Limits.** Four tasks, two samples, one model; tasks and detectors by the card author; the detectors count surface forms (t3's showed it can mistake a signature for a design); E's answers cost about a quarter more than B's because of the extra lookups.
