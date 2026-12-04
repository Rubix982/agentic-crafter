# Company & product, batch 3: pricing, pivot or persevere, first hires

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: lean, zero (as in core.md); pmba: Josh Kaufman, *The Personal MBA* (2010); hard: Ben Horowitz, *The Hard Thing About Hard Things* (2014). Both from the user's library.
- Cases, fetched 2026-12-04, cited as whole articles:
  - fin-facts: Fin (formerly Intercom), "Facts about Fin", the company's own fact page, https://fin.ai/ai-instructions. Self-reported.
  - cursor-pricing-2025: Cursor, "Clarifying our pricing" (Michael Truell, 4 July 2025), https://cursor.com/blog/june-2025-pricing.
  - tc-melius: TechCrunch, "Ex-Ramp engineers raise $20M for platform Melius after scrapping their first product" (6 October 2026), https://techcrunch.com/2026/10/06/ex-ramp-engineers-raise-20m-for-platform-melius-after-scrapping-their-first-product/.
  - tc-fde-2026: TechCrunch, "Forward-deployed engineers are the AI industry's latest talent obsession" (30 July 2026), https://techcrunch.com/2026/07/30/forward-deployed-engineers-are-the-ai-industrys-latest-talent-obsession/.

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
  - Fin (formerly Intercom, founded 2011): its AI agent is priced per outcome, "starting at $0.99 per resolution"; the company reports more than 12,000 customers, over 2 million resolutions a week and an average resolution rate of 76% (fin-facts, self-reported). The company took the name of the agent it prices by outcome. Fits value comparison: the buyer pays for the unit it already counts, a resolved conversation. [inferred]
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
  - "the hardest requests cost an order of magnitude more than simple ones" [cursor-pricing-2025]
  - "Our recent pricing changes for individual plans were not communicated clearly, and we take full responsibility." [cursor-pricing-2025]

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
  - if the code is cheap to rebuild -> do not let the existing code be the reason to persevere. [inferred]
  - if the business is failing but something you built works -> consider selling the business and keeping the asset (hard p. 36).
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
