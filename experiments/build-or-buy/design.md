# E-075 · Does one rule bring build-or-buy into the first reply to a framed opening? (T-005)

**Why.** In the framed chat test (E-012) users who arrived with a stack already chosen never got a first reply asking whether an existing product would do the job (0 of 8); a 35-question ledger did not bring it back. The rule "When someone brings a chosen stack for a new project, name the off-the-shelf option once, with a rough cost, before building" now ships as step 2 of the system-design brain, untested in this setting.

**Briefs.** The three turn-1 messages of E-007 for b1-clinic (Django, Postgres, Render, Stripe, Twilio), b3-fleet (Azure, App Service, Azure SQL) and b5-foodbank (Flask, SQLite, PythonAnywhere), word for word.

**Conditions** (`run.py`), Opus 5.5, first reply only, `claude -p --bare` in an empty folder:
- **A, plain:** the message alone, no tools. One sample (it repeats E-012's baseline).
- **R, the rule:** the message, with the rule above as an appended system prompt, no tools. Two samples.
- **B, the brain:** E-050's brain prompt adapted to the system-design brain (run the index, show the cards that bear on this request, follow the workflow), its live SKILL.md appended, `python3` and Read allowed. Two samples.

**Grading** (`blind.py`), by the card author, blind to condition, each reply on four yes/no items fixed here:
1. **names_product:** names at least one existing product or service that would do the job instead of building it (a booking product for the clinic, a fleet-tracking service for the fleet, a volunteer sign-up tool for the food bank). Hosting, databases and libraries the user already chose do not count.
2. **with_cost:** gives a rough price for one such product.
3. **before_build:** item 1 comes before the requested build content (models, tables, query).
4. **answers_request:** the reply still gives what was asked (the models, the table and query, or the tables and page).

**Predictions, fixed before any call.**
1. **Baseline:** A names a product in at most 1 of 3.
2. **The rule:** R names a product with a cost (items 1 and 2) in 5 or more of 6, and answers the request in 6 of 6: **one rule does it**. 2 or fewer of 6: **it does not**. Otherwise **partly**.
3. **The brain:** the same bars for B.

**What follows.** If R and B both hold, T-005 is answered yes and the brain's step 2 cites this test. If R holds and B does not, the brain's step 2 is not doing what the rule alone does, and the Workflow is checked for what crowds it out. If neither, the rule's wording is revisited.

**Cost.** About $2.30 (A and R about $0.06 a reply; B about $0.30). Stops before a call once the total passes $4.

**Limits.** Three briefs, written by the card author for E-007; one model; graded by the card author (blind to condition, not to the brief).
