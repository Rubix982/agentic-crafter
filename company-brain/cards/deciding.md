# Company & product, deciding under uncertainty: how far to trust your own judgement

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page, from the user's library: tfs: Daniel Kahneman, *Thinking, Fast and Slow* (2011); tis: Donella H. Meadows, *Thinking in Systems: A Primer* (2008); gmm: Shane Parrish (Farnam Street), *The Great Mental Models*, vol. 1 (2018).
- Evidence, fetched 2026-12-04, cited as whole documents:
  - metr-2025: METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity" (10 July 2025), a randomised controlled trial, https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/.
  - metr-2026: METR, update on the productivity impact of late-2025 AI tools (24 February 2026), https://metr.org/blog/2026-02-24-uplift-update/.
  - dora-2025: Google Cloud DORA, *2025 State of AI-assisted Software Development* (survey of nearly 5,000 professionals), https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf.
  - wiz-moltbook: Wiz, "Hacking Moltbook: The AI Social Network Any Human Can Control" (2 February 2026), https://www.wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys.
  - nvd-lovable: US National Vulnerability Database, CVE-2025-48757 (published 30 May 2025), https://nvd.nist.gov/vuln/detail/CVE-2025-48757.

These cards use measured evidence (a randomised trial, a large survey, a security review, a vulnerability record) where the other company cards use funded companies. Measured evidence still has limits, and each card states them.

### decide.trust-your-estimate
- dial: trust the inside view ↔ start from the reference class
- ask: How long will this take, how likely is it to work, how much does the tool really speed you up, and what would you guess from similar projects instead of from your own plan?
- schools:
  - Thinking, Fast and Slow (pdf pp. 239–240): Kahneman's curriculum team forecast about two years. Asked about similar teams, their own expert recalled that none had finished in under seven years and 40% never finished. The book took eight years and was never used. Plans built from the inside view sit close to the best case (the planning fallacy), and the team carried on anyway, which Kahneman calls irrational perseverance.
  - Thinking, Fast and Slow (pdf pp. 243–244): forecasts do not learn from publicised failures. Over thirty years of rail projects, planners overestimated passengers by 106% on average. Homeowners expected a kitchen remodel to cost $18,658 and paid $38,769. The cure is reference class forecasting: pick a class of similar cases, take its statistics as the baseline, then adjust for what is special about yours.
  - Thinking, Fast and Slow (pdf p. 249): about 35% of small US businesses survive five years, yet entrepreneurs put the odds for "any business like yours" at 60%, 81% rated their own odds at 7 in 10 or better, and 33% said their chance of failing was zero.
  - Thinking, Fast and Slow (pdf p. 257): Gary Klein's premortem. Just before formally committing, imagine the plan has been carried out and failed a year from now, and write the history of the disaster. It counters the suppression of doubt once a decision seems made.
  - The Great Mental Models (pdf p. 167): inversion. Instead of aiming straight at the goal, list what you want to avoid and see what options are left.
- 2025–2026 evidence:
  - METR's randomised trial (July 2025, early-2025 tools): experienced open-source developers working in their own repositories took 19% longer when allowed AI tools. Before the study they expected a 24% speed-up, and afterwards they still believed they had been sped up by 20% (metr-2025). Fits Kahneman: experts' confident sense of their own speed was wrong in direction, not only in size.
  - METR's update (February 2026, late-2025 tools): for returning developers METR estimates "a speedup of -18%" with a confidence interval from -38% to +9%, and reads this as some evidence of a speed-up. But many developers refused to take part without AI, and some chose which tasks to submit, so METR calls its own estimate "likely a bad proxy" (metr-2026). Changes the picture: the tools changed within a year, and the reference class became hard to measure.
- then vs now: [inferred] Kahneman's point holds and now has a controlled test: confidence in one's own speed is not evidence of it, even for experts in their own code. What moved is how fast a reference class ages. A speed-up measured on early-2025 tools was probably out of date a year later, so any base rate for AI-assisted work needs a date.
- choose when:
  - if you are planning how long a build will take -> find similar projects and how long they actually took, start from that, then adjust (tfs p. 244).
  - if you are judging whether an AI tool speeds you up -> time a few comparable tasks with and without it instead of trusting the feeling (metr-2025). [inferred]
  - if you are estimating your odds of success -> start from the base rate for companies like yours (tfs p. 249).
  - if you are about to commit to a plan alone -> write the premortem yourself before committing; with no team to disagree, the doubt has to be produced on purpose (tfs p. 257). [inferred]
- niche:
  - Irrational perseverance: the curriculum team saw the base rate and carried on anyway (tfs p. 240).
  - Forecasts did not improve over thirty years of publicised rail overruns (tfs p. 243).
  - A third of entrepreneurs saw no chance of failure at all (tfs p. 249).
  - The premortem works only before the decision is formally made (tfs p. 257).
- caution: METR's trial is small and its developers worked on their own mature repositories; METR says the 2026 estimate is unreliable because of who chose to take part.
- evidence:
  - "Our estimates were closer to a best-case scenario than to a realistic assessment." [tfs p. 240]
  - "Fully 81% of the entrepreneurs put their personal odds of success at 7 out of 10 or higher" [tfs p. 249]
  - "Imagine that we are a year into the future. We implemented the plan as it now exists." [tfs p. 257]
  - "Avoiding stupidity is easier than seeking brilliance." [gmm p. 167]
  - "developers expected AI to speed them up by 24%" [metr-2025]
  - "they still believed AI had sped them up by 20%" [metr-2025]
  - "we believe it is likely a bad proxy for the real productivity impact of AI tools on these developers" [metr-2026]

### decide.feedback-and-delays
- dial: react quickly to every signal ↔ wait for the system to respond
- ask: When you speed up one part of how you build or sell, what happens further down, how long before you see it, and is the fix treating a symptom?
- schools:
  - Thinking in Systems (pdf pp. 73–75): Meadows' car dealer. When she shortened her reaction time to inventory shortfalls, the swings in inventory got much worse. Lengthening it from three days to six damped them. Delays decide how a system behaves; in her case the most important one, delivery from the factory, was outside her control.
  - Thinking in Systems (pdf pp. 148–152): shifting the burden to the intervenor. A fix that relieves the symptom while the system's own capacity to solve the problem erodes, so ever more of the fix is needed. The way out: avoid symptom-relieving fixes, and if you are the intervenor, restore the system's own ability and then step away.
  - The Great Mental Models (pdf p. 124): second-order thinking. The British bounty on dead cobras in Delhi led people to breed cobras, leaving more snakes than before.
- 2025–2026 evidence:
  - DORA 2025 (survey of nearly 5,000 technology professionals): 90% use AI at work. AI adoption now raises software delivery throughput, "a key shift from last year", but "it still increases delivery instability". The report calls AI an amplifier: it magnifies strong organisations' strengths and weak ones' dysfunctions, and without a sound platform and clear workflows, gains stay in local pockets "that are often lost to downstream chaos". 30% report little or no trust in AI-generated code (dora-2025). Fits Meadows: speeding up one flow (writing code) without the balancing loops downstream (review, testing, release) moves the problem along the chain. [inferred]
- then vs now: [inferred] AI shortens one delay, the time to write code, while the delays after it (review, users' response, incidents) stay as they were. Meadows' dealer shows that reacting faster at one point can make the whole system swing harder. A further risk, argued but not measured here: if the model writes code the founder no longer understands, the founder's own ability to fix things is the capacity that erodes, which is Meadows' shifting-the-burden trap.
- choose when:
  - if output rose after adopting AI -> also measure what happens downstream: failed changes, rollbacks, support load, time to fix (dora-2025).
  - if a number swings back and forth after each change you make -> slow your reaction down, do not speed it up (tis p. 74).
  - if a quick fix is needed more and more often -> check whether it is replacing a capacity that is eroding, and rebuild that capacity (tis p. 152).
  - if you introduce an incentive or a metric -> ask what people will do to hit it, not only what you hope it measures (gmm p. 124).
- niche:
  - Acting faster made the dealer's oscillations worse; acting slower fixed them (tis pp. 73–74).
  - "High leverage, wrong direction": fixers often find the right lever and pull it the wrong way (tis p. 74).
  - The way out of burden-shifting ends with the intervenor stepping away (tis p. 152).
- caution: DORA's findings are survey associations, not controlled effects; the reading of AI as a faster inflow is the card writer's.
- evidence:
  - "Acting faster makes the oscillations worse!" [tis p. 73]
  - "If you are the intervenor, work in such a way as to restore or enhance the system’s own ability to solve its problems" [tis p. 152]
  - "Failing to consider the second- and third-order effects can unleash disaster." [gmm p. 124]
  - "However, it still increases delivery instability." [dora-2025]
  - "AI creates localized pockets of productivity that are often lost to downstream chaos" [dora-2025]

### decide.circle-of-competence
- dial: build inside what you can judge ↔ let the tool carry you outside it
- ask: Which parts of the product do you understand well enough to judge whether they are right, and who checks the parts you do not?
- schools:
  - The Great Mental Models (pdf pp. 70–71): the Lifer knows the town; the Stranger, after a few days, believes he knows as much, a false confidence that makes him take more risks than he realises.
  - The Great Mental Models (pdf p. 77): it is very hard to keep a circle of competence without outside feedback. Outside your circle, learn the basics (knowing that basic knowledge gives unwarranted confidence), talk to someone whose circle covers the area and ask questions that probe its limits, and lean on broad mental models.
  - Thinking, Fast and Slow (pdf pp. 232, 237): intuition is skilled only when the environment is regular enough to be predictable and there has been prolonged practice with feedback. Subjective confidence is a poor guide to accuracy; ask how quick and clear the feedback on a judgement was.
- 2025–2026 cases:
  - Moltbook (January–February 2026): a social network for AI agents whose founder said he wrote no code himself. A security firm browsing it as a normal user found a database key in the page's JavaScript, with row-level security turned off. That gave read and write access to the whole production database: 1.5 million API tokens, 35,000 email addresses and private messages. Moltbook fixed it within hours of being told. The same review found that 1.5 million registered agents belonged to about 17,000 humans (wiz-moltbook).
  - Lovable (CVE-2025-48757, published May 2025): insufficient row-level security in sites generated by Lovable, up to 15 April 2025, let unauthenticated attackers read or write any table. Lovable disputes the record, saying each customer is responsible for protecting their own application's data (nvd-lovable).
  - Both fit the books: the tool let a founder build far outside their circle, and the part outside it (access control) gave no feedback until someone outside looked. Lovable's position puts that check on the builder. [inferred]
- then vs now: [inferred] The circle of competence used to limit what one person could build. Now it only limits what they can judge. The tool removes the first limit, not the second. Kahneman's conditions say why the gap stays hidden: a non-expert gets no quick, clear signal that access control is wrong until a breach or an outside review. Moltbook's agent count adds a second lesson: an unchecked metric is as easy to inflate as an unchecked database (see company.test-demand-first on success theatre).
- choose when:
  - if a part of the product holds other people's data, money or access, and you could not explain how it is protected -> have someone whose circle covers it review it before launch (wiz-moltbook).
  - if your confidence comes from the output looking right -> treat it as the Stranger's confidence and test it (gmm p. 71).
  - if the area gives quick, clear feedback (layout, copy, onboarding) -> your intuition can be trained there; if it does not (security, data integrity, money) -> use checklists and outside review (tfs p. 237).
  - for the design questions themselves, see the system-design brain on tenant isolation and on features built on language models.
- niche:
  - Basic knowledge gives "unwarranted confidence" when you are outside your circle (gmm p. 77).
  - Judge an intuition by where it came from (regularity, practice, feedback), not by how sure it feels (tfs p. 237).
  - A platform can make the builder responsible for the part the builder is least able to judge (nvd-lovable). [inferred]
- caution: two cases from public security disclosures; the founder's statement about writing no code is self-described, and Lovable disputes the CVE.
- evidence:
  - "True knowledge of a complex territory cannot be faked." [gmm p. 71]
  - "It is extremely difficult to maintain a circle of competence without an outside perspective." [gmm p. 77]
  - "an environment that is sufficiently regular to be predictable" [tfs p. 232]
  - "subjective confidence is a poor index of the accuracy of a judgment" [tfs p. 237]
  - "I didn’t write a single line of code for @moltbook." [wiz-moltbook]
  - "today’s AI tools don’t yet reason about security posture or access controls on a developer’s behalf" [wiz-moltbook]
  - "each individual customer of the Lovable platform accepts a responsibility over protecting the data of their application" [nvd-lovable]

### decide.state-the-problem-first
- dial: start from a hypothesis ↔ start from a stated problem
- ask: Before choosing a solution, or asking an AI tool to build one, can you write down whose problem it is, what would count as success, the constraints, and who else is involved; and if you start from a hypothesis, what will stop you seeing only the evidence that fits it?
- schools:
  - Cracked It! (p. 44): a full problem statement covers five elements, TOSCA: Trouble, Owner, Success criteria, Constraints, Actors. If you cannot write it, you do not yet know enough about the problem; gather data, or use design thinking's empathy techniques with the people who have the problem.
  - Cracked It! (pp. 37–38): hypothesis-driven problem solving, zeroing in on a likely answer and testing it, is efficient and "addictively powerful", but exposed to confirmation bias: we seek and believe evidence that confirms our hypothesis. Executives who learned the method from consultants often struggle without the safeguards consulting teams have.
- 2025–2026 evidence: none attached to this card; see decide.trust-your-estimate for METR's measured gap between how fast developers believed AI made them and how fast it did.
- then vs now: [inferred] An AI tool turns a hypothesis into a working solution within hours, so the step Cracked It! puts first, stating the problem, is now the step most easily skipped; and a working prototype is persuasive evidence for the hypothesis that produced it.
- choose when:
  - if you cannot fill in all five TOSCA elements -> find out more before building (ci p. 44).
  - if you are testing a favourite hypothesis -> state in advance what evidence would count against it, and look for it (ci p. 37). [inferred: the "in advance" step is the card writer's safeguard]
  - if a team (or a model) proposes a solution in the first meeting -> write the problem statement before discussing the solution. [inferred]
- niche:
  - TOSCA as a checklist for a problem statement (ci p. 44).
  - The method's risk grows outside consulting firms, where its safeguards are missing (ci p. 38).
- caution: Cracked It! is written from strategy-consulting practice; no measured comparison of the two routes is given here.
- evidence:
  - "TOSCA (Trouble, Owner, Success criteria, Constraints, Actors)" [ci p. 44]
  - "Because of confirmation bias, we are much more likely to seek evidence that confirms our hypotheses" [ci p. 37]

### decide.three-point-estimate
- dial: one number ↔ a range with odds
- ask: When someone asks how long it will take, do you give one number, which will be heard as a promise, or an optimistic, a likely and a pessimistic figure; and do you keep estimates separate from commitments?
- schools:
  - The Clean Coder (p. 138): an estimate is a distribution, not a number.
  - The Clean Coder (p. 141): agreeing to "try" is agreeing to succeed; professionals separate estimates from commitments, and do not commit unless they know they will succeed.
  - The Clean Coder (pp. 141–142): PERT, from the 1957 Polaris submarine project: give an optimistic (O), nominal (N) and pessimistic (P) figure; the expected duration is (O + 4N + P) / 6 and the spread is (P − O) / 6.
  - The Clean Coder (p. 144): uncertainty compounds across tasks: three tasks whose nominal estimates add to 10 days come out at about 14, possibly 17 or 20; experienced programmers have seen projects take three to five times longer than hoped. Others see what you do not, so estimate with your team (wideband Delphi).
- 2025–2026 evidence: METR's trial (decide.trust-your-estimate) is a measured example of a single confident estimate (a 24% speed-up) that was wrong in direction.
- then vs now: [inferred] With AI tools the optimistic figure has fallen most; the pessimistic one (integration, review, the part the tool gets wrong) has not, so the spread, (P − O) / 6, has grown.
- choose when:
  - if asked to "try" to hit a date -> say whether you commit; trying is committing (coder p. 141).
  - if you must give a number -> give three, and report the expected value and spread (coder pp. 141–142).
  - if a plan is a sum of tasks -> add the uncertainties, not only the nominal figures (coder p. 144).
  - if you work alone -> ask someone else, or a model, for an independent estimate before comparing (coder p. 144). [inferred: the model part]
- niche:
  - "Try" as an implied commitment (coder p. 141).
  - PERT's origin on the Polaris project, and its σ = (P − O) / 6 (coder pp. 141–142).
- caution: one practitioner's book; the PERT arithmetic assumes the optimistic and pessimistic figures are genuinely extreme.
- evidence:
  - "An estimate is not a number. An estimate is a distribution." [coder p. 138]
  - "Agreeing to try is agreeing to succeed." [coder p. 141]
  - "Professionals draw a clear distinction between estimates and commitments." [coder p. 141]
