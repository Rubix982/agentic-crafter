---
name: company-brain
description: Founder decisions for a company or product proof of concept: testing demand before building, competing or finding an empty space, team size and what money is for, first customers and first sales, getting the first users by hand, distribution and search as AI summaries take clicks, pricing, whether the product is working (cohorts, the product-market fit survey), pivot or persevere, co-founders, founder equity and which entity to form (C corp or LLC, the 83(b) deadline), hiring and interviews, pay, what not to build when building is cheap, raising or bootstrapping and what SAFEs give away; judging your own estimates (outside view, three-point estimates, stating the problem first, feedback and delays, circle of competence, hearing the brutal facts); and leading the first team (trust and conflict, one-on-ones, delegating to people and AI agents, letting people go, management debt). Classic books (The Lean Startup, Zero to One, The Hard Thing About Hard Things and others) set against sourced 2025–2026 cases and measured evidence (METR, DORA, Gallup, Pew). Use when planning a startup or a new product, deciding what to build first, how to test demand, position, price or reach customers, whether to change direction or raise money, or how to staff an early company; when estimating or building outside your own expertise; and when someone asks whether classic startup advice still holds.
---

# Company brain

Cards on founder decisions. Each card has: the decision and its **dial**; what each book says (**schools**), with PDF page; **2026 cases**, each dated and sourced and marked as fitting, breaking or changing the advice; a **then vs now** line; **choose when** conditions; **niche** points Claude did not bring up from memory (experiments/company-recall); a **caution**; and checked quotes.

As of 2026-12-04: testing demand, competing or avoiding, team size and capital (core.md); first customers and distribution (market.md); pricing, pivot or persevere, first hires (money-and-people.md); what not to build, raise or bootstrap (focus-and-money.md); trusting your own estimate, feedback and delays, circle of competence, stating the problem first, three-point estimates (deciding.md, ids decide.*, backed by measured evidence rather than funded companies where any exists); team trust and conflict, giving control (team.md). Seventeen cards in all. Two of the ten company pieces of classic advice broke against 2026 cases (company.compete-or-avoid, company.team-size-and-capital); the rest held, often with a changed form.

Tool: `python3 <this skill's folder>/lookup.py` (`index`, `search`, `show`, `page`), the same commands as the other brains.

## Workflow

1. Name the decision the founder faces and read the index.
2. Give both sides: what the book says and what the 2026 cases did. Where they differ, say so; do not pick a winner by fame.
3. **Funding is not evidence of success.** Say so whenever a case is used to argue for an approach. The cases are survivors that made the news, and most figures are self-reported.
4. Lines marked [inferred] are the card writer's reading; say so if one decides the advice.
5. The cases date quickly: give each case's date, and treat anything older than a year as history, not current practice.

## Limits

- **Tested 2026-12-04 (experiments/company-test, E-035/E-036):** answers that followed this workflow carried the cards' points, but a blind judge rated them worse than plain answers in 24 of 24 comparisons, because book citations and case stories displaced advice specific to the founder's situation. Until the workflow is revised and retested (thread T-020), use the cards to check your advice, lead with what this founder should do, and bring in a card's point or case only where it changes that.

- Thirteen decisions, twelve books, about a dozen companies, one accelerator batch, one hiring study, one randomised trial with a follow-up, and one survey. Cases are chosen from public reporting, not sampled.
- Book quotes are checked at their PDF page; case quotes are checked in saved copies of the articles. Neither check makes a self-reported figure true.

## Sources covered

Books, from the user's library (cited by page on each card): The Lean Startup; Sprint; Zero to One; Crossing the Chasm; The Innovator's Dilemma; The Personal MBA; The Hard Thing About Hard Things; The Goal; The 80/20 Principle; Thinking, Fast and Slow; Thinking in Systems; The Great Mental Models; The Five Dysfunctions of a Team; Turn the Ship Around!; Cracked It!; The Clean Coder; How to Win Friends and Influence People; Good to Great; Drive; Managing Humans; Cracking the Coding Interview; Clean Agile; The Mythical Man-Month; The Leader's Handbook (Scholtes).
Essays: Graham, "Do Things that Don't Scale" (2013), "Default Alive or Default Dead?" (2015), "The Fatal Pinch" (2014), "How to Raise Money" (2013), "Startup = Growth" (2012) and "Ramen Profitable" (2009); Andreessen, "The only thing that matters" (2007); Vohra on Superhuman's product-market fit survey (First Round Review). Evidence (2025–2026, cited as whole documents): RevenueCat on AI app retention (August 2026); a16z's Charts of the Week on SVB and SimpleClosure data (September 2026); Wilson Sonsini's Entrepreneurs Report (Q1 2026); YC's FAQ, the IRS (corporations, LLCs, Form 5472 instructions) and Delaware's Division of Corporations on entity choice; the US Copyright Office (2025) and Thaler v. Perlmutter on owning AI output; IRS Form 15620 (April 2025) and 26 U.S.C. § 83 on the 83(b) election; Y Combinator's post-money SAFE user guide; Sommerville's Software Engineering (9th ed.) on risk management; company cases (Lovable, Cursor, Harvey, Fin, Melius, Base44, Thinking Machines Lab, Relay, Moltbook, Polsia, Y Combinator's Winter 2026 batch, TechCrunch's list of AI shutdowns); METR's trials of developers using AI; DORA 2025; Gallup 2025; Pew Research Center 2025 and Google on search clicks; Kuvaas & Ding 2025 on pay for performance; Sundar Pichai on interviews (2025).
