# Company & product, batch 3: pricing, pivot or persevere, first hires

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: lean, zero (as in core.md); pmba: Josh Kaufman, *The Personal MBA* (2010); hard: Ben Horowitz, *The Hard Thing About Hard Things* (2014). Both from the user's library.
- Cases, fetched 2026-12-04, cited as whole articles:
  - Added R-191, fetched 2026-12-06 (T-019): salesforce-fin-2026: Salesforce, "Salesforce Completes Acquisition of Fin" (press release, 10 September 2026), https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/; fin-pricing: Fin, pricing page (December 2026), https://fin.ai/pricing.
  - fin-facts: Fin (formerly Intercom), "Facts about Fin", the company's own fact page, https://fin.ai/ai-instructions. Self-reported.
  - cursor-pricing-2025: Cursor, "Clarifying our pricing" (Michael Truell, 4 July 2025), https://cursor.com/blog/june-2025-pricing.
  - tc-melius: TechCrunch, "Ex-Ramp engineers raise $20M for platform Melius after scrapping their first product" (6 October 2026), https://techcrunch.com/2026/10/06/ex-ramp-engineers-raise-20m-for-platform-melius-after-scrapping-their-first-product/.
  - tc-fde-2026: TechCrunch, "Forward-deployed engineers are the AI industry's latest talent obsession" (30 July 2026), https://techcrunch.com/2026/07/30/forward-deployed-engineers-are-the-ai-industrys-latest-talent-obsession/.

Added R-118, fetched 2026-12-04, cited as whole articles: pmarca-pmf-2007: Marc Andreessen, "The Pmarca Guide to Startups, part 4: The only thing that matters" (25 June 2007), https://pmarchive.com/guide_to_startups_part4.html; vohra-superhuman-2018: Rahul Vohra, "How Superhuman Built an Engine to Find Product/Market Fit" (First Round Review), https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/; revenuecat-ai-retention-2026: RevenueCat, "We studied 3,500+ AI-powered apps to see why some retain users better than others" (Margarita Loktionova, 18 August 2026), https://www.revenuecat.com/blog/growth/ai-app-retention-study. RevenueCat sells subscription infrastructure; the data are its customers' apps.
Added R-168, fetched 2026-12-05, cited as a whole essay: pg-growth-2012: Paul Graham, "Startup = Growth" (September 2012), https://paulgraham.com/growth.html.

Added R-119, fetched 2026-12-04: usc-83: 26 U.S.C. § 83, "Property transferred in connection with performance of services" (text from Cornell Law School's Legal Information Institute), https://www.law.cornell.edu/uscode/text/26/83; irs-f15620-2025: IRS Form 15620, "Section 83(b) Election", with its instructions (Rev. April 2025), https://www.irs.gov/pub/irs-pdf/f15620.pdf. The IRS "About Form 15620" page returned 404, so the form PDF is used.

Added R-146: g2g: Jim Collins, *Good to Great* (2001), from the user's library, cited by PDF page.

Added R-096: ctci: Gayle Laakmann McDowell, *Cracking the Coding Interview*, 6th ed. (2015), from the user's library, cited by PDF page; lex-pichai-2025: transcript of Lex Fridman Podcast #471 with Sundar Pichai, CEO of Google (5 June 2025), https://lexfridman.com/sundar-pichai-transcript/, fetched 2026-12-04.

The warning in core.md applies to every case here: funding is a bet by investors, not evidence that the approach works, and most figures are self-reported.

### company.pricing
- dial: price by value to the buyer ↔ price by cost to you
- ask: What unit do you charge for (a seat, a unit of usage, an outcome), how do you support the number, and how will you find out whether it is too low?
- schools:
  - The Personal MBA (pdf p. 126): the Pricing Uncertainty Principle: "all prices are arbitrary and malleable", but a buyer accepts a price only when you can give a reason why it is worth paying.
  - The Personal MBA (pdf pp. 127–129): four ways to support a price: replacement cost (cost plus a markup), market comparison, discounted cash flow, and value comparison (who is this especially valuable to?). Value comparison usually supports the highest price; the other three are baselines.
  - The Personal MBA (pdf pp. 174–175): pricing power can only be learned by changing the price and watching. A rule of thumb: if doubling the price would lose fewer than half the customers, it is probably a good move. Changes rarely last in customers' memory unless the prices are widely publicised and scrutinised.
- 2026 cases:
  - Fin (formerly Intercom, founded 2011): its AI agent is priced per outcome, "starting at $0.99 per resolution"; the company reports more than 12,000 customers, over 2 million resolutions a week and an average resolution rate of 76% (fin-facts, self-reported). The company took the name of the agent it prices by outcome. Salesforce completed its acquisition of Fin on 10 September 2026; in December 2026 Fin's pricing page still reads "$0.99 per outcome" (salesforce-fin-2026, fin-pricing). Fits value comparison: the buyer pays for the unit it already counts, a resolved conversation. [inferred]
  - Cursor (June–July 2025): moved Pro from 500 requests a month to $20 of model usage at API prices, because longer tasks mean "the hardest requests cost an order of magnitude more than simple ones"; the change was not explained clearly, and the company apologised and refunded three weeks of unexpected charges (cursor-pricing-2025). Fits Kaufman's caveat: a widely watched price cannot be changed quietly. [inferred]
- then vs now: [inferred] The four methods still hold. What moved is the unit. A seat assumes cost and value both grow with the number of people. For an AI product, cost grows with the work the model does, which can vary tenfold between users, and value grows with outcomes. So prices move towards usage (cost as the floor) or outcomes (value as the ceiling), and flat "unlimited" plans become a bet on the mix of users.
- choose when:
  - if your cost per use varies widely (model calls, long agent runs) -> charge for usage, or include a usage allowance, so that heavy users cannot turn a flat price into a loss (cursor-pricing-2025). [inferred]
  - if the buyer already counts an outcome you can attribute to the product (a resolved ticket) -> price per outcome; this is value comparison (pmba p. 129).
  - if you do not know how much pricing power you have -> raise the price for new customers and watch; the doubling rule is the test (pmba p. 174).
  - if your prices are public and watched -> announce changes in advance, with examples of what users will pay (pmba p. 175; cursor-pricing-2025).
- niche:
  - The corollary of the Pricing Uncertainty Principle: any price is possible, but only a price with a reason why is accepted (pmba p. 126).
  - The doubling rule: losing fewer than half the customers at twice the price means the price was too low (pmba p. 174).
  - Price changes are cheap experiments only while nobody is watching them (pmba p. 175).
- evidence:
  - "all prices are arbitrary and malleable" [pmba p. 126]
  - "Value Comparison is typically the optimal way to price your offer" [pmba p. 129]
  - "Imagine doubling your current prices. If you’d lose less than half of your customers, it’s probably a good move." [pmba p. 174]
  - "changing your prices very rarely has permanent effects unless your prices are broadly publicized and scrutinized" [pmba p. 175]
  - "The Fin AI Agent uses outcome-based pricing, starting at $0.99 per resolution." [fin-facts]
  - "today announced it has completed its acquisition of Fin" [salesforce-fin-2026]
  - "Only pay for outcomes. Not conversations. Not answers." [fin-pricing]
  - "the hardest requests cost an order of magnitude more than simple ones" [cursor-pricing-2025]
  - "Our recent pricing changes for individual plans were not communicated clearly, and we take full responsibility." [cursor-pricing-2025]

### company.free-or-paid
- dial: free plan for everyone ↔ paid from the start (with or without a trial)
- ask: Do new users get a free plan, a time-limited free trial, or must they pay from the start; which of these tests whether people will pay, and what number will show it?
- schools:
  - The Lean Startup (pdf p. 98): for a service sold with a one-month free trial, the share of people who see the offer and sign up is a leap-of-faith assumption, often "buried in a single cell in a spreadsheet" (say 10 percent); test it with a minimum viable product before building the features the trial promises.
  - The Lean Startup (pdf pp. 163–164), Wealthfront: its free game kaChing was meant to turn players into paying clients (a freemium model). It drew more than 450,000 players, which Ries calls a vanity metric; when the paid product launched, the conversion rate was close to zero, fourteen sign-ups against the hundreds the model predicted. Customers also found the mix of game and real money management confusing: "the freemium strategy was getting in the way by promoting confusion about the company's positioning." The company pivoted.
  - Graham, "Ramen Profitable" (2009): Joe Kraus argues for putting the business model in beta with the product, getting people to pay from the beginning; Graham calls that too constraining, since Facebook did not and did better than most, but suggests it to unfocused founders, hoping the constraint will prod them into action. A ramen profitable company need not make money the way it finally will.
- 2025–2026 evidence: RevenueCat (August 2026), across 3,519 AI subscription apps on its platform: freemium is more common among the best-retaining apps (66.8% against 55.4% among the worst), hard paywalls are under 2% of AI apps, a 7-day trial is 12.7 points more common among high retainers, and no trial at all is 23.7 points more common among low retainers; trials are associated with better retention on weekly and monthly plans, the opposite on annual plans. RevenueCat says these are "patterns, not proof of causation" (revenuecat-ai-retention-2026).
- then vs now: [inferred] Ries's case is a free consumer game whose players were the wrong people for the paid product; RevenueCat's 2026 apps sell one product, free and paid versions of the same thing. A free plan helps when the free use leads into the paid one, and misleads when it attracts a different audience.
- choose when:
  - if the business model rests on a conversion rate (trial to paid, free to paid) -> write the number down as an assumption and measure it with the smallest offer that can, before building the features behind it (lean p. 98).
  - if free users are a different group from the people you want to pay -> count conversions to paid, not free sign-ups; free sign-ups alone are a vanity metric (lean pp. 163–164; company.is-it-working).
  - if a subscription app is on weekly or monthly plans -> a short trial (RevenueCat's high retainers favour 7 days) tends to go with better retention; on annual plans the pattern reverses (revenuecat-ai-retention-2026).
  - if the founders cannot decide what to build -> asking customers to pay for something is a way to force focus (pg-ramen-2009).
- books differ: Kraus, as Graham reports him, would have people pay from the start; Graham says that is too constraining and cites Facebook; The Lean Startup wants the payment assumption tested early but through a minimum product, not necessarily by charging everyone.
- niche:
  - Wealthfront's first paid launch had only seven amateur managers good enough to manage other people's money, far fewer than the model expected (lean p. 163).
  - RevenueCat notes the low-retention profile (newer apps, no trial, weekly plans, higher prices) looks like a playbook for turning a spike in attention into revenue quickly (revenuecat-ai-retention-2026).
- caution: RevenueCat's data are correlations among apps on its own platform, and it says better retention may cause the trial choices rather than result from them. Ries's and Graham's cases are single companies.
- evidence:
  - "Far from being a clever way of acquiring customers, the freemium strategy was getting in the way by promoting confusion about the company's positioning." [lean p. 164]
  - "Freemium runs 11.4 points more common among high retainers (66.8% versus 55.4%)." [revenuecat-ai-retention-2026]

### company.pivot-or-persevere
- dial: persevere with the plan ↔ change the strategy
- ask: When results are ambiguous, how do you decide whether to change direction, what do you keep when you do, and how many changes can you still afford?
- schools:
  - The Lean Startup (pdf pp. 157–159): runway is measured in pivots left, not months of cash; cutting costs without care can slow the learning loop and only "help the startup go out of business more slowly". Pivots come late for three reasons: vanity metrics, hypotheses too vague to fail ("you will always succeed—in seeing what happens"), and fear of having the vision judged early.
  - The Lean Startup (pdf pp. 161–164): hold a pivot-or-persevere meeting on a schedule, every few weeks to a few months. The product team brings its results over the whole history against expectations; the business side brings customer conversations. Wealthfront's game drew 450,000 players, but only 14 became paying customers; the new direction came from conversations with professional money managers held before the meeting.
  - The Hard Thing About Hard Things (pdf pp. 35–36): a forced pivot. With cash running out and falling cash scaring off customers (a "spiral"), Loudcloud sold its hosting business to EDS for $63.5 million and kept its software, Opsware, which EDS licensed for $20 million a year. About 150 employees went to EDS and 140 were laid off.
- 2026 cases:
  - Melius: three former Ramp engineers first built an AI tool for managing ad spend; after more than six months they decided it did not "have legs", threw the code away and built a platform that generates ad creative instead. The company says it passed $1 million in annualised revenue within two months of coming out of stealth in July 2026, and raised $25 million, including a $20 million Series A (tc-melius, October 2026). Fits the advice: the same buyers (marketers) with a different need, a customer-need pivot in Ries's catalogue. Changes it: what carried over was knowledge of the market, not the code. [inferred]
- then vs now: [inferred] Ries's "runway is pivots left" fits better now than when he wrote it. With AI coding tools the code is the cheap part of a pivot, so a company can afford more pivots on the same cash; the scarce input is evidence about which way to turn. The two cases keep opposite halves: Opsware kept the technology and dropped the business around it; Melius kept the market and dropped the code.
- choose when:
  - if results are ambiguous after several cycles -> hold the scheduled meeting and compare the whole history with what you expected, not just the last period (lean p. 161).
  - if cash is short -> cut what does not slow the learning loop, and count runway in pivots (lean p. 158).
  - if you are about to pivot -> have the next direction already investigated through customer conversations (lean pp. 163–164).
  - if the code is cheap to rebuild -> do not let the existing code be the reason to persevere. [inferred; the general rule is in decide.sunk-costs]
  - if the business is failing but something you built works -> consider selling the business and keeping the asset (hard p. 36).
  - if you are tempted to change direction often -> read decide.flywheel-or-doom-loop, where Collins argues the opposite risk; the books differ on how long a flat stretch to tolerate.
- niche:
  - Indiscriminate cost cuts can extend the runway in months while shortening it in pivots (lean p. 158).
  - "Launch it and see what happens" always succeeds at seeing what happens, which is why vague hypotheses delay pivots (lean p. 158).
  - The pivot meeting needs a prepared alternative, or the team knows only that the current strategy fails (lean p. 163).
  - Opsware's pivot was a sale of the business around the product, not a change of product (hard p. 36).
- evidence:
  - "The true measure of runway is how many pivots a startup has left" [lean p. 158]
  - "you will always succeed—in seeing what happens" [lean p. 158]
  - "less than a few weeks between meetings is too often and more than a few months is too infrequent" [lean p. 161]
  - "We would retain the intellectual property, Opsware, and become a software company." [hard p. 36]
  - "We scrapped the entire codebase; we burned all of it" [tc-melius]

### company.first-hires
- dial: hire experienced executives ↔ hire builders who start things
- ask: Who should the co-founders and first hires be, how do you know what you want from a role you have never done, and how should they be paid?
- schools:
  - Zero to One (pdf pp. 86, 89–90, 98): founders should share a history before starting together; everyone should be full-time and paid in salary or options, since part-timers, consultants and even remote work bring misaligned incentives; cash pay teaches people to claim value rather than create it, and an early venture-backed CEO should take no more than $150,000 a year; give every person one clear job, which reduces conflict.
  - The Hard Thing About Hard Things (pdf pp. 103–104): big-company executives are interrupt-driven, where more than three new initiatives a quarter is too many, while a startup executive must start eight to ten a day. Watch for this rhythm mismatch and a skill-set mismatch, and take integration as seriously as interviewing.
  - The Hard Thing About Hard Things (pdf pp. 107–109): to hire for a job you have never done, first act in the role yourself; hire for strength, not for lack of weakness; write down the strengths you want and the weaknesses you will tolerate. The right person depends on the company at that moment.
- 2026 cases:
  - Melius: its three co-founders knew each other as engineers at Ramp before starting the company (tc-melius). Fits Thiel's shared history. [inferred]
  - Forward-deployed engineers, who build and deploy AI inside the customer's own organisation: a 2026 study by the executive search firm Christian & Timbers found that 5% to 10% of companies planned to hire them at the start of the year, and 70% by the end of the second quarter; it counts about 17,000 in the US, and OpenAI and Anthropic have set up deployment ventures staffed with them (tc-fde-2026). The source sells recruiting, so treat the numbers as an interested estimate.
  - Harvey hired lawyers into product and sales (company.first-customers); Polsia has no employees (company.team-size-and-capital).
- then vs now: [inferred] Horowitz's warning about big-company executives holds, and AI tools raise the bar: one early person now does work that once needed a team, so what matters is whether they start things unprompted. The new scarce early hire for an AI product sold to enterprises is someone who makes it work inside the customer's systems, a job the founder can do first, as Horowitz advises. Thiel's full-time-only rule meets 2026 practice, where agents and contractors do much of the work; his reason, that people paid per task claim value rather than build it, still applies to anyone paid that way.
- choose when:
  - if you are hiring for a job you have never done -> do the job yourself for a while first, then write down what you want (hard p. 108).
  - if a candidate comes from a large company -> test whether they start work nobody asked for (hard p. 104).
  - if you are choosing a co-founder -> choose someone you have worked with (zero p. 86).
  - if several early people could do the same work -> give each one clear job (zero p. 98).
  - if you sell an AI product into enterprises -> the first hire after the founders may be someone who deploys it inside customers. [inferred]
- niche:
  - The numbers behind Horowitz's warning: at most three new initiatives a quarter in a big company, eight to ten a day in a startup (hard pp. 103–104).
  - "Act in the role" as the way to learn what to hire for (hard p. 108).
  - Thiel's concrete salary ceiling for an early CEO (zero p. 90).
  - Defining one job per person reduces internal conflict (zero p. 98).
- evidence:
  - "if you have more than three new initiatives in a quarter, you are trying to do too much" [hard p. 103]
  - "The very best way to know what you want is to act in the role." [hard p. 108]
  - "The head of sales at Oracle in 2010 would likely have failed in 1989." [hard p. 108]
  - "Founders should share a prehistory before they start a company together" [zero p. 86]
  - "In no case should a CEO of an early-stage, venture-backed startup receive more than $150,000 per year in salary." [zero p. 90]
  - "only 5% to 10% of companies were planning to hire FDEs" [tc-fde-2026]

### company.interviewing-with-ai
- dial: test unaided fundamentals ↔ test work done with AI tools
- ask: In interviews for the first engineers, what are you actually trying to learn (how they think, what they know, what they have built, how they use AI tools), and does the format still measure it when candidates can run an assistant during a remote test?
- schools:
  - Cracking the Coding Interview (pdf p. 16): interviewers judge analytical skills, coding skills, computer science fundamentals, experience and culture fit; the score is a gut-feel assessment, not a points chart; candidates should think out loud.
  - Cracking the Coding Interview (pdf p. 17): from the company's side, "False negatives are acceptable": rejecting some good candidates is a tolerable cost, because companies are far more concerned with false positives, people who interview well but are not good.
  - Cracking the Coding Interview (pdf p. 18): the author's own verdict: done well, these interviews are a reasonable judge of problem-solving, but they are often done badly, they are not right for every company (some should weigh prior experience more), and they do not measure work ethic or focus.
- 2025–2026 evidence:
  - Sundar Pichai, asked how Google's coding interviews change with AI (Lex Fridman Podcast #471, 5 June 2025): Google will introduce "at least one round of in-person interviews for people just to make sure the fundamentals are there", while "if you can use these tools to generate better code, I think that's an asset" (lex-pichai-2025).
- then vs now: [inferred] McDowell's interview assumed the candidate's own head was the only tool in the room. In 2026 a remote test may measure the candidate plus a model, so the big companies split the question: check fundamentals where tools cannot help, and separately value skill with the tools. A small company cannot afford many false negatives, so it may lean more on what candidates have built and on paid trial work.
- choose when:
  - if the role needs judgement about generated code -> include one part without tools (live, or in person) to see the fundamentals, as Google decided (lex-pichai-2025).
  - if the job will be done with AI tools daily -> also test with them allowed, and judge how the candidate checks and corrects the output. [inferred]
  - if you are a small company that cannot afford to lose good people to false negatives -> weigh prior work and experience more, which McDowell says some companies should (ctci p. 18).
  - if your interview is a copy of a big company's loop -> remember its trade-off was designed for many applicants and few seats (ctci p. 17).
- niche:
  - McDowell agrees, at least in part, with candidates' complaints that whiteboard problems are artificial (ctci p. 17).
  - She notes that given a computer, candidates' communication "drops substantially" (ctci p. 18).
- caution: One CEO's statement on a podcast, not a study; Cracking the Coding Interview was written for candidates, and its view of the interviewer's side is the author's.
- evidence:
  - "False negatives are acceptable." [ctci p. 17]
  - "we’ll introduce at least one round of in-person interviews for people just to make sure the fundamentals are there" [lex-pichai-2025]

### company.is-it-working
- dial: count totals that go up ↔ measure each cohort and ask the users who stay
- ask: After launch, which numbers say whether the product is working: totals that only rise, or what each month's new users go on to do; how many would be very disappointed to lose it; and do users still come back after the first result or the first renewal?
- schools:
  - The Lean Startup (pdf pp. 123–124): cohort analysis looks at each group of customers who joined in the same period on its own, instead of cumulative totals. At IMVU the share of new customers who used the product at least five times rose from under 5% to almost 20% over seven months of work, while the share who paid stayed at about 1%; each cohort was "an independent report card".
  - The Lean Startup (pdf pp. 128–129, 142–145): vanity metrics, such as total registered users and total revenue, give "the rosiest possible picture"; when they rise, everyone credits their own work. Good reports are actionable (clear cause and effect), accessible (people understand them) and auditable (the data can be checked by hand against real customers).
  - Andreessen, "The only thing that matters" (2007): product/market fit means being in a good market with a product that can satisfy it, and you can feel when it is missing: customers not quite getting value, word of mouth not spreading, usage not growing fast, sales cycles too long, deals that never close. Before fit, do whatever it takes to get there; in a great market, the market pulls the product out of the startup.
  - Vohra on Sean Ellis's survey (First Round Review): ask users who recently used the core product (Ellis: at least twice in the last two weeks) "How would you feel if you could no longer use the product?"; Ellis benchmarked nearly a hundred startups and found that those with strong traction almost always had over 40% answer "very disappointed". Results become directional at about 40 respondents.
  - Vohra on Superhuman: it scored 22% in summer 2017, 33% after narrowing to the kind of user who answered "very disappointed", and 58% within three quarters, by spending half the roadmap on what those users loved and half on what held back the "somewhat disappointed" users who valued the same main benefit; it ignored the "not disappointed" users' requests and tracked the score weekly, monthly and quarterly.
  - Graham, "Startup = Growth" (September 2012): a startup is a company designed to grow fast, and its growth rate is the one number every founder should always know. "We get about a hundred new customers a month" is not a rate; what matters is new customers as a share of existing ones, and a constant number of new customers each month means the rate is falling. Y Combinator measures it weekly: 5–7% a week is good, 10% exceptional, and 1% a sign that you haven't yet figured out what you are doing. Measure revenue, or active users before charging. Pick a rate you think you can hit and try to hit it every week; whatever gets you there is right, except trickery (buying users for more than their lifetime value, counting inactive users as active, releasing invites at a rising rate to fake a smooth curve), which throws off your own compass. At 1% a week a company grows 1.7x a year; at 5%, 12.6x; at 10%, 142x.
- 2025–2026 evidence:
  - RevenueCat (August 2026), across its customers' subscription apps: AI apps earn 41% more revenue per payer in the first year than other subscription apps, but churn at 30% higher rates. Across 3,519 AI apps, the best-retaining third kept 13.9% of paid subscriptions after a year and the worst 1.4%; most of the gap opens at the first renewal (57.9% against 30.2% of monthly subscribers renewing once). It calls this a "one-and-done problem": users come for one impressive result and have no reason to return (revenuecat-ai-retention-2026).
- then vs now: [inferred] Ries and Andreessen wrote when getting a product to work took most of a team's effort, so early usage said something about demand. Now a proof of concept can be built in days and novelty brings a first wave of sign-ups and payments, so first-month numbers say less than they did; the cohort that renews, and the share who would be very disappointed, carry more of the signal.
- choose when:
  - if the dashboard shows only totals (sign-ups, users, revenue to date) -> rebuild it by cohort: for each month's new users, the share who reached the core action, came back, paid and renewed (lean pp. 124, 129).
  - if you have a few dozen active users -> run the survey on those who used the core product recently; around 40 answers give a direction, and over 40% "very disappointed" is the benchmark (vohra-superhuman-2018).
  - if the score is under 40% -> narrow to the people who would be very disappointed, learn what they love, and split the roadmap between that and what holds back the nearly-convinced; ignore requests from the not-disappointed (vohra-superhuman-2018).
  - if the product is an AI feature that delivers one striking result -> watch the first renewal and repeat use, not the first conversion, and build reasons to return (work that accumulates, results that improve with use) (revenuecat-ai-retention-2026).
  - if a number went up -> ask what caused it before anyone takes credit, because people credit whatever they were working on (lean p. 142).
  - if you need a target for the main number -> track its weekly growth as a share of the existing base (revenue, or active users before charging), pick a rate you can hit and treat a missed week as an alarm; Graham's yardsticks are 5–7% a week good, 10% exceptional, 1% not yet working (pg-growth-2012; decide.signal-or-noise before reading one week's change as news).
- niche:
  - Slack: in Hiten Shah's 2015 survey of 731 users, 51% said they would be very disappointed without it (vohra-superhuman-2018).
  - Ries's test for auditability is that managers can spot-check the data with real customers: "Metrics are people, too" (lean p. 145).
  - RevenueCat found 7-day trials more common among the best-retaining AI apps and no trial more common among the worst, but says these are patterns, not proof of causation (revenuecat-ai-retention-2026).
  - Graham's notes: a product with no definite plan to make money needs a higher user growth rate, because it needs huge numbers of users to succeed at all; and something that spreads fast but also churns fast shows good net growth until it runs out of potential users, then stops suddenly (pg-growth-2012).
- caution: The 40% line is an observed benchmark from one practitioner's surveys, not a law; RevenueCat's figures cover subscription apps on its own platform and are correlations; IMVU and Superhuman are single companies described by their founders. Graham's weekly rates come from startups during Y Combinator's three-month programme, for products that have launched; on a small base one week's rate is noisy.
- evidence:
  - "Each cohort represented an independent report card" [lean p. 124]
  - "they give the rosiest possible picture" [lean p. 129]
  - "Product/market fit means being in a good market with a product that can satisfy that market." [pmarca-pmf-2007]
  - "Ellis found that the magic number was 40%" [vohra-superhuman-2018]
  - "AI apps churn at 30% higher rates than traditional subscription apps." [revenuecat-ai-retention-2026]
  - "A good growth rate during YC is 5-7% a week." [pg-growth-2012]

### company.foundations
- dial: settle it later, on trust ↔ write it down at the founding
- ask: Before the code or the first customer: who owns how much, who runs the company day to day, who governs it and how large the board is, what happens to a founder's shares if that founder leaves, and has each founder who received shares that can still be forfeited decided on an 83(b) election within 30 days?
- schools:
  - Zero to One (pdf p. 85): "Thiel's law": a startup messed up at its foundation cannot be fixed; bad early decisions, such as choosing the wrong partners, are very hard to correct, and it may take a crisis on the order of bankruptcy before anyone tries.
  - Zero to One (pdf p. 86): choosing a co-founder is like getting married, and founder conflict is as ugly as divorce. Luke Nosek's first startup, with a co-founder he had met at a networking event, blew up, and Thiel lost his investment.
  - Zero to One (pdf pp. 87–88): separate ownership (who legally owns the equity), possession (who runs the company day to day) and control (who formally governs it: the board). In a startup the founders usually have ownership and possession, so most conflicts are between ownership and control, founders against investors on the board. A board of three is ideal, and it should never exceed five unless the company is public.
  - Zero to One (pdf p. 91): equal shares are usually a mistake, but unequal shares set up front also seem unfair; no formula avoids resentment, so keep individual stakes private. Equity's illiquidity is what makes it a commitment device.
- 2025–2026 evidence:
  - IRS Form 15620, "Section 83(b) Election" (Rev. April 2025): when shares that can still be forfeited ("substantially nonvested property") are transferred for services, the recipient may elect to be taxed now on their value minus the price paid, rather than when they vest. The election must be filed no later than 30 days after the transfer, by mail to the IRS, with a copy to the company; a written statement meeting Treas. Reg. § 1.83-2 also works. The form's example restriction is shares forfeited if the holder stops providing services before a set date (irs-f15620-2025).
  - The statute itself, 26 U.S.C. § 83(b): the election cannot be revoked except with the Secretary's consent, and if the shares are later forfeited, no deduction is allowed (usc-83).
- then vs now: [inferred] Thiel wrote when building anything took a team months. Now two people can build a proof of concept in a weekend before agreeing on anything, so the foundation often gets laid after the product exists, when one founder has already done more of the work and the split is harder to agree. Settle ownership, leaving terms and decision rights before the build.
- choose when:
  - if you are about to start with someone -> start with someone you share a history with, and agree on ownership, roles and who decides before building (zero pp. 86–87).
  - if founders receive shares that are forfeited when a founder leaves -> each founder decides on the 83(b) election within 30 days of the transfer; the deadline is set by statute (irs-f15620-2025; usc-83).
  - if an investor asks for a board seat -> keep the board small, three if possible, and choose each member carefully, since even one problem director can jeopardise the company (zero p. 88).
  - if you are tempted to split equally to avoid an argument -> Thiel calls equal shares usually a mistake; either way, expect the split to feel unfair to someone and settle it early (zero p. 91).
  - if the company is outside the US -> [inferred] the 83(b) rule is US federal tax law; other countries treat founder shares differently, so ask a local lawyer.
- niche:
  - If shares covered by the election are later forfeited, no deduction is allowed for the loss (usc-83).
  - Thiel on publishing stakes: a company-wide email listing everyone's ownership "would be like dropping a nuclear bomb on your office" (zero p. 91).
  - If the 30th day falls on a weekend or legal holiday, a postmark on the next working day counts as on time (irs-f15620-2025).
- caution: US-specific and not legal or tax advice: whether the election is worth making depends on the shares' value and price, so have a lawyer or accountant check it. Thiel writes as a venture investor about venture-backed companies.
- evidence:
  - "a startup messed up at its foundation cannot be fixed" [zero p. 85]
  - "A board of three is ideal." [zero p. 88]
  - "An 83(b) election must be filed no later than 30 days after the date the property was transferred." [irs-f15620-2025]
  - "Such election may not be revoked except with the consent of the Secretary." [usc-83]

### company.first-who-then-what
- dial: set the plan, then hire to fill it ↔ get the right people, then decide where to go
- ask: Before adding people (or contractors, or a co-founder), are you hiring the right person or the available one; do you know whom you already need to move or let go; and are your best people on your biggest opportunities or your biggest problems?
- schools:
  - Good to Great (pdf p. 52): the executives who led the transformations "did not first figure out where to drive the bus and then get people to take it there"; they first got the right people on the bus (and the wrong people off), and then decided where to drive. Great vision without great people is irrelevant; Wells Fargo's Dick Cooley built one of the strongest teams in banking before he knew what form deregulation's change would take.
  - Good to Great (pdf pp. 66–70), three practical disciplines for being rigorous rather than ruthless: (1) when in doubt, don't hire, keep looking; Packard's Law says no company can grow revenues consistently faster than its ability to get enough of the right people; (2) when you know you need to make a people change, act: "The moment you feel the need to tightly manage someone, you've made a hiring mistake"; (3) put your best people on your biggest opportunities, not your biggest problems (Philip Morris put its strongest people on international markets while R. J. Reynolds waited for the world to call).
  - Good to Great (pdf pp. 60, 65): rigour applies first at the top; Wells Fargo did fewer big layoffs than Bank of America, and senior management suffered more, in percentage terms, than lower-level staff. The study found no systematic pattern linking executive compensation to the shift from good to great.
  - Good to Great (pdf p. 57): many comparison companies followed a "genius with a thousand helpers" model, a platform for one extraordinary individual that works only as long as the genius stays.
- 2025–2026 evidence: none checked for this card; it rests on Collins's study.
- then vs now: [inferred] A founder with AI tools can postpone hiring longer than ever, which makes Collins's first discipline easier to follow and the "genius with a thousand helpers" model easier to fall into, the helpers now being agents.
- choose when:
  - if you are unsure about a candidate -> do not hire; keep looking (g2g p. 66).
  - if you are spending effort managing someone tightly -> you have made a hiring mistake; act on it (g2g p. 68; company.letting-people-go).
  - if your strongest person is fixing the worst problem -> move them to the biggest opportunity (g2g p. 70).
  - if growth is outrunning the people you can find -> slow the growth or the hiring standard will fall (Packard's Law, g2g p. 66).
- niche:
  - Collins's test for a doubtful person: if they told you they were leaving for an exciting new opportunity, would you be terribly disappointed or secretly relieved? (g2g p. 70).
  - The chapter opens with Ken Kesey: "you're either on the bus or off the bus" (g2g p. 52).
- caution: Collins studied large public companies chosen by past stock returns; a three-person startup applies the disciplines at a much smaller scale.
- evidence:
  - "No company can grow revenues consistently faster than its ability to get enough of the right people to implement that growth and still become a great company." [g2g p. 66]
  - "The moment you feel the need to tightly manage someone, you've made a hiring mistake." [g2g p. 68]

### decide.flywheel-or-doom-loop
- dial: lurch to a new program when results disappoint ↔ keep pushing one consistent direction until momentum builds
- ask: Is the current strategy a flywheel that is turning slowly (each push builds on the last, in one direction, on a plan born of the brutal facts), or a dead end; and is the urge to change direction coming from evidence, or from impatience, a new leader's need to make a mark, or fear of being left behind?
- schools:
  - Good to Great (pdf pp. 188–189): picture pushing a huge flywheel; after many turns in a consistent direction, momentum builds and it breaks through. Asked what one push made it go so fast, you could not answer: "It was all of them added together in an overall accumulation of effort applied in a consistent direction."
  - Good to Great (p. 190): from outside a transformation looks like an overnight success, because the media notices once the flywheel is spinning; Circuit City's first national profile in Forbes (1984) came after more than a decade of rebuilding the team, confronting the facts and testing the warehouse-showroom format from 1974.
  - Good to Great (p. 202): Nucor kept pushing for over two decades to become the most profitable steel company; when the flywheel does the talking, people extrapolate the goal themselves, and the right people want to be part of something that "just flat-out works".
  - Good to Great (pp. 203–204), the doom loop: comparison companies launched programs with fanfare, sought "the single defining action", pushed the flywheel one way, stopped and threw it another way. Warner-Lambert switched between consumer goods and taking on Merck several times from 1979, each CEO undoing his predecessor's program; it went through three major restructurings, cut 20,000 people, and was swallowed by Pfizer. Misguided acquisitions and leaders who undo the previous generation's work were the most common patterns.
  - Good to Great (p. 184): no technology can by itself ignite a shift from good to great; the good-to-great companies responded to the late-1990s technology bubble with "calm equanimity", the mediocre ones with "fearful, frantic reaction".
- 2025–2026 evidence: none checked for this card; it rests on Collins's study.
- then vs now: [inferred] Each new model release is an invitation to lurch, and cheap building makes the new direction easy to start; Collins's test is whether the change continues the same push or throws the flywheel the other way.
- books differ: The Lean Startup counts runway in pivots and says to change direction when results stay flat (company.pivot-or-persevere); Collins finds that frequent changes of direction, each launched with fanfare, are what kept comparison companies from ever building momentum. Both agree the decision should come from confronting the facts; they differ on how long a flat stretch to tolerate. This card does not resolve it.
- choose when:
  - if each push is building on the last and the facts support the plan -> keep pushing; breakthrough comes from accumulation (g2g p. 189).
  - if the new direction is mainly a response to someone else's success or a new technology -> treat it as a doom-loop warning (g2g pp. 184, 203).
  - if a new leader or adviser wants to restart with their own program -> ask what momentum it would undo (g2g p. 204).
- niche:
  - Warner-Lambert, while aiming to beat Merck, spent three times as much on consumer-goods advertising as on R&D (g2g p. 203).
  - Ken Iverson in 1975: "if we just keep doing what we're doing, there's no reason why we can't become number one" (g2g p. 202).
- caution: Collins's sample is chosen by past returns and his flywheel is reconstructed after the fact; a flywheel and a dead end can look the same from inside for years.
- evidence:
  - "It was all of them added together in an overall accumulation of effort applied in a consistent direction." [g2g p. 189]
  - "They sought the single defining action, the grand program, the one killer innovation, the miracle moment" [g2g p. 203]
