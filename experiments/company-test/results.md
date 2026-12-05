# E-035 · Results (run 2026-12-04)

**Run.** 18 calls (6 briefs × plain A, placebo P, brain B), Opus 5.5, `claude -p --bare`, all succeeded. Total cost $1.96: plain $0.40, placebo $0.50, brain $1.06. Brain sessions took 6 to 16 turns (they ran `index` and `show`); plain and placebo took 1. Answers: `runs/A`, `runs/P`, `runs/B`; mechanical scores: `runs/score-mechanical.txt`.

**Part 1, retrieval.** A gold card in the top 3 for 6 of 6 briefs (prediction: at least 5). 10 of 13 gold links in the top 5.

**Part 2, answers.**

| | brain points (of 4), regex | brain points, after hand pass | classic points (of 3), regex | classic, after hand pass | words (mean) | named 2025–2026 case or study |
|---|---|---|---|---|---|---|
| A, plain | 1.17 | 1.67 | 1.50 | 2.50 | 423 | 0 of 6 answers |
| P, placebo | 1.17 | 1.33 | 1.83 | not hand-checked | 452 | 0 of 6 |
| B, brain | 3.17 | 3.17 | 1.33 | 2.67 | 491 | 6 of 6 |

The pre-registered prediction (B beats A and P by at least 1.0 brain point; B's classic points no more than 0.5 below A's) holds on both scorings: +2.0 over both by regex, +1.5 over A and +1.8 over P after the hand pass; classic −0.17 by regex, +0.17 after the hand pass.

**Hand pass** (by the card author, not blind to condition):
- Every regex hit was read in context. One false hit: plain b6 "acquisition cost" matched "selling is an alternative"; the answer does propose selling the company later for $15–30M, so the point stands.
- Plain and placebo answers that scored low were searched for the same points in other words. Added: plain b1 "usage tiers", plain b4 "Distribution matters more than features", plain b5 Salesforce "proven playbook" (big-company mismatch), placebo b3 "you can't check work you don't understand". Brain answers were not searched for missed brain points, since they could only go up.
- Classic points were re-read for A and B: most regex misses were paraphrases ("Call all 40", "until you can repeat a sale", "Tie the price to the lawyer time it saves"). Remaining real misses: A never raised a pivot (b2), A called the four-week estimate "plausible" (b5), B did not discuss distribution for b4, both missed reference customers or differentiation in places.
- Three brain answers (b2, b4, b6) were read in full and three in excerpts for errors: none found. They cite pages and cases correctly, mark the card writer's readings, and repeat the cards' warnings that cases are survivors and figures self-reported.

**What changed in the advice, not only in mentions.**
- b5: plain called the four-week MVP "plausible"; the brain answer told the founder to treat it as the best case, citing METR's trial, and to time tasks with and without AI.
- b2: plain and placebo never mentioned changing direction; the brain answer proposed a pivot-or-persevere meeting with a stop condition written in advance, and the Melius case of the same buyers with a different need.
- b4: plain and placebo planned features against Zapier; the brain answer named the platform threat (Relay's August 2026 shutdown) and told the founder not to plan six months of features.

**Plain sentence.** Told to consult the company brain, Claude's answers carried about 3 of the 4 card-only points per brief instead of 1.3 to 1.7, named a dated 2025–2026 case in every answer instead of none, kept the basics, and cost about 2.7 times as much per answer ($0.18 against $0.07).

**Limits.**
- One answer per cell and six briefs: differences within a condition are unmeasured. The +1.5 point margin is above the 1.0 bar, but a second sample could narrow it.
- The rubric's brain points come from the cards, so this measures whether the cards' content reaches the answer (delivery), not whether the advice is better overall. No blind quality judgement was made.
- Brain answers were about 16% longer than plain ones; per 100 words the brain still carried about 1.6 times as many brain points (0.65 against 0.39).
- All conditions often exceeded the 400-word cap.
- The briefs, rubric, cards and hand pass are by the same author (Claude), who knew each answer's condition.

# E-036 · Second sample and blind judging (run 2026-12-04)

**Run.** 18 more answers (sample 2), $1.87, all succeeded; 24 blind judgments, $0.82, all parsed. Prediction in `design-e036.md`, frozen in `frozen-e036.sha256` before any call.

**Delivery replicates.** Sample 2, regex card-only points per brief (of 4): plain 0.83, placebo 1.00, brain 3.33 (`runs/score-mechanical-s2.txt`). The brain again beats both by more than 1.0.

**Quality, judged blind, goes the other way.** A fresh Opus 5.5 session saw each brief with its three answers in shuffled order (twice, rotated), scored each 1–10 and picked the best:

| | mean score (n=24) | picked best |
|---|---|---|
| A, plain | 8.58 | 23 of 24 |
| P, placebo | 7.38 | 1 of 24 |
| B, brain | 5.71 | 0 of 24 |

The prediction (B beats both by at least 1.0 and is picked best in at least 12 of 24) fails; B scored strictly lowest in 22 of 24 judgments, tied lowest with placebo once, and beat placebo once (both on b5, sample 1: the estimate-and-hire brief, the one where the brain answer changed the verdict on the four-week estimate).

**Why, from the judge's own reasons** (`runs/judge/*.json`):
- The brain answers "bury" sound advice "under book page numbers and company examples ... that don't change what the founder should do"; this or close wording appears in most verdicts.
- The plain answers spent their words on situation-specific detail the judge valued: bar-number checks and ABA Formal Opinion 512 for the legal tool, Supabase's HIPAA plan cost for the clinic app, typical invoicing prices for the sales hire, Jobber and Clio marketplaces for the Zapier brief.
- One of twelve brain answers named "the company brain" and a card; the judge called it confusing in both judgments of that answer.
- The judge called several recent cases "doubtful" or "unverifiable". It shares the answerers' training cutoff (June 2026), so cases from after it (Relay, August 2026; Melius, October 2026) cannot be checked by it. A founder without the links could not check them either.
- The placebo also scored below plain (7.38): its answers spend words listing decisions and trade-offs before advising.

**Plain sentence.** Told to consult the company brain, Claude put the cards' points into its answers, but a blind judge rated them below the plain answers in all 24 judgments and lowest of the three in 22 (5.7 against 8.6 out of 10 for plain), mostly because citations and case stories took the place of advice specific to the founder's situation.

**What this does and does not show.**
- It shows that, with this prompt and this skill workflow (cite books and pages, give both sides, warn that funding is not evidence, date the cases) under a 400-word cap, consulting the brain makes answers worse as one model judges them.
- It does not show that the cards' content is useless: the judge credited several brain-only points when they changed the decision (the platform threat in b2 and b4, having a practising lawyer check output in b1) and faulted the space they took and the way they were presented.
- The judge is one model, of the same family as the answerers, and could not verify post-cutoff cases. No founder outcome was measured.

# E-046 · Revised workflow, judged blind (run 2026-12-05)

**Run.** 24 answers ($5.71: revised workflow C and control B2, two samples each, all succeeded) and 48 blind judgments ($1.65, all parsed), $7.36 in all. Design and predictions in `design-e046.md`, frozen in `frozen-e046.sha256` and pushed (c696627) before any call. A and P are the answers saved by E-035 and E-036.

**Quality.** Each set of 24 judgments puts the new condition in exactly the position B had in E-036.

| | mean score | picked best | below plain | lowest of three |
|---|---|---|---|---|
| judgments of (A, P, C): A, plain | 7.96 | 10 of 24 | | |
| P, placebo | 6.88 | 0 of 24 | | |
| **C, revised workflow** | **7.92** | **14 of 24** | 10 of 24 | 2 of 24 |
| judgments of (A, P, B2): A, plain | 8.50 | 22 of 24 | | |
| P, placebo | 7.17 | 1 of 24 | | |
| B2, old workflow, 53 cards | 6.12 | 1 of 24 | 23 of 24 | 18 of 24 |

C − A per brief (mean of four judgments): pricing −0.25, pivot +0.75, clinic app 0, Zapier +0.75, estimate and hire 0, raise −1.5.

**Delivery** (`runs/score-mechanical-*.txt`, card-only points of 4, mean of 12 answers): A 1.00, P 1.08, C 2.17, B2 2.50; E-036's B 3.25. Mean words: A 427, P 454, C 492, B2 487.

**Predictions.**
1. Quality: C − A = −0.04, so the gap is **closed** (bar: no more than 0.5 below).
2. Delivery: C exceeds A by 1.17 and P by 1.08, so it is **kept**, by a small margin over the 1.0 bar.
3. Attribution: (C − A) − (B2 − A) = 2.34, above the 1.0 bar, and B2 − A = −2.38 stayed well below −0.5, so the **workflow is credited**: today's model and cards with the old workflow still lose.

The ship rule in the design is met, so company-brain/SKILL.md now carries the revised workflow.

**From the judge's reasons** (`runs/judge-C/*.json`): C was picked where it added a point that changed the decision in a sentence of advice, such as the platforms (Meta and Google's own tools, inbox agents) as the real competitor in the pivot and Zapier briefs, treating a conditional angel offer as a no and planning on current cash, a best/likely/worst estimate with a timed first week, and paying a practising lawyer to grade drafts. Plain won the raise brief in all four judgments (it worked through the VC's return math, the bootstrapped exit and the terms to check) and the estimate brief's second sample (invoicing tools at $50–$500 a month may never pay for a sales team).

**Plain sentence.** Told to write the answer from the founder's situation first and use the cards only to change it, Claude's brain answers were scored level with plain answers by the same blind judge (7.92 against 7.96 of 10) and picked best in 14 of 24 comparisons, while still carrying about twice as many of the cards' points; the old workflow over the same cards stayed 2.4 points below plain.

**Limits.**
- The revised workflow was written by the card author after reading E-036's judge reasons, and tested on the same six briefs with the same judge, so it is fitted to this judge. Fresh briefs, or a different judge, would test whether it generalises.
- A judge scores an answer next to the other two: plain scored 7.96 beside C and 8.50 beside B2 (8.58 beside B in E-036). Comparisons are within a judgment set, not across sets.
- Delivery fell from 3.25 (B) to 2.17 (C). Part of that is the rubric, written from the 13 cards that existed at E-035 (B2, with the old workflow over 53 cards, also fell, to 2.50); part is the workflow, which drops a card's point that does not change the advice.
- One revised answer and two control answers still mention "the card writer's reading" or "the skill's card".
- One judge model, of the answerers' family; no founder outcome measured.
