# Company & product, batch 2: first customers and distribution

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: zero, lean (as in core.md); chasm: Geoffrey A. Moore, *Crossing the Chasm* (user's copy).
- Added R-190, fetched 2026-12-05, cited as whole documents: gu-technology-2021: Grace Gu (Boston College), "Technology and Disintermediation in Online Marketplaces", preliminary draft (2021), hosted by the Wharton Mack Institute, https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2021/03/Gu-Grace_Technology-and-Disintermediation-in-Online-Marketplaces.pdf; wonderly-pricing (as in focus-and-money.md). Gu and Zhu's "Trust and Disintermediation" (Management Science, 2021) is described through Gu (2021): its HBS working paper and the Harvard repository copy refused plain downloads (403).
- Cases, fetched 2026-12-03, cited as whole articles:
  - wiki-harvey: Wikipedia, "Harvey (software)", https://en.wikipedia.org/wiki/Harvey_(software).
  - cnbc-harvey: CNBC, "Legal AI startup Harvey valued at $11 billion in funding round" (25 March 2026), https://www.cnbc.com/2026/03/25/legal-ai-startup-harvey-raises-200-million-at-11-billion-valuation.html.
  - harvey-2026-09: Harvey, "Harvey Raises $550M at a $15.5B Valuation" (9 September 2026), https://www.harvey.ai/blog/harvey-raises-dollar550m-at-a-dollar155b-valuation-to-help-legal-teams-own-their-intelligence.
  - businesscloud-lovable: BusinessCloud, "Lovable: The $13bn power of word of mouth" (opinion, 2026), https://businesscloud.co.uk/opinion/lovable-the-13bn-power-of-word-of-mouth/.
  - gtm-polsia, wiki-lovable: as in core.md.
- Added R-122, fetched 2026-12-04: pg-dont-scale-2013: Paul Graham, "Do Things that Don't Scale" (July 2013), https://paulgraham.com/ds.html; tc-fde-2026: as in money-and-people.md.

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
  - The Lean Startup (pdf pp. 203–214): engines of growth give a startup a small set of numbers to focus on. Sticky: growth depends on keeping customers; track the churn rate, the share of customers in a period who stop engaging, since the rate of compounding is the natural growth rate minus the churn rate (one startup gaining 39% new customers a period but keeping only 61% compounded at almost zero, so its fix was retention, not more marketing). Viral: growth as a side effect of normal use, like Hotmail's "P.S. Get your free e-mail at Hotmail" (12 million subscribers within eighteen months); its speed is the viral coefficient, the new customers each new customer brings, and above 1.0 growth is exponential while at 0.1 it fizzles. Paid: lifetime value must exceed the cost of acquiring a customer, and the margin sets the speed; competitors bid acquisition costs up, so lasting paid growth needs an unusual ability to make money from some group of customers. Successful startups usually focus on one engine at a time, and every engine eventually runs out of gas.
- 2026 cases:
  - Lovable: its co-founder wrote that "the growth of Lovable hinged on word of mouth"; people "had a way to act on their creative ideas, and they told other people about it" (businesscloud-lovable). The product makes shareable things (60 million projects drawing 900 million monthly visitors at the time of the August 2026 round, wiki-lovable), so its viral channel is built into what users make. [inferred]
  - Harvey: enterprise selling through former Big Law attorneys (wiki-harvey), and in 2026 consumer-style brand marketing: a partnership with the actor who played Harvey Specter in Suits (February 2026) and sports sponsorships (May 2026) (wiki-harvey).
  - Polsia: its founder lists "why distribution isn't an afterthought anymore" among the lessons of running a company alone with AI (gtm-polsia).
- then vs now: [inferred] Thiel's rule held: each case has one main channel, chosen on purpose. What moved is that for tools whose output is public (apps, sites), the product itself is the channel, so the virality is designed in rather than added afterwards.
- choose when:
  - if what users make with the product is seen by others -> design the shared output as the channel; measure how many new users each shared item brings. [inferred]
  - if the buyer is a cautious professional -> sell through people from their profession (see company.first-customers).
  - if no channel works yet -> make one work before adding a second (zero p. 107).
  - if growth has stalled while new customers keep arriving -> model it as the sticky engine and work on keeping customers before buying more acquisition (lean pp. 204–205).
  - if the product is meant to spread through use -> measure the viral coefficient; Ries treats 0.9 or more as on the verge of success (lean pp. 207, 213).
  - if growth is bought (ads, a sales team, foot traffic) -> know lifetime value and the full cost of acquiring a customer; growth lasts only while the margin between them stays positive (lean pp. 210–211).
- niche:
  - "Just one" channel is enough, and spreading effort across several is how companies fail (zero p. 107).
  - PayPal bought its first users directly, $10 at a time, when advertising failed (zero p. 18).
- evidence:
  - "poor sales rather than bad product is the most common cause of failure" [zero p. 107]
  - "The growth of Lovable hinged on word of mouth." [businesscloud-lovable]
  - "Why distribution isn’t an afterthought anymore" [gtm-polsia]
  - "if the rate of new customer acquisition exceeds the churn rate, the product will grow" [lean p. 204]

### company.do-things-that-dont-scale
- dial: build the scalable system and wait ↔ get and serve the first users by hand
- ask: Who will go and get the first users one at a time, set them up in person, make them unusually happy, and do by hand the parts the software does not do yet; and at what point does the manual work become the bottleneck that tells you what to automate?
- schools:
  - Graham, "Do Things that Don't Scale" (2013): the most common unscalable thing founders must do is recruit users manually; nearly all startups have to, and you cannot wait for users to come. Stripe's "Collison installation": when someone agreed to try it, the founders said "Right then, give me your laptop" and set them up on the spot. Airbnb went door to door in New York recruiting hosts and helping existing ones improve their listings.
  - Graham: almost all startups are fragile at first; Airbnb's early survival came down to about 30 days of going out and engaging with users in person. Founders underestimate compound growth: measure weekly growth, and 100 users growing 10% a week becomes large. Make the first users insanely happy: Wufoo sent each new user a hand-written thank-you note for as long as it could.
  - Graham: for business software, pick a single user and act as their consultant, tweaking until you fit their needs; or be the software, doing by hand what you will automate later (Stripe's "instant" merchant accounts were set up manually behind the scenes), then automate the bottlenecks. Start in a deliberately narrow market (Facebook began as Harvard-only). Hardware founders can "pull a Meraki": Pebble assembled its first several hundred watches. A big launch or a big partner is no substitute for the effort.
  - The Lean Startup (pdf pp. 101–104): the concierge MVP. Food on the Table's CEO and head of product served one customer in person each week, choosing recipes and building her shopping list by hand, and collected a $9.95 check; they added customers one at a time and automated only when they were too busy to take more. The personal service is a learning activity to test the growth model, not the product.
- 2025–2026 evidence:
  - TechCrunch (30 July 2026), reporting a Christian & Timbers study: forward-deployed engineers, who work inside client organisations to build and deploy software or AI models, a role Palantir invented, number roughly 17,000 in the US, and demand for them is projected to surge by 2,100% by the end of 2026 (tc-fde-2026).
- then vs now: [inferred] Graham's manual work was partly forced by slow building; now the product can be built in days, so the unscalable part moves almost entirely to recruiting, onboarding and understanding users, and AI companies selling to enterprises have made it a job title (the forward-deployed engineer). A solo founder who can build fast is the person most tempted to skip it.
- choose when:
  - if the product is built and users are not arriving -> go and get them one by one, and set them up yourself in the first conversation (pg-dont-scale-2013).
  - if it is business software -> build for a single user as if you were their consultant until it fits, then look for others like them (pg-dont-scale-2013).
  - if a part of the product would take weeks to automate -> do it by hand for the first customers and automate only the bottleneck once you are too busy to take more (pg-dont-scale-2013; lean p. 103).
  - if the numbers look too small to matter -> track weekly growth rate rather than totals; 10% a week compounds (pg-dont-scale-2013; company.is-it-working for cohorts).
  - if the plan is a launch or a partnership -> treat it as suspect unless the founders also do the laborious recruiting (pg-dont-scale-2013).
- niche:
  - Graham: Viaweb's founders built online stores for merchants who would not build them, and learned how the software felt to use (pg-dont-scale-2013).
  - Ries: a concierge MVP often disproves the growth model even when it is profitable, which is how companies avoid settling for a small business when a pivot would grow (lean p. 104).
  - Pebble's founder said one thing he learned from assembling watches was "how valuable it was to source good screws" (pg-dont-scale-2013).
- caution: Graham's examples are Y Combinator companies he funded and describes himself; Food on the Table is told by Ries; the forward-deployed engineer figures come from a search firm's study reported by TechCrunch, not from audited data.
- evidence:
  - "The most common unscalable thing founders have to do at the start is to recruit users manually." [pg-dont-scale-2013]
  - "Each week they would hand her—in person—a prepared packet containing a shopping list and relevant recipes" [lean p. 103]
  - "projects demand for these specialists to surge by 2,100% by the end of the year" [tc-fde-2026]

### company.positioning
- dial: say everything the product can do ↔ claim one position for one segment
- ask: Can you say in two sentences who the product is for, what they use today and why it fails them, what category the product belongs to, and what you have built that the obvious alternative has not; and can you deliver the whole product that buyer needs, with partners if necessary?
- schools:
  - Crossing the Chasm (pdf pp. 130–131), the elevator test: can you explain the product in the time it takes to ride up in an elevator? If not, the claim cannot spread by word of mouth, marketing materials and R&D both drift "all over the map", and partners and investors cannot tell what you are aiming at.
  - Crossing the Chasm (pdf pp. 131–132), the claim: "For (target customers, beachhead segment only) who are dissatisfied with (the current market alternative), our product is a (new product category) that provides (key problem-solving capability). Unlike (the product alternative), we have assembled (key whole product features for your specific application)." What matters is what you give up: Silicon Graphics left out everything its workstation could do except film editing. The market alternative and the product alternative let the listener triangulate the new position; positioning "is not about hype". The statement is not the ad's tag line but what keeps the ads on strategy.
  - Crossing the Chasm (pdf pp. 129–130): customers cannot know what to expect or pay until they can place the product in a comparative context, so pragmatists need a competitive set with a market leader in it; positioning is a process of claim, evidence, communication, and feedback and adjustment, revisited as competitors poke holes.
  - Crossing the Chasm (pdf pp. 89–91): the whole product is one of four show-stoppers for a beachhead: can you, with partners and allies, field a complete solution to the buyer's compelling reason to buy within about three months? Target one beachhead only; the best scenarios are usually "whole product challenged", and that difficulty becomes your barrier to entry.
- 2025–2026 evidence: none checked for this card; the AI-era cases elsewhere in the brain (company.compete-or-avoid, company.first-customers) bear on which segment, not on the wording.
- then vs now: [inferred] Moore assumed salespeople and brochures carried the claim; now it has to survive a landing page, an app-store listing and an AI summary of the page, each of which compresses it further, so the two sentences matter more than when he wrote them.
- choose when:
  - if the product does many things -> fill in the template for one beachhead segment and leave the rest out; if you do not choose a single attribute, the market and your competitors will choose one for you (chasm pp. 131–132).
  - if buyers cannot tell what to compare you with -> name the market alternative and the product alternative explicitly (chasm pp. 129, 132).
  - if a segment needs integrations, services or partners you lack -> count that against it as a beachhead, unless you can field the whole product within about a quarter (chasm p. 90).
  - if a competitor already holds the segment -> "never attack a fortified hill" (Dick Hackborn, quoted by Moore); look for an end run (chasm p. 91).
- niche:
  - Moore's car shorthand: each brand gets less than one line in a buyer's head (Mercedes "top-of-the-line, conservative", BMW "upscale performance sedan"), so the differentiation statement is "like a telegram with less than one line" (chasm p. 132).
  - A pragmatist who can live with the problem for another year will, and will keep inviting your salespeople back to learn without buying: "Great presentation!" (chasm p. 90).
- caution: Moore writes about selling technology to mainstream business buyers; consumer products and AI-era channels may need different evidence than he describes.
- evidence:
  - "Can you explain your product in the time it takes to ride up in an elevator?" [chasm p. 130]
  - "Positioning is not about hype. It is about clear and precise direction." [chasm p. 132]

### company.off-platform-leakage
- dial: trust the introduction to keep paying ↔ design so the deal stays on the platform
- ask: Once the product has introduced a buyer to a seller (a client to a freelancer, a homeowner to a contractor), what stops them from dealing directly next time, and does the business still earn when they do?
- schools:
  - Gu (2021), "Technology and Disintermediation in Online Marketplaces": disintermediation, buyers and sellers going around a platform to deal directly, stops the platform capturing value; the paper names Homejoy among online businesses that failed to sustain revenue.
  - Gu (2021), a natural experiment: when China's firewall blocked Skype, disintermediation between US clients and mainland-China freelancers on a large US freelance marketplace fell, more for communication-heavy jobs and for personal rather than business clients; the implication drawn is to invest in the platform's own communication tools.
  - Gu (2021) on measuring it: the platform scores each job's messages for words that signal moving off the platform, with weights learned from past transactions.
  - Gu (2021) on repeat work: long and repeated jobs let the two sides try each other on the platform and then leave for the rest of the work.
  - Gu and Zhu (Management Science, 2021) ran a randomized trial on how trust built by the platform affects disintermediation; described here only as Gu (2021) describes it.
- 2025–2026 evidence: Wonderly earns a share only "after the homeowner pays you", and has the contractor "collect payment via Wonderly’s software" (wonderly-pricing, fetched 2026-12-05). [inferred] Routing the payment through its own system is how such a business sees each job it is owed a share of.
- then vs now: [inferred] Messaging, calling and payments are now a few clicks for anyone, which by Gu's evidence makes leaving easier; a business that lives on a cut of introduced deals has to keep earning its place after the first job.
- choose when:
  - if the business earns a cut of deals it introduces -> plan for leakage from the first customer and measure it, for example by scoring the platform's messages for contact details and talk of paying elsewhere (gu-technology-2021).
  - if the two sides need to talk a lot -> give them good communication inside the product; the deal tends to follow the conversation (gu-technology-2021).
  - if the relationship repeats (cleaning, freelance work, home repairs) -> expect it to leave after the first jobs (gu-technology-2021); [inferred] keep earning by doing something on every later job (handling payment, scheduling, guarantees), not only the introduction.
  - if the business takes its share from payments -> run the payment through your own system, as Wonderly's terms do (wonderly-pricing). [inferred: the reason]
- niche:
  - Detection by message keywords, with weights learned from past transactions (gu-technology-2021).
  - The effect was larger for personal clients than for business clients (gu-technology-2021).
- caution: Gu (2021) is a preliminary draft about one freelance marketplace, and the Skype block is a single natural experiment. The trust study is cited second-hand. The Wonderly page is the company's own marketing.
- evidence:
  - "disintermediation—sellers and buyers circumventing a platform to transact directly—prevents the platform from capturing value in this process" [gu-technology-2021]
  - "The study provides implications for platforms to invest in their own communication technologies to fight against disintermediation." [gu-technology-2021]
  - "You meet with great leads, close them, and collect payment via Wonderly’s software." [wonderly-pricing]
