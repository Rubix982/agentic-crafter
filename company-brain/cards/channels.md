# Company & product: channels and the first sales

Sources (local only; quotes checked by `company_audit.py`, results in `verified.tsv`):
- Books, cited by PDF page: pmba: Josh Kaufman, *The Personal MBA* (2010); zero (as in core.md); carnegie: Dale Carnegie, *How to Win Friends and Influence People* (revised edition; the PDF's page numbers match the printed ones) (added R-073). tc-fde-2026 as in money-and-people.md.
- Evidence, fetched 2026-12-04, cited as whole documents:
  - pew-ai-summaries-2025: Pew Research Center, "Google users are less likely to click on links when an AI summary appears in the results" (short read, 22 July 2025).
  - google-ai-clicks-2025: Google, "AI in Search is driving more queries and higher quality clicks" (Liz Reid, head of Google Search, 6 August 2025). The company's own figures.
  - gsc-ai-features: Google Search Central, "AI features and your website" (documentation for site owners).

### company.search-and-ai-answers
- dial: rely on search traffic ↔ build an audience you can reach directly
- ask: If the plan is for people to find the product by searching, how many will click through now that an AI summary answers above the links, and how will the product reach the people who do arrive a second time without paying for each visit?
- schools:
  - The Personal MBA (pdf p. 114): interruption stopped working once people could filter what they pay attention to; give value first, then ask for permission to follow up. Permission is an asset, because reaching new people is difficult and expensive while following up with people you already know is easy and cheap.
  - The Personal MBA (pdf p. 147): with permission from past customers, reactivation campaigns are "consistently the easiest and most profitable" marketing; contact lapsed customers every three to six months.
  - Zero to One (pdf p. 107): get one distribution channel to work (see company.distribution).
- 2025–2026 evidence:
  - Pew Research Center (July 2025), from the browsing data of 900 US adults in March 2025: on search pages with an AI summary, users clicked a traditional result in 8% of visits, against 15% on pages without one; they clicked a link inside the summary in 1% of visits; and they ended their browsing session on 26% of pages with a summary, against 16% without. About 18% of the searches produced a summary (pew-ai-summaries-2025).
  - Google (6 August 2025): total organic clicks from Search to websites were "relatively stable year-over-year" and slightly more were quality clicks; Google calls third-party reports of steep declines inaccurate, "often based on flawed methodologies" (google-ai-clicks-2025). [inferred] The two do not measure the same thing: Pew counts clicks per visit to a page with a summary, Google counts all clicks across all searches, which can stay flat while each answered question sends fewer.
  - Google Search Central: SEO practice still applies; a page must be indexed and eligible to show with a snippet, and the site must be included in "Search generative AI features" in Search Console; content built from common knowledge ("7 Tips for First-Time Homebuyers") is the kind a model can produce on its own, and Google advises "non-commodity" content instead (gsc-ai-features).
- then vs now: [inferred] Kaufman wrote in 2010 that advertising was losing to people's ability to filter. In 2026 the filter sits on the search page itself, as a summary that answers the question. His answer holds more strongly than before: the first visit may be the only one, so the product should ask for permission to follow up on it.
- choose when:
  - if people search for answers a summary can give -> expect fewer clicks per search (pew-ai-summaries-2025), and ask for permission (an email, an account, a community) on the first visit (pmba p. 114).
  - if you write content to be found -> write what a model cannot assemble from common knowledge: your own data, your product's specifics, first-hand experience (gsc-ai-features).
  - if search is your one channel (zero p. 107) -> track clicks per impression and sign-ups per visit, not rankings, and keep an owned route back to the people who came. [inferred]
  - if people have bought once -> keep permission to follow up and run a reactivation offer every three to six months (pmba p. 147).
- niche:
  - Even the links inside AI summaries were clicked in only 1% of visits (pew-ai-summaries-2025).
  - Google's own guidance names commodity content as what generative search replaces (gsc-ai-features).
  - Kaufman's method for getting permission is to ask for it whenever you give value (pmba p. 114).
- caution: Pew's data are US-only and from March 2025; Google's figures are its own and cannot be checked from outside; neither measures traffic to a small new product.
- evidence:
  - "Users who encountered an AI summary clicked on a traditional search result link in 8% of all visits." [pew-ai-summaries-2025]
  - "total organic click volume from Google Search to websites has been relatively stable year-over-year" [google-ai-clicks-2025]
  - "Permission is a real asset." [pmba p. 114]

### company.first-sales
- dial: present the product ↔ draw out the buyer's problem
- ask: In the first conversations with someone who might buy, who does most of the talking, is the offer framed by its value to the buyer or by its features, which of the usual objections does the offer already answer, and what will the buyer do if they say no?
- schools:
  - How to Win Friends and Influence People (pdf pp. 146, 149): let the other person do a great deal of the talking; they know more about their business and problems than you do, so ask them questions and do not interrupt.
  - How to Win Friends and Influence People (pdf p. 100): talk in terms of the other person's interests; and (pdf p. 117) the only way to get the best of an argument is to avoid it.
  - The Personal MBA (pdf p. 130): value-based selling: a service that adds $100 million a year to a client's revenue can be priced at $10 million, whatever it costs to provide.
  - The Personal MBA (pdf p. 143): the five barriers to purchase (it costs too much; it won't work; it won't work for me; I can wait; it's too difficult); build the answers into the offer before the prospect raises them.
  - The Personal MBA (pdf pp. 131, 144–145): education-based selling (make customers smarter about their own business) and risk reversal (a guarantee moves the risk of a bad purchase from the buyer to the seller); negotiate with the person who holds the budget and authority (pdf p. 144); know each side's next best alternative (pdf p. 133).
- 2025–2026 evidence:
  - TechCrunch (30 July 2026), reporting a study by the search firm Christian & Timbers: at the start of 2026 only 5% to 10% of companies planned to hire forward-deployed engineers, who work inside client organisations to build and deploy AI; by the end of the second quarter 70% did (tc-fde-2026). [inferred] Selling AI products moved toward people who sit inside the buyer's problem, which is Carnegie's "let them talk" and Kaufman's education-based selling done by engineers.
- then vs now: [inferred] Both books picture a salesperson and a buyer in a room. In 2026 a solo founder can build a demo in an afternoon, so showing the product is no longer the scarce part of a first conversation; learning enough of the buyer's problem to know whether the product solves it is.
- choose when:
  - if you are about to demo -> ask about the problem first and let the buyer talk (carnegie p. 149).
  - if the prospect says it costs too much -> show the value in their numbers, not your cost: a $1 million licence that saves $10 million a year is "effectively Free" (pmba p. 143).
  - if the prospect fears it will not work for them -> reverse the risk: a trial, a guarantee, or payment only once it works (pmba pp. 144–145).
  - if the prospect agrees but does not buy -> check whether you are talking to the person with the budget and the authority (pmba p. 144).
  - if the conversation becomes an argument about the product -> stop; it cannot be won (carnegie p. 117).
- niche:
  - Carnegie's supplier who had lost his voice and so could not pitch won an upholstery contract worth $1,600,000, and said he would have lost it had he been able to talk (carnegie pp. 146–147).
  - "I can wait" is a barrier of its own: the prospect may not believe the problem is worth solving now (pmba p. 143).
- caution: Carnegie's stories are anecdotes from his courses; the forward-deployed-engineer figures come from one search firm's study, and search firms have an interest in the role.
- evidence:
  - "Let the other person do a great deal of the talking." [carnegie p. 149]
  - "Talk in terms of the other person’s interests." [carnegie p. 100]
  - "Value-Based Selling is the process of understanding and reinforcing the Reasons Why your offer is valuable" [pmba p. 130]

### company.negotiating
- dial: argue over one number ↔ prepare the setup and trade across currencies
- ask: Before a first customer deal, a contractor agreement or an investor conversation, what is your next best alternative and theirs, what besides money can be traded (time, flexibility), who on their side can actually say yes, and who could negotiate for you so you need not decide on the spot?
- schools:
  - The Personal MBA (pdf pp. 133–134), Next Best Alternative: know what you and the other party will do if no agreement is reached; the more options the other party has, the weaker your position, and the power lies with the party able and willing to walk away from a bad deal. Knowing their alternative lets you structure an offer that beats it.
  - The Personal MBA (pdf pp. 134–135), Three Universal Currencies: resources, time and flexibility; any one can be traded for more or less of the others (a lower rate for more flexibility, more pay for less flexibility), which widens the options you can offer.
  - The Personal MBA (pdf pp. 135–137), Three Dimensions of Negotiation (after Lax and Sebenius, 3-D Negotiation): setup (who is involved, whether you are talking to the person with the power to say yes, the setting and surrounding events; research gives this phase its power), structure (the proposal, its benefits, their alternative, objections, the trade-offs you will accept, several prepared options) and discussion, which ends in yes, a counteroffer, or no.
  - The Personal MBA (pdf pp. 138–140): a buffer (agent, attorney, broker) can push hard without risking the relationship, and "I need to discuss this with my attorney" prevents hasty decisions; watch the buffer's incentives (prefer a flat fee to a commission) and never hand over unfettered control of decisions about your money. Reciprocation: people repay favours out of proportion to their size, as in Cialdini's car-sales coffee; giving real value up front makes people receptive when you make an offer.
- 2025–2026 evidence: none checked for this card; it rests on Kaufman's synthesis.
- then vs now: [inferred] A founder can now generate a proposal, a contract draft and three pricing options in minutes, so the scarce part of a negotiation is the setup Kaufman describes: knowing the other side's alternative and who can say yes.
- choose when:
  - if a first customer pushes on price -> offer a trade in another currency (a longer commitment, a case study, a later start, a smaller scope) rather than only a lower number (pmba pp. 134–135).
  - if you have one prospect and they know it -> build alternatives before the discussion; your position follows your next best alternative (pmba pp. 133–134).
  - if the discussion is going to be tense or technical (investor terms, contracts) -> use a buffer with aligned incentives, and keep the final decision yourself (pmba pp. 138–139).
  - if you are about to talk terms -> check you are negotiating with the person who has the power to give you what you want (pmba p. 136; company.first-sales).
- niche:
  - Every round of discussion ends in one of three ways: a deal on these terms, a counteroffer, or a pause to talk to somebody else (pmba p. 137).
  - Brokers paid per trade can "churn" an account, which is Kaufman's warning about buffers whose pay depends on transactions (pmba p. 139).
- caution: Kaufman summarises others' work for general readers; investor terms and contracts need a lawyer, which is itself a buffer.
- evidence:
  - "In every negotiation, the power lies with the party that is able and willing to walk away from a bad deal." [pmba p. 134]
  - "In every negotiation, there are Three Universal Currencies: resources, time, and flexibility." [pmba p. 134]
