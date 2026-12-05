# E-065 results · rewording the cards search finds worst (T-013)

_2026-12-06. Design, rewording and hold-out each frozen before the next step (50e65aa, 029bc69, adddb5f). No billed calls. Ranks in [results.txt](results.txt)._

| Set | Old wording, top 20 | New wording, top 20 |
|---|---|---|
| Development: E-064's 8 questions (seen while rewording) | 13 of 21 | **18 of 21** |
| Hold-out: E-051 candidates 11–18 (unseen) | 13 of 21 | **13 of 21** |

**Prediction 1 holds (fitted).** Five of the eight missed target links moved into the top 20 on the development questions: ddia.clocks 24 → 2, microservices.api-change-policy 96 → 10, ddd.rule-as-object 34 → 17, ddia.isolation-level 28 → 18, cleanarch.data-shapes-across-boundaries 32 → 18. Three did not: cron.scheduled-jobs got worse (22 → 32), pragprog.one-change-one-module improved but stayed out (118 → 58), pragprog.test-the-risky-parts-cheaply stayed far down (251 → 268; on reflection that question, about regression-testing a configuration space, was a poor match for a card about prototyping risky parts, so its expected link was weak).

**Prediction 2 holds, with nothing to show for it.** On the unseen questions the total is unchanged (13 of 21); the two hold-out links to reworded cards barely moved (microservices.api-change-policy 1 → 2, pragprog.one-change-one-module 120 → 117; average 60.5 → 59.5). By the frozen rule the rewording ships, because it did no harm; there is no evidence it helps beyond the questions used to write it.

**What this says.** Rewording a card in a designer's words can move it up for the questions that prompted the rewording; on new questions it made no measurable difference. Search's weakness on other people's wording (E-064) is not fixed by rewording a few cards; the skill's advice to read the index stands.

**Also found.** E-064's write-up had swapped the ranks of pragprog.one-change-one-module (118th) and ddd.rule-as-object (34th); corrected there.

**Limits.** Eight targets, eight hold-out questions with only two links to the targets; expected cards are the card author's choice.
