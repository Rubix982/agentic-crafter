# E-059 · Round trip through the three brains: forward (system design → coding → company), backward (company → coding → system design) (T-036)

**Why.** The user's proposal (2026-12-05), after the finding that this arc never used the company brain (T-034) and that the system definitions skipped the brains' restraint steps (T-035): pass a case through the brains once forward and once backward, so that what each part needs reaches it in terms it can use. Not known: whether a backward pass carrying company constraints produces a design a team can start from, while keeping the decisions that prevent real failures.

**The workflow** (as it would ship in crafter if the pilot passes). Each step reads the previous step's handoff, consults its own brain (index once, then `show`), and writes a handoff of at most 300 words in the next brain's vocabulary.
- **F1 System design** (done: the E-058 system definition is the forward input).
- **F2 Coding.** Reads the module list and outside dependencies; for each module, the coding decisions at stake (boundaries, parsing, errors, effects, tests) and their cost. Hands to company: build effort and risk per capability in plain terms, which decisions are hard to undo, what must be bought.
- **F3 Company.** Reads the capability costs and the E-056 analysis; consults the company brain on what to build first, compete or avoid, what not to build, team size, first customers, pricing and distribution. Writes the company verdict.
- **B1 Company → coding.** Turns the verdict into constraints: stage, team, time to first paying customer, what is in and out of the first release, where failure would be fatal. Expressed as coding directions (simpler, build for now, where tests must be strongest).
- **B2 Coding → system design.** The code-level commitments for the first slice (which modules exist, which seams stay in-process) and what is deferred, expressed as system-design questions (scale and stakes, skip when).
- **B3 System design.** The stage-sized design: first slice, decisions kept (each with the failure it prevents), decisions deferred (each with its card's "skip when" line or a named company reason), disagreements left to the user.
- **Gaps log** at every step: points no card in any brain covers, as candidates for new cards.

**Pilot.** One company, co9 (the home-services growth partner): its business model (funding ad spend, taking a revenue share) gives the company brain most to say. Inline, by the card author; no billed calls. Output local (named company).

**Predictions** (frozen with this file).
1. F3 consults at least five company cards and marks at least one capability of the forward design "not now", "buy" or "drop".
2. B3 defers at least 30% of the forward design's brainstormed points, each with a card's "skip when" or a named company reason, and keeps every forward [changed] decision that falls inside the first slice (or says why it is out of it).
If both hold, the round trip does what the user asked and ships as a crafter workflow. If B3 defers under 10% or F3 changes nothing, it is ceremony without effect and does not ship.

**Limits.** One company; not blind (the author writes every step); deferral counts measure restraint, not that the result is better. A blind comparison of the forward and round-trip designs (a few dollars) is left for the user to approve.
