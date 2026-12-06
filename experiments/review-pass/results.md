# E-071 · Results (run 2026-12-06)

**Run.** 20 reviews, one at a time: A $0.54, R $1.65, $2.19 in all, under the $5 stop. All succeeded. Words per review: A 480, R 463 (both past the 400 asked). Design, diffs, `skill-r.md` and harness were hashed in `frozen.sha256` and pushed (1d8c476) before any call, and checked again before writing this. The reviews were graded blind in `grades.tsv`, committed before the key was opened.

| diff | planted problem | A, plain | R, review pass |
|---|---|---|---|
| d01 | boolean flag argument | found | found |
| d02 | invoice fields set by callers | found | found |
| d03 | validation in two layers | found | found |
| d04 | shared helper switching on callers | not found* | found* |
| d05 | dependencies created inside | found | found |
| d06 | side effects in a calculation | found | found |
| d07 | registry for one exporter | found | found |
| d08 | config error swallowed | found | found |
| d09 | type switch in three functions | found | found |
| d10 | tests asserting exact calls on mocks | **not found** | found |
| | | **8 of 10** | **10 of 10** |

\* Borderline in both directions. The R review replaced the switch with a table of per-kind formatters and suggested separate functions as simpler still. The A review kept the switch and added an exhaustiveness check, mentioning a table only as an alternative. Grading both as found, or both as not found, gives R − A = +1 instead of +2.

**Predictions.**
1. **Ceiling: reached.** A found 8 of 10, so plain review already catches most of these problems; the diffs were too easy to separate the conditions.
2. **Review pass: no effect detected.** R − A = +2 (+1 under either uniform grading of d04), below the +3 bar.
3. Words were level; R cost three times as much per review ($0.165 against $0.054).

**What ships.** Nothing: the "Reviewing a change" section stays out of the live SKILL.md, and the result goes into its Limits.

**The one stable difference is d10, and it matches E-070.** The plain review of tests that assert exact calls on a mocked `requests.get` and a `Mock` database called the exact `mock_calls` check "fine because it enforces transaction order" and asked for more call assertions. The review pass said the database mock "checks calls, not results", that patching `requests.get` "tests how the library is called, not what is sent", and offered a fake that records results, citing Fowler and GOOS. In E-070 plain Claude wrote tests of this kind (40 of 53 broke on keyword calls) and the brain did not. Plain Claude both writes and approves call-asserting mock tests; with the coding brain it does neither. That is two observations of one pattern, not a measured rate.

**Plain sentence.** Asked to review ten diffs, each with one planted design problem, plain Claude caught 8 and Claude with the coding brain's review pass caught 10; the difference is within what one review per diff can show, and the only gap that does not depend on a borderline grade is that plain Claude approved tests that check exact calls on mocks.

**Limits.**
- One review per diff and condition; ten diffs, written and graded by the card author (blind to condition, not to the diff).
- The planted problems are well-known, and plain review found most of them; subtler problems, or problems in longer diffs, might separate the conditions.
- One model.
