# Company & product, batch 4: what not to build, raise or bootstrap

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: zero, pmba, hard (as in core.md and money-and-people.md); goal: Eliyahu M. Goldratt, *The Goal* (3rd revised edition; the user's file is named "Theory Of Constraints"); koch: Richard Koch, *The 80/20 Principle*.
- Added R-145: g2g: Jim Collins, *Good to Great* (2001), from the user's library, cited by PDF page (as in deciding.md).
- Added R-127, fetched 2026-12-04: yc-safe-guide: Y Combinator, "Post-Money Safe User Guide" (PDF linked from https://www.ycombinator.com/documents), cited as a whole document.
- Cases, fetched 2026-12-04, cited as whole articles:
  - tc-ai-graveyard: TechCrunch, "The AI graveyard: a running list of projects and startups that didn't make it" (14 November 2026), https://techcrunch.com/2026/11/14/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/.
  - tc-base44: TechCrunch, "6-month-old, solo-owned vibe coder Base44 sells to Wix for $80M cash" (18 June 2025), https://techcrunch.com/2025/06/18/6-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash.
  - wix-base44: Wix press release on the Base44 acquisition (June 2025), https://www.wix.com/press-room/home/post/wix-further-expands-into-vibe-coding-with-acquisition-of-base44-a-hyper-growth-startup-that-simplif.
  - wiki-thinking-machines: Wikipedia, "Thinking Machines Lab", https://en.wikipedia.org/wiki/Thinking_Machines_Lab.

The warning in core.md applies to every case here: funding is a bet by investors, not evidence that the approach works, and most figures are self-reported.

### company.what-not-to-build
- dial: build only what relieves the constraint ↔ build everything you can
- ask: Now that building is cheap, what should you leave out: work that is not the constraint, products and customers that cost more than they bring, and features a platform you depend on is likely to add?
- schools:
  - The Goal (pdf pp. 309–310): five focusing steps: identify the constraint, decide how to exploit it, subordinate everything else to that decision, elevate it, and start again when it breaks. A chain's strength is its weakest link, so improving any other link adds nothing. At Alex Rogo's plant the constraint moved from two machines to the material release system and then to the market itself.
  - The Goal (pdf pp. 316–317, 343): once a constraint breaks, the rules built to relieve it become the next constraint; here that took "less than one month". The real constraints were policies, not machines.
  - The 80/20 Principle (pdf pp. 101–104, 110–111): complexity, not scale, lowers returns. By the 50/5 Principle, half of a company's customers, products, components and suppliers add less than 5% of revenue and profit. At Corning, the bottom half of products made losses; cutting them reduced engineering capacity by 25%, and the simpler operation restored profits. Managers keep complexity because they find it interesting.
  - The two books disagree. Koch says find the profitable fifth and drop the rest. In The Goal (pdf p. 309), the 80/20 rule is a habit of the "cost world": in the throughput world one link, the constraint, sets the result.
- 2026 cases:
  - Relay: an AI workflow automation tool built as an alternative to Zapier, shut down in August 2026 after five years, as OpenAI, Google and other platforms built similar automation into their own tools (tc-ai-graveyard).
  - Huxe: an AI audio app built by former developers of Google's NotebookLM, shut down in May 2026, partly because larger platforms such as Spotify began offering similar experiences to their existing audiences (tc-ai-graveyard).
  - Both show a kind of "not to build" the books do not name: a product whose whole value is a feature that a larger platform, already in front of the same users, can add. [inferred]
- then vs now: [inferred] Goldratt's plant is the story of AI-built companies: once building gets cheap, building stops being the constraint and the market becomes one, so more features add nothing (see company.distribution, where Polsia's founder says distribution is no longer an afterthought). Koch's cost of complexity still applies to code that is cheap to write but not to keep (see style.build-for-now in the coding-styles brain).
- choose when:
  - if engineering is not the slowest step (finding customers, selling or onboarding is) -> stop adding features and put the time on the constraint (goal p. 310).
  - if half the products, plans or customers bring little revenue -> cost them fully, including support and the time they take; they are the first candidates to drop (koch p. 110).
  - if the product's core is a feature a model provider or a large platform could add -> make sure the business rests on something they will not build: data, a workflow, a market they do not serve. [inferred]
  - if you just removed a bottleneck -> look again at the rules and tools you created for it (goal p. 317).
- niche:
  - The constraint can move outside the company, to the market (goal p. 310).
  - Inertia: the rules that broke one constraint become the next in under a month (goal p. 317).
  - The real constraints were policies, not machines (goal p. 343).
  - The 50/5 Principle, and Corning's 25% of engineering freed by dropping products (koch p. 110).
  - Goldratt files the 80/20 rule under the cost world he rejects (goal p. 309).
- caution: the shutdown cases come from one running list chosen by a news site; each closure had several causes.
- evidence:
  - "Subordinate everything else to the above decision." [goal p. 310]
  - "it is very dangerous to extrapolate from the past" [goal p. 317]
  - "The real constraints, even in our plant, were not the machines, they were the policies." [goal p. 343]
  - "The problem is not extra scale, but extra complexity" [koch p. 104]
  - "Getting rid of the low-volume (and negative value) 50 per cent of items is the key to reducing complexity." [koch p. 110]
  - "struggled to hold on to a reason to exist as a stand-alone product" [tc-ai-graveyard]

### company.raise-or-bootstrap
- dial: bootstrap from revenue ↔ raise outside money
- ask: Does the business need money for something it could not do any other way, and what does taking that money commit you to?
- schools:
  - The Personal MBA (pdf pp. 192–196): a hierarchy of funding, from personal cash and credit through loans and angels up to venture capital and public offerings; each step up brings more money and costs more control. Investors add communication overhead and can remove founders. Funding is "rocket fuel": it speeds up a business that already points the right way, and makes one with structural problems explode. Bootstrap as far as you can, and take funding only for what you could not do otherwise.
  - Zero to One (pdf pp. 66–67): venture returns follow a power law. The best investment in a successful fund returns as much as all the others combined, so a venture capitalist should only back companies that could return the whole fund.
  - The Hard Thing About Hard Things (pdf pp. 23–24): "look for a market of one", since a round needs only one investor to say yes. In late 2000 Loudcloud went from the hottest startup in Silicon Valley to unfundable in six months, and went public because the private market had shut while the public one was still slightly open.
- 2026 cases:
  - Base44 (2025): a solo-owned, bootstrapped vibe-coding app that began as a side project. Six months later it had 250,000 users and, by the founder's account, $189,000 of profit in May 2025 after model costs. It sold to Wix in June 2025 for about $80 million plus earn-outs through 2029, including $25 million of retention payments to its eight employees (tc-base44; wix-base44). The founder sold rather than raise because "the scale and volume we need is not something we can organically grow into". This fits Kaufman: bootstrap until the next step needs resources you cannot earn in time. The step taken was a sale, not a round. [inferred]
  - Thinking Machines Lab (2025–2026): founded in February 2025, it raised about $2 billion at a $12 billion valuation by July 2025, before releasing anything. Its first product, a fine-tuning API, came in October 2025, and an open-weights model in July 2026 (wiki-thinking-machines). This is Kaufman's other case, a business that needs capital no early revenue could supply (his example is a billion-dollar production line; here it is training compute). [inferred]
  - Y Combinator's Winter 2026 batch reached revenue on founders' own resources before raising, and Polsia raised $30 million with no employees (both in core.md).
- then vs now: [inferred] The books' rule still holds: raise when the product needs capital you cannot earn first, and bootstrap when it does not. The line has moved. A product built on other companies' models can now charge, and even profit, with a handful of people, so the unfunded path goes further than in 2010–2014, and founders raise later, on revenue, or sell instead. Horowitz's six months from hottest to unfundable is the risk on the other side: the record rounds of 2025–2026 are a window, not a constant.
- choose when:
  - if the product needs capital that no early revenue can cover (training models, hardware, regulated build-outs) -> raise, and accept the loss of control and the expectation of a fund-sized outcome that come with it (pmba p. 192; zero p. 67).
  - if the product runs on others' models and can charge from the first weeks -> bootstrap until a specific step needs money you cannot earn in time (pmba p. 196).
  - if the business could be a very good outcome but not one that returns a venture fund -> venture money is the wrong kind; Thiel's rule says what such investors need. [inferred]
  - if investors are eager now -> treat it as a window that can close within months (hard p. 24).
- niche:
  - Funding as rocket fuel, which also makes a broken business explode faster (pmba p. 192).
  - Investors add communication overhead and slow decisions (pmba p. 195).
  - The "market of one" rule for private rounds (hard p. 23).
  - Hottest startup to unfundable in six months (hard p. 24).
- caution: Base44's profit is founder-reported; Thinking Machines' valuation was set before any product; both are single cases chosen because they made news.
- evidence:
  - "Funding is the business equivalent of rocket fuel." [pmba p. 192]
  - "If you accept Funding, make sure that you use it to do things that you couldn’t do any other way." [pmba p. 196]
  - "only invest in companies that have the potential to return the value of the entire fund" [zero p. 67]
  - "Look for a market of one. You only need one investor to say yes" [hard p. 23]
  - "We’d gone from being the hottest startup in Silicon Valley to unfundable in six months." [hard p. 24]
  - "the scale and volume we need is not something we can organically grow into" [tc-base44]
  - "initial consideration of approximately $80 million plus additional earn-out payments paid through 2029" [wix-base44]
  - "raising $2 billion at a valuation of $12 billion overall" [wiki-thinking-machines]

### company.raising-with-safes
- dial: raise on SAFEs piece by piece ↔ price a round
- ask: If the first money comes in on SAFEs, how much of the company does each one sell (the money divided by its post-money valuation cap), what do several SAFEs at different caps add up to, and what will pro rata rights and the priced round take on top of that?
- schools:
  - Y Combinator, SAFE User Guide: YC introduced the original safe in late 2013 to replace convertible notes. A safe has no maturity date and no interest, so no time or money goes on extending maturities, and founders and investors usually negotiate only the valuation cap.
  - YC on the 2018 change: the safe became post-money because seed rounds raised on safes had become independent rounds giving multi-year runways rather than short bridges to a priced round; the biggest advantage is that the ownership sold is immediately transparent and calculable for both founder and investor.
  - YC's arithmetic: ownership sold is the money raised divided by the post-money valuation cap. Targeting $1 million for 15% means a cap of about $6.7 million; raising $500k at a $5.5 million cap and $500k at $8.3 million sells about 9% plus 6%, about 15%.
  - YC: safes are not diluted by each other, but they are diluted by the new money in the priced round; the cap is "post" the option pool that existed before that round, not the new or enlarged pool created in it. The default pro rata right was removed and moved to an optional side letter, which works only with capped safes. Mixing pre-money and post-money safes creates cap table uncertainty, so keep an accurate cap table.
- 2025–2026 evidence: none checked. Carta publishes pre-seed data on how SAFEs and caps are used, but its pages refused a plain fetch (403), so no figure from it is used here.
- then vs now: [inferred] YC's 2018 change assumed safes fund an independent seed round with a long runway. When building costs less, founders can raise smaller amounts on several safes over time, which is the case where adding up each safe's share matters most.
- choose when:
  - if you know how much of the company you will sell -> divide the amount by that share to get the post-money cap, and quote both: "$1 million at $6.7 million post" (yc-safe-guide).
  - if you raise in pieces at different caps -> add each piece's amount divided by its cap; the total is the share sold before the priced round (yc-safe-guide).
  - if investors ask for pro rata rights -> they come in a side letter; estimate their future dilution with the guide's formula before granting them widely, and consider a minimum investment to qualify (yc-safe-guide).
  - if the priced round's valuation comes in below or close to the cap -> the safes may convert into more than the estimated ownership (yc-safe-guide).
  - if you already have many pre-money safes -> mixing in post-money ones needs careful cap table modelling; YC's simplest route is to keep using the pre-money template (yc-safe-guide).
- niche:
  - The pro rata side letter cannot be used with uncapped safes, because pro rata ownership is calculated from the cap (yc-safe-guide).
  - Safes also come in discount and MFN ("most favored nation") versions, described in the guide's appendix (yc-safe-guide).
- caution: US-specific and not legal or financial advice. YC wrote both the safe and the guide, which argue for its own instrument; have a lawyer check any document before signing.
- evidence:
  - "The biggest advantage of the post-money safe is that the amount of ownership sold is immediately transparent and calculable for both the founder and the investor." [yc-safe-guide]
  - "while the safes are not diluted by each other, the safes will be diluted by the new money raised in the Equity Financing" [yc-safe-guide]

### company.sell-or-keep-going
- dial: sell when a good offer comes ↔ stay independent to own a much larger market
- ask: When an offer arrives for the company, is the market really more than ten times bigger than what has been captured so far, are you likely to be number one in it (and what is the market, really, and who will the competitors be), what kind of acquisition is it, and are personal finances or unspoken promises to the team pushing the decision?
- schools:
  - The Hard Thing About Hard Things (p. 212): three kinds of technology acquisition: talent or technology (typically $5 million to $50 million), product, sold through the buyer's own channels ($25 million to $250 million), and business, valued on revenue and earnings and possibly very large. Horowitz's advice applies mostly to business acquisitions.
  - The Hard Thing (p. 213), the rule of thumb: if you are very early in a very large market and have a good chance of being number one, stay independent, because nobody can give you that much forward credit. Google turned down offers of more than $1 billion because its market was bigger than all its buyers'; Pointcast turned down billion-dollar offers, then flaws in its product architecture made customers switch it off, its market collapsed, and it sold for a relatively tiny amount. Ask whether the market is more than an order of magnitude bigger than exploited so far and whether you will be number one; if either answer is no, consider selling. Defining the market is the hard part (was Google in search or portals?).
  - The Hard Thing (pp. 214–215), Opsware: with under fifty customers and at least ten thousand targets, nobody would pay the forward credit; later, with BMC set to buy either Opsware or BladeLogic, the market being subsumed into a larger one and virtualisation forcing a new R&D race, Opsware ran a short process, got offers from eleven companies, judged the price a local maximum above what it could reach in three to five years, and sold to Hewlett-Packard for $1.65 billion.
  - The Hard Thing (pp. 215–216), the emotional part: mute both "stay the course" and "sell the thing"; once the company has a real business and is an attractive target, pay the CEO a market salary so the decision is not driven by personal finances; and when employees ask whether the company is for sale, explain the rule (a very large market with a good chance of being number one means staying independent) rather than saying "not for sale".
- 2025–2026 evidence: Base44, a six-month-old solo-owned company, sold to Wix for $80 million in cash in June 2025 (tc-base44; see company.raise-or-bootstrap).
- then vs now: [inferred] Talent-and-technology deals now reach small AI companies within months of founding, so Horowitz's first question matters early: is this offer for the people and code, or for a business in a market much bigger than today's?
- choose when:
  - if you are early in a market at least ten times larger than captured so far, with a real chance to lead -> stay independent; buyers cannot pay for that future (hard p. 213).
  - if either the market or your lead is in doubt -> consider selling, and if you do, run a short process with several buyers to find the price (hard pp. 213–215).
  - if your own salary is pushing you to sell -> fix the salary first, once the company is a business (hard p. 215).
  - if employees ask whether you will sell -> give them the rule, not a promise (hard p. 216).
- niche:
  - Horowitz notes big companies rarely succeed with small acquisitions, because much of the value is a sales method they cannot absorb (hard p. 214).
  - Pointcast's own product execution caused its market to shrink (hard p. 213).
- caution: Two sellers' and one non-seller's stories told after the fact by one of the sellers; the market-size judgement it rests on is exactly the part that is hard to know in advance.
- evidence:
  - "nobody will be able to afford to pay what you are worth, because nobody can give you that much forward credit" [hard p. 213]
  - "I sold the company to Hewlett-Packard for $1.65 billion" [hard p. 215]
  - "6-month-old, solo-owned vibe coder Base44 sells to Wix for $80M cash" [tc-base44]

### company.hedgehog-concept
- dial: chase every opportunity for growth ↔ one simple concept at the intersection of three circles
- ask: What can this company be the best in the world at (and, as important, what can it not be the best at), what single "profit per X" drives its economics, and what are the people in it deeply passionate about; and is there one simple concept at the intersection that every decision can be checked against?
- schools:
  - Good to Great (pdf pp. 105–107): Isaiah Berlin's foxes pursue many ends at once; hedgehogs simplify a complex world into one organising idea. The leaders of the good-to-great companies were hedgehogs; the comparison companies' leaders tended to be foxes, "scattered, diffused, and inconsistent".
  - Good to Great (pp. 107–110), Walgreens and Eckerd: Walgreens' concept was "the best, most convenient drugstores, with high profit per customer visit"; it closed good stores to open great corner ones and clustered nine stores within a mile in downtown San Francisco. Eckerd bought clumps of stores with no unifying theme and a home video business that lost $31 million; from identical revenues of $1.7 billion that year, Walgreens grew to over twice Eckerd's revenue in ten years, and Eckerd later ceased to exist as an independent company.
  - Good to Great (pp. 111–112), the three circles: what you can be the best in the world at, a standard well beyond core competence; what drives your economic engine, in particular the single denominator, profit per X (cash flow per X in the social sector); and what you are deeply passionate about, to be discovered rather than stimulated. Wells Fargo chose profit per employee once deregulation made banking a commodity; Nucor, profit per ton of finished steel.
  - Good to Great (p. 131): it took the good-to-great companies about four years on average to clarify their Hedgehog Concepts; it is an iterative process, best run through "the Council", a group of the right people debating vital decisions guided by the three circles and the brutal facts.
- 2025–2026 evidence: none checked for this card; it rests on Collins's study.
- then vs now: [inferred] Cheap building makes the fox's strategy (many products, many markets) cheap to start and expensive to sustain; the first circle (best in the world at, not merely competent at) is the one an AI-equipped founder is most tempted to skip.
- choose when:
  - if a new opportunity does not fit the concept -> leave it, as Walgreens pruned what did not fit (g2g pp. 108–109; company.what-not-to-build).
  - if you cannot name your profit per X -> work it out before choosing the next feature; it says which growth actually helps (g2g p. 112).
  - if you are only competent at your core business -> it cannot be the basis of the concept; look for what you can be best at (g2g p. 111).
- niche:
  - Cork Walgreen's summary of the strategy: "Look, it just wasn't that complicated! Once we understood the concept, we just moved straight ahead." (g2g p. 107).
  - Collins's team found both groups had strategies and spent similar effort on planning; the difference was a simple concept from deep understanding (g2g pp. 110–111).
- caution: Collins's companies were chosen by past stock returns, and the three circles are a framework drawn from a retrospective study, not a tested prediction; [inferred] some of the companies declined after the book was published, which a retrospective study cannot show.
- evidence:
  - "the best, most convenient drugstores, with high profit per customer visit" [g2g p. 107]
  - "It took about four years on average for the good-to-great companies to clarify their Hedgehog Concepts." [g2g p. 131]
