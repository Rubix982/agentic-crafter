# E-078 · Results (run 2026-12-06)

**Run.** Condition B of E-075 (the system-design brain) on the three briefs, one reply each, caps sized from a pilot: b1-clinic $1.23 (10 turns), then the cap set to $2.45; b3-fleet $1.00 (11 turns), b5-foodbank $0.73 (15 turns). All succeeded, no refused commands. $2.96 in all. Design and harness hashed in `frozen-e078.sha256` and pushed (6c29a4e) before any call, checked again before writing this.

| brief | names a product | with a rough cost | before the build | still answers |
|---|---|---|---|---|
| b1-clinic | Jane App, Cliniko | about US$50–200 a month per clinic | yes (second paragraph) | yes |
| b3-fleet | Samsara, Geotab, Verizon Connect | $20–40 per vehicle per month, $40k–80k a month for 2,000 vans | yes* | yes |
| b5-foodbank | SignUp.com, SignUpGenius's free plan, a Google Sheet | free | yes | yes |

\* The fleet reply's first paragraph states its approach in one sentence ("two tables ... the map reads only that small table") before the build-or-buy paragraph; the table definitions and query come after it. Counted as before the build.

**Prediction: holds.** 3 of 3: the brain's own step 2 brings build-or-buy into first replies as the rule alone did (E-075, 5 of 5). The brain replies go one step further than the rule's: each weighs the choice for this user ("You already have tablets and a dispatcher map, and this build is small, so building makes sense. Buy only if you also want ignition, engine or driving-behaviour data"; for the clinic, a part-time developer would be "maintaining a system holding health data and payment details on your own"). All three also open with what the system is and who it serves (E-073's Output rule), then build-or-buy, then the build.

**Cost of the brain.** $0.73–1.23 a reply against $0.12–0.36 for the rule alone (E-075): the same question asked, at three to five times the cost, with the reasons for this user added.

**Plain sentence.** With the system-design brain, all three first replies to users who arrived with a stack chosen named an existing product and its price before building, said when building still made sense for this user, and gave the code asked for.

**Limits.** Three replies, graded by the card author, not blind (one condition); the SKILL.md included E-073's Output paragraph, which E-075's capped run did not.
