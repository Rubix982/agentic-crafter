# Company & product, batch 4: what not to build, raise or bootstrap

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: zero, pmba, hard (as in core.md and money-and-people.md); goal: Eliyahu M. Goldratt, *The Goal* (3rd revised edition; the user's file is named "Theory Of Constraints"); koch: Richard Koch, *The 80/20 Principle*.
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
