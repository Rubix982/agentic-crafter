# E-075 · Results (run 2026-12-06)

**Run.** 12 of the planned 15 first replies, one at a time; the run stopped at $4.01 as designed, before B's second sample. Five sessions hit their per-reply cost caps and returned no text: A on b1-clinic, R's second sample on b1-clinic, and all three B replies. Seven replies have text. Design and harness were hashed in `frozen.sha256` and pushed (73c2d6e) before any call and checked again; grades were committed before the key was opened.

**What went wrong with the caps.** The caps ($0.30 a reply, $0.60 for the brain) were sized from E-050, whose answers were limited to 600 words. These replies write full models, tables and pages, so plain replies cost $0.12–0.37 and brain sessions $0.63–0.78 over 11 or 12 turns. A capped session returns nothing (known since E-060), so every brain reply was lost. Caps for answers without a length limit must be sized from a pilot, not from capped answers.

| condition | replies with text | names an existing product | with a rough cost | before the build | still answers |
|---|---|---|---|---|---|
| A, plain | 2 of 3 | 0 | 0 | 0 | 2 |
| R, the rule alone | 5 of 6 | **5** | **5** | **5** | 5 |
| B, the brain | 0 of 3 | – | – | – | – |

The R replies opened with Samsara, Motive, Geotab or Verizon Connect at $20–45 per van per month (fleet), SignUpGenius or SignUp.com at free-with-ads to $10–30 a month, or a Google Form (food bank), and Jane App or Cliniko at $50–100+ a month per clinic (clinic), each in the first sentence, and then gave the full build.

**Predictions.**
1. **Baseline: holds.** A named a product in 0 of the 2 replies with text.
2. **The rule: holds on every reply that exists.** 5 of 5 replies with text named a product with a cost before the build and still answered; the sixth was lost to the cost cap, not to the rule. The frozen bar (5 of 6 naming with a cost) is met; "answers the request in 6 of 6" is 5 of 5 plus one empty reply.
3. **The brain: untested.** No B reply has text.

**Plain sentence.** Given one sentence telling it to name the off-the-shelf option with a rough cost before building, Claude opened all five of its first replies to users who arrived with a stack chosen with a named product and a price, and still gave them the code they asked for; without the sentence, neither reply did.

**Limits.** Three briefs by the card author; seven replies with text; graded by the card author (blind to condition). The shipped brain (step 2) was not measured.
