# E-057 · From a capability map to a system definition, with the system-design and coding brains (pilot: one company) (T-033)

**Why.** The user's next step after E-056: break each company's capabilities down into the system one would define and build, using the system-design and coding-styles brains and their cards. Before doing ten, one pilot shows the format and measures what the cards contribute when the starting point is a checked capability map rather than a blank brief.

**Company.** co2 in E-056 (the travel-API company): the richest systems problem among the ten and a public API reference to fix the scope. Its capability map and its API reference's sections are the input.

**Method** (inline, by the card author, the brains' own workflow; no billed calls).
1. **Brainstorm, saved before any card is read:** numbered design points covering services and their boundaries, data and ownership, main flows, consistency and idempotency, outside integrations and their failures, money movement, security and compliance, operations, and code structure.
2. **System-design brain:** read its index once, open the cards that bear on the points, and mark each point confirm (card agrees, adds nothing), sharpen (card adds a rule, number or failure story), or change (card shows the point is wrong or two points conflict). Then scan the index for cards that apply but match no point, and add them.
3. **Coding-styles brain:** the same for the code-structure points (module boundaries, wrapping outside APIs, parsing at the boundary, errors, effects, testing).
4. **Output** (local, named company): the system definition (services, data stores and ownership, flows, a Mermaid diagram), the decision list with card sources in one closing line per decision, open questions, and what the cards changed.

**Measure** (counts, frozen now): points brainstormed; marked confirm, sharpen, change; points added from cards; cards opened and cards used, per brain.

**Prediction** (frozen with this file), from E-016 (41 points: 22 sharpened, 1 changed, 11 added): the cards add at least one point for every five brainstormed and change at least one decision. If they add fewer than one in ten and change none, the brains add little at this level and the other nine companies are done without them.

**Limits.** One company; the same author brainstorms, consults and marks, so this is not blind (E-016 had the same limit); counts describe what the cards did, not whether the design is better.
