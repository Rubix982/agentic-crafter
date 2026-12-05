# Company & product, batch 1: classic advice against companies funded in 2025–2026

Sources (kept locally, not in this repository; quotes are checked by `agents/researcher/findings/cite-audit/company_audit.py`, results in `verified.tsv`).

Books, from the user's library, cited by PDF page:
- lean: Eric Ries, *The Lean Startup* (2011).
- sprint: Jake Knapp, John Zeratsky & Braden Kowitz, *Sprint* (2016).
- zero: Peter Thiel with Blake Masters, *Zero to One* (2014).
- innov: Clayton M. Christensen, *The Innovator's Dilemma* (1997).

Cases, fetched 2026-12-03, cited as whole articles:
- wiki-lovable: Wikipedia, "Lovable (company)", https://en.wikipedia.org/wiki/Lovable_(company).
- wiki-anysphere: Wikipedia, "Cursor (company)" (formerly Anysphere), https://en.wikipedia.org/wiki/Anysphere.
- Added R-191, fetched 2026-12-06 (T-019, re-checking acquired companies): cursor-spacex-2026: Cursor, "Cursor is now a part of SpaceX" (14 August 2026), https://cursor.com/blog/joining-spacex; cursor-home: cursor.com home page (December 2026), https://cursor.com/.
- lobster-w26: Lobster Capital, "YC's Record Breaking W26 Demo Day Recap" (28 March 2026), quoting YC's CEO Garry Tan, https://lobstercap.substack.com/p/ycs-record-breaking-w26-demo-day.
- gtm-polsia: GTMnow, interview with Ben Cera of Polsia (1 June 2026), https://thegtmnewsletter.substack.com/p/gtm-192-ai-operating-system-solo-founder-ben-cera-polsia.
- Added R-188, fetched 2026-12-05, cited as whole documents: uscop-ai-part2-2025: US Copyright Office, "Copyright and Artificial Intelligence, Part 2: Copyrightability" (29 January 2025), https://www.copyright.gov/ai/; thaler-2025: Thaler v. Perlmutter, No. 23-5233 (D.C. Cir., decided 18 March 2025), https://media.cadc.uscourts.gov/opinions/docs/2025/03/23-5233.pdf.
- skeptic-polsia: 311 Institute, "Polsia solo founder with no employees raises $30M at $250M valuation" (2026), https://www.311institute.com/polsia-solo-founder-with-no-employees-raises-30m-at-250m-valuation/.

**Read every case with this in mind.** A funding round shows that investors bet on a company, not that its approach works. The cases are survivors chosen because they made news; their figures are mostly self-reported, and the "then versus now" lines are the card writer's reading of them, marked [inferred].

"Niche" here means not among the claims Claude wrote from memory before opening the books (experiments/company-recall/memory.md).

### company.test-demand-first
- dial: learn before building ↔ build the whole product
- ask: Before building the whole product, what is the smallest thing that shows real people want it, and how will you count the result honestly?
- schools:
  - The Lean Startup (pdf pp. 60, 109): build the minimum that starts learning, and judge progress by learning, not by "success theater": gross numbers juiced by marketing give investors "the illusion of traction" for a while. A low-quality first version is acceptable because "if we do not know who the customer is, we do not know what quality is".
  - Sprint (pdf pp. 63, 182): test a realistic facade with five customers. Choose what to test by imagining the project has already failed and asking what caused it. A test only has to work for five people: Slack's bots were faked by humans, because "for just five customers, it would work".
- 2026 cases:
  - Lovable: began in 2023 as GPT Engineer, an open-source coding tool, then a commercial app, renamed Lovable in December 2024; reported $200M annual recurring revenue in November 2025; raised $330M in December 2025 at $6.6B and $400M in August 2026 at $13.3B (wiki-lovable). Fits the advice in a new form: a free open-source tool served as the public test before the company's product. [inferred]
  - Y Combinator's Winter 2026 batch: 70% of companies applied with zero revenue; 14 reached $1M annualised revenue before raising beyond YC's first cheque, many in about three months (lobster-w26). Changes the advice: the test of demand is increasingly paid revenue within weeks, not a free prototype. [inferred]
  - Polsia: reported $10M run rate at 14 months and raised $30M at $250M (gtm-polsia); sceptics say the run rate mixes about $4.6M of subscriptions with one-time packages and advertising spend and may annualise all of it (skeptic-polsia). The Lean Startup's warning about numbers that look like traction applies unchanged. [inferred]
- then vs now: [inferred] Test before you build still holds. What moved is the cost of the test: with AI coding tools a working product can be the prototype, and paid revenue in weeks is the bar accelerators now report.
- choose when:
  - if a working version takes days to build -> let the product be the test, but decide beforehand which number would make you stop, and keep one-off and recurring revenue apart (lean p. 60).
  - if building takes months -> a facade, a concierge service or humans behind the screen for five customers first (sprint p. 182).
  - if you cannot yet say who the customer is -> do not polish; you do not know what quality means to them (lean p. 109).
- niche:
  - Ries's quality principle: quality is undefined until the customer is known (lean p. 109).
  - Sprint's pre-mortem for choosing what to test (sprint p. 63).
  - Humans faking the product is enough for a five-customer test (sprint p. 182).
  - "Success theater" as the name for numbers that impress without showing progress (lean p. 60).
- evidence:
  - "If we do not know who the customer is, we do not know what quality is." [lean p. 109]
  - "Imagine we travel into the future and our project failed. What might have caused that?" [sprint p. 63]
  - "70% of the batch applied with zero revenue" [lobster-w26]
  - "Some sceptics believe that Polsia calculates the ARR by multiplying all these revenues by 12" [skeptic-polsia]

### company.compete-or-avoid
- dial: find an empty space ↔ take on an incumbent
- ask: Enter a market where a strong incumbent already sells, or look for a space nobody serves; and how honestly is "the market" being defined?
- schools:
  - Zero to One (pdf pp. 25, 33): aim for a monopoly by dominating a small market first. Beware the two lies of market definition: companies in competition call their market the intersection of small markets to look unique; monopolies call theirs the union of large markets to look small. "Rivalry causes us to overemphasize old opportunities and slavishly copy what has worked in the past."
  - The Innovator's Dilemma (pdf p. 117): incumbents rationally ignore products that start in markets too small for them, and such markets cannot be analysed in advance: "suppliers and customers must discover them together", so plans must be plans for learning.
- 2026 cases:
  - Cursor (formerly Anysphere): founded in 2022 by four MIT students and built an AI-centred code editor while GitHub Copilot, owned by Microsoft, already served the same developers; valued at $29.3B in November 2025, at $3B annualised revenue by April 2026; SpaceX agreed in June 2026 to buy it for $60B in stock, closing in August 2026 (wiki-anysphere). Cursor's own post of 14 August 2026 confirms the acquisition is complete, and in December 2026 cursor.com presents the product as "Grok Build" (cursor-spacex-2026, cursor-home). Breaks the letter of "avoid competition": it entered a market an incumbent already served, and won. [inferred]
- then vs now: [inferred] When a capability jump (new models) changes what a product can be, a newcomer that rebuilds the whole workflow can win inside an incumbent's market faster than the incumbent rebuilds its own product. Christensen's lens fits better than Thiel's here: the incumbent added a feature to its existing editor, the newcomer built a different product for the same users. That reading is the card writer's, not the sources'.
- choose when:
  - if your claim to be unique only holds as an intersection of small markets ("AI ∩ legal ∩ Brazil") -> you are probably in competition; apply Thiel's test (zero p. 25).
  - if the incumbent can add what you do as a feature in a quarter -> compete only if you rebuild the whole workflow around the new capability. [inferred]
  - if the market does not exist yet -> plan to learn, not to execute a forecast (innov p. 117).
- niche:
  - Thiel's two lies of market definition, intersection and union (zero p. 25).
  - Rivalry makes companies copy old opportunities (zero p. 33).
- caution: one case, in a year of record spending on AI coding tools; an acquisition price does not show the strategy generalises.
- evidence:
  - "Non-monopolists exaggerate their distinction by defining their market as the intersection of various smaller markets" [zero p. 25]
  - "Markets that do not exist cannot be analyzed: Suppliers and customers must discover them together." [innov p. 117]
  - "In June 2026, SpaceX agreed to buy the company for $60 billion in stock." [wiki-anysphere]
  - "Cursor has officially been acquired by SpaceX." [cursor-spacex-2026]
  - "Cursor is now Grok Build." [cursor-home]

### company.team-size-and-capital
- dial: smallest possible team ↔ hire to build
- ask: How small can the team stay, what is money raised for, and does working alone still carry the cost it used to?
- schools:
  - Zero to One (pdf p. 12): a startup must stay small enough to get things done, but "it's hard to develop new things in big organizations, and it's even harder to do it by yourself"; small size "affords space to think".
  - The Innovator's Dilemma (pdf p. 102): match the size of the organisation to the size of the market, so that small early wins still matter to it.
  - Brooks, in the system-design brain: see mmm.few-minds-own-the-concepts (a small number of minds keeps a design coherent).
- 2026 cases:
  - Y Combinator's Winter 2026 batch: many of the 14 companies at $1M annualised revenue got there "with founding team resources and 3 months of focus", before hiring (lobster-w26).
  - Polsia: one founder and no employees; the founder says AI ran most of the fundraise, which closed at $30M and a $250M valuation (gtm-polsia); its revenue figures are disputed (skeptic-polsia, see company.test-demand-first).
- then vs now: [inferred] Thiel's 2014 claim that building alone is even harder than in a big company is the one most directly contradicted by 2026 practice: one founder with AI agents now raises at a quarter-billion valuation. The other half of his point, that small size gives room to think, is what the new solo companies rely on. Whether solo companies last is not yet known.
- choose when:
  - if AI tools let you ship alone -> stay at founder size until you have a sale you can repeat; spend money on reaching customers, not on headcount. [inferred]
  - if the market is still small -> keep the organisation small enough that a small win matters to it (innov p. 102).
  - if more than one person shapes the product -> decide who owns its concepts (mmm.few-minds-own-the-concepts).
- niche:
  - Thiel's own warning against founding alone (zero p. 12), now the most contested line in the book. [inferred]
  - Small size "affords space to think", more than nimbleness (zero p. 12).
- caution: two cases, one with disputed numbers; YC's figures come from a recap quoting YC's CEO, not a YC publication.
- evidence:
  - "it’s hard to develop new things in big organizations, and it’s even harder to do it by yourself" [zero p. 12]
  - "Match the Size of the Organization to the Size of the Market" [innov p. 102]
  - "with founding team resources and 3 months of focus" [lobster-w26]
  - "the AI ran most of the fundraise itself" [gtm-polsia]

### company.good-enough-and-cheaper
- dial: out-feature the incumbent ↔ be simpler and more convenient where the incumbent overshoots
- ask: Have the existing products already overshot what most customers in the segment need on the dimension everyone competes on, and if so, what do those customers now choose on (reliability, convenience, price), and can a simpler product win there?
- schools:
  - The Innovator's Dilemma (pdf pp. 144–146): technologists often improve products faster than the market needs or can absorb; when this performance oversupply happens, the basis of competition changes and an opening appears for a disruptive product to enter from below. In disk drives, once capacity was enough, desktop makers paid about 20% more per megabyte for smaller 3.5-inch drives, until smallness was enough too.
  - The Innovator's Dilemma (pp. 148–149): the buying hierarchy (Windermere Associates): competition moves from functionality to reliability, then convenience, then price, each time two or more products satisfy the current criterion; "differentiation loses its meaning when the features and functionality have exceeded what the market demands".
  - The Innovator's Dilemma (pp. 150–152): the weaknesses of disruptive products are their strengths in new markets; successful disrupters found the market that valued the product's attributes as they were. Intuit judged that small-business accounting software had overshot what owners needed and made QuickBooks simpler and more convenient; it took 70% of its market within two years, while established makers moved upmarket. Incumbents overload their first simple products with features (HP's Kittyhawk drive, Apple's Newton).
  - The Innovator's Dilemma (pp. 152–153): Eli Lilly drove insulin impurities from 50,000 ppm in 1925 to 10 ppm in 1980 and then struggled to charge a premium for perfectly pure Humulin, while Novo's insulin pens, which cut an injection from one or two minutes to under ten seconds, sustained a 30% price premium.
- 2025–2026 evidence: none checked for this card; it rests on Christensen's cases.
- then vs now: [inferred] Model capability may be the current oversupplied dimension for many tasks: when several models answer well enough, buyers choose on reliability, convenience and price, which is where a small company can compete, and where a "better model" alone stops earning a premium.
- choose when:
  - if customers say the incumbent does far more than they need -> compete on simplicity and convenience for them, not on more features (innov pp. 151–152).
  - if buyers treat your better product like a commodity -> check whether the dimension you lead on is already oversupplied (innov p. 148).
  - if you are building the first simple version -> resist loading it with features to compete upmarket (innov p. 151).
- niche:
  - Disk-drive buyers moved from capacity to size to reliability to price; once reliability neared a million hours MTBF, an extra hundred hours was worth almost nothing (innov pp. 146–147).
  - Seagate took its first 3.5-inch drives to IBM rather than asking where a smaller, lower-capacity drive would be valued (innov p. 150).
- caution: The cases are from 1950s–1990s industries described by the theory's author; spotting oversupply in advance is a judgement, not a measurement.
- evidence:
  - "differentiation loses its meaning when the features and functionality have exceeded what the market demands" [innov p. 148]
  - "Novo's convenient pens easily sustained a 30 percent price premium per unit of insulin" [innov p. 153]

### company.customer-interviews
- dial: ask people whether they would use it ↔ watch them use a prototype and ask open questions
- ask: When you put a prototype in front of target customers, how many do you see, who runs the interview and who watches, what structure keeps each session comparable, and are your questions open enough that people tell you what they think rather than what you hoped?
- schools:
  - Sprint (pdf pp. 202–203), five is the magic number: Jakob Nielsen analysed 83 of his own studies and found 85% of the problems were observed after five people; beyond that, "ROI drops like a stone". When two or three of five have the same strong reaction, pay attention. Five one-hour interviews fit in a day, so the whole team can watch and debrief together, and one-on-one interviews reveal why things work or do not, which large-scale data rarely does.
  - Sprint (pp. 205–209), the Five-Act Interview (Michael Margolis, GV): a friendly welcome; general, open-ended context questions about the customer; introduce the prototype; detailed tasks that get the customer reacting to it; a quick debrief. One person interviews, side by side with the customer; the team watches over live video from another room, with the customer's permission. Tell the customer you are testing the product, not them.
  - Sprint (pp. 217–219), interviewer tips: be a good host; avoid leading questions, including multiple-choice and yes/no questions ("Would you...?", "Do you...?"), and ask who, what, where, when, why and how; ask "broken questions" that trail off so the customer fills in without being steered; stay quiet and let them think aloud; keep a curiosity mindset and always ask why.
- 2025–2026 evidence: none checked for this card; it rests on Sprint's method and cases.
- then vs now: [inferred] A working prototype can now be generated in hours, so the prototype is rarely the bottleneck; the interview is, and a founder can now test something close to the real product with five people in the same week the idea appears.
- choose when:
  - if you are about to ask "would you use this?" -> replace it with a task on the prototype and "what are you thinking?" (sprint pp. 217–218).
  - if you want more certainty than five interviews give -> fix what the five showed and test again, rather than adding interviews (sprint p. 202).
  - if the founder is too invested to stay neutral -> let someone else interview while the founder watches (sprint pp. 206–208).
- niche:
  - Airbnb (from Sprint): in 2008 the founders' site made about $200 a week; they stopped engineering, watched a handful of customers use it, found even picking a date confused people, fixed the worst problems in a week, and revenue doubled to $400, then kept doubling with each round (sprint p. 215).
  - Margolis's interviews include a one-page form for non-disclosure, permission to record and invention assignment (sprint p. 209).
- caution: Nielsen's 85% concerns usability problems in one study; five interviews show what confuses people, not how many will buy.
- evidence:
  - "85 percent of the problems were observed after just five people" [sprint p. 202]
  - "DON'T ask multiple choice or “yes/no” questions." [sprint p. 218]

### company.owning-ai-output
- dial: treat generated output as yours to own and sell exclusively ↔ own only the human contribution in it
- ask: If the product's value is content a model generates (images, text, code, designs), can the company or its users own it under copyright, what human contribution makes it protectable, and what do your terms promise customers about it?
- schools:
  - US Copyright Office, "Copyright and Artificial Intelligence, Part 2: Copyrightability" (29 January 2025): existing law is enough, without legislation; using AI to assist rather than stand in for human creativity does not affect protection; copyright protects a human author's original expression even when the work also includes AI-generated material, but not purely AI-generated material or material where a human had insufficient control over the expressive elements; this is decided case by case; with current, generally available technology, prompts alone do not give sufficient control; human authors own their expression that is perceptible in the output, and their creative selection, coordination or arrangement of material, or creative modification of it; the case for new or sui generis protection for AI-generated content has not been made.
  - D.C. Circuit, Thaler v. Perlmutter (decided 18 March 2025): the Copyright Act of 1976 requires every eligible work to be authored in the first instance by a human being; the court did not decide whether the Constitution also requires it, and did not reach Thaler's argument that he was the author by making and using his "Creativity Machine", which he had not raised before the agency.
- 2025–2026 evidence: both sources are from 2025 and are the current US positions found; the Office says it will keep monitoring developments and may revisit its conclusions (uscop-ai-part2-2025).
- then vs now: [inferred] When generation is cheap, output that nobody can own is also output anyone can produce again; a product built only on generated assets has to find its defensible part elsewhere: the human selection and editing, the data, the workflow or the brand.
- choose when:
  - if customers will expect to own and enforce rights in what they make -> design for human contribution they can claim: their own expressive inputs that show in the output, creative selection and arrangement, and creative editing of the result (uscop-ai-part2-2025).
  - if the product only takes a prompt and returns an output -> [inferred] do not promise users copyright in that output; the Office's view is that prompts alone do not currently provide enough control (uscop-ai-part2-2025).
  - if AI is a tool inside work people make -> using it does not by itself remove protection for their expression (uscop-ai-part2-2025).
- niche:
  - The Office received more than 10,000 comments on its inquiry, about half of them on copyrightability, and most agreed that material generated wholly by AI is not copyrightable (uscop-ai-part2-2025).
- caution: US only; the report's Section III describes other countries' approaches, not summarised here. Determinations are case by case. Not legal advice.
- evidence:
  - "Based on the functioning of current generally available technology, prompts do not alone provide sufficient control." [uscop-ai-part2-2025]
  - "requires all eligible work to be authored in the first instance by a human being" [thaler-2025]

