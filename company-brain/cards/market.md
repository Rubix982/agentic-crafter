# Company & product, batch 2: first customers and distribution

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: zero, lean (as in core.md); chasm: Geoffrey A. Moore, *Crossing the Chasm* (user's copy).
- Cases, fetched 2026-12-03, cited as whole articles:
  - wiki-harvey: Wikipedia, "Harvey (software)", https://en.wikipedia.org/wiki/Harvey_(software).
  - cnbc-harvey: CNBC, "Legal AI startup Harvey valued at $11 billion in funding round" (25 March 2026), https://www.cnbc.com/2026/03/25/legal-ai-startup-harvey-raises-200-million-at-11-billion-valuation.html.
  - harvey-2026-09: Harvey, "Harvey Raises $550M at a $15.5B Valuation" (9 September 2026), https://www.harvey.ai/blog/harvey-raises-dollar550m-at-a-dollar155b-valuation-to-help-legal-teams-own-their-intelligence.
  - businesscloud-lovable: BusinessCloud, "Lovable: The $13bn power of word of mouth" (opinion, 2026), https://businesscloud.co.uk/opinion/lovable-the-13bn-power-of-word-of-mouth/.
  - gtm-polsia, wiki-lovable: as in core.md.

The warning in core.md applies to every case here: funding is a bet by investors, not evidence that the approach works.

### company.first-customers
- dial: one narrow segment first ↔ everyone at once
- ask: Which customers come first: a small segment you can win completely and that will vouch for you to the next one, or a broad market from day one?
- schools:
  - Crossing the Chasm (pdf pp. 26, 41): early adopters buy on vision without references, but the pragmatist majority "want to see well-established references before investing substantially". The first users are a beachhead: a source of references and a test bed for fixing the product.
  - Zero to One (pdf p. 44): start with a very small market and dominate it; "if you think your initial market might be too big, it almost certainly is". Small does not mean nonexistent: PayPal's first product targeted a market that barely existed.
- 2026 cases:
  - Harvey (legal AI): founded in 2022 by a litigator and an AI researcher; its first known deployment was a trial at the law firm Allen & Overy, announced in February 2023, in which 3,500 lawyers used it; other large law firms and PwC followed; hiring "Big Law" attorneys into product and sales is credited as a major factor in its success (wiki-harvey). It reached $190M annual recurring revenue by January 2026, raised $200M at $11B in March 2026 (cnbc-harvey) and $550M at $15.5B in September 2026 (harvey-2026-09). Fits the advice closely: one elite segment, a famous first reference, and domain experts selling to their peers. [inferred]
- then vs now: [inferred] The beachhead advice has held for companies selling to cautious professional buyers. What changed is the speed at which a reference customer can be won once a capability jump makes the product obviously useful in a trial.
- choose when:
  - if your buyers are cautious professionals (law, medicine, finance, enterprise IT) -> win one recognisable reference in one segment, and put people from that profession on the team that sells (chasm p. 26). [inferred: the staffing advice comes from the Harvey case]
  - if your users can try the product alone in minutes -> the segment can be wider, but see company.distribution.
  - if your first market seems large -> it is probably too large to dominate (zero p. 44).
- niche:
  - Pragmatists want references from people like them; early adopters do not, which is why the first segment's names matter more than its revenue (chasm p. 26).
  - Thiel's warning that "small" must still exist, from PayPal's first product (zero p. 44).
- evidence:
  - "They want to see well-established references before investing substantially." [chasm p. 26]
  - "If you think your initial market might be too big, it almost certainly is." [zero p. 44]
  - "3,500 lawyers had used Harvey" [wiki-harvey]

### company.distribution
- dial: plan distribution from day one ↔ let the product spread
- ask: How will people find and adopt the product: is there one channel that works, and is it built into the product or added afterwards?
- schools:
  - Zero to One (pdf p. 107): "poor sales rather than bad product is the most common cause of failure"; adding virality "as an afterthought" does not work; "if you can get just one distribution channel to work, you have a great business".
  - Zero to One (pdf p. 18, PayPal): paying users $10 to join and $10 per referral bought the first critical mass, after advertising proved too ineffective for the cost.
  - The Lean Startup: three engines of growth (sticky, viral, paid); choose one and measure it.
- 2026 cases:
  - Lovable: its co-founder wrote that "the growth of Lovable hinged on word of mouth"; people "had a way to act on their creative ideas, and they told other people about it" (businesscloud-lovable). The product makes shareable things (60 million projects drawing 900 million monthly visitors at the time of the August 2026 round, wiki-lovable), so its viral channel is built into what users make. [inferred]
  - Harvey: enterprise selling through former Big Law attorneys (wiki-harvey), and in 2026 consumer-style brand marketing: a partnership with the actor who played Harvey Specter in Suits (February 2026) and sports sponsorships (May 2026) (wiki-harvey).
  - Polsia: its founder lists "why distribution isn't an afterthought anymore" among the lessons of running a company alone with AI (gtm-polsia).
- then vs now: [inferred] Thiel's rule held: each case has one main channel, chosen on purpose. What moved is that for tools whose output is public (apps, sites), the product itself is the channel, so the virality is designed in rather than added afterwards.
- choose when:
  - if what users make with the product is seen by others -> design the shared output as the channel; measure how many new users each shared item brings. [inferred]
  - if the buyer is a cautious professional -> sell through people from their profession (see company.first-customers).
  - if no channel works yet -> make one work before adding a second (zero p. 107).
- niche:
  - "Just one" channel is enough, and spreading effort across several is how companies fail (zero p. 107).
  - PayPal bought its first users directly, $10 at a time, when advertising failed (zero p. 18).
- evidence:
  - "poor sales rather than bad product is the most common cause of failure" [zero p. 107]
  - "The growth of Lovable hinged on word of mouth." [businesscloud-lovable]
  - "Why distribution isn’t an afterthought anymore" [gtm-polsia]
