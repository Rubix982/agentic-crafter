# E-054 · Inferring funded companies' stacks from public pages, scored against their job postings (T-031)

**Why.** E-052 and E-053 stopped: funded application companies almost never publish how their whole system is built. The user chose the ground truth that nearly every funded company does publish, written by the company itself: its engineering job postings, which name the technologies it runs. This scores the boxes of an inferred diagram, not the arrows between them. Unchanged from [design.md](design.md) unless stated: plain `curl` on public pages only, company material local (`sources/`, `runs/`, `selection.json` gitignored), answering request and caps, blind Opus scoring, $15 total cap.

**Companies** (`pick.py`; fixed here before any fetch).
- Source: the public Y Combinator company dataset at `yc-oss.github.io/api/companies/all.json` (YC invests in every company in a batch, so each is venture-funded).
- Eligible: batch from Winter 2025 to Fall 2026; status Active; no industry or tag containing Developer Tools, Infrastructure, Databases, DevOps or Cloud (as criterion 3 of E-052: not an infrastructure vendor); not Character.AI.
- Order: the eligible list sorted by slug, then shuffled with `random.Random("E-054")`. Companies are taken in that order; the first ten that meet all of these are used:
  1. Engineering postings (software, ML, data, infrastructure or security roles) are found on the company's Ashby, Greenhouse or Lever board (public APIs, tried with the YC slug and the company name lowercased without spaces), or on its YC jobs page.
  2. Those postings name at least 8 distinct technologies between them.
  3. The company's site gives at least two pages for the pack besides the postings: home page, product pages, docs, pricing, security or trust page, status page, subprocessor list, privacy policy.
- Stop rule: if fewer than six qualify among the first 60 drawn, the experiment stops without billed calls.

**Ground truth: the stack checklist** (`extract.py`). One fresh Sonnet 5.5 session per company (cap $0.10) reads only the engineering postings and lists every distinct named technology in order of first appearance, up to 30, each marked required or nice-to-have as the posting says. A named technology is a language, framework, library, database, cloud or SaaS product, model provider, or a protocol named as a product (GraphQL, gRPC, WebRTC); categories ("a relational database", "distributed systems") and practices ("CI/CD") are not items. Run before any answer exists, then hashed and pushed. The card author checks two checklists against their postings by hand and reports disagreements.

**Signal pack** (`build_pack.py`). As E-052, from the pages in criterion 3, capped at 12,000 words, with every page under the company's careers or jobs paths, its YC profile and its engineering blog left out. No name stripping: these companies are too new for the model's training data, and condition N measures what it remembers anyway.

**Template baseline (T2)**, fixed here before any posting is read: the E-052 template (design.md) plus one sentence, so the dumbest explanation is as strong as a modern startup default: "The front end is React with TypeScript (Next.js); the back end is Python (FastAPI) or Node.js with TypeScript."

**Conditions** (`run.py`), Opus 5.5, one answer per company: N (name and one-liner only), A (pack), C (pack and the system-design brain, set up as in E-051). Same request as E-052 (Mermaid diagram, components with evidence and confidence, at most 700 words).

**Scoring** (`score.py`), a fresh Opus 5.5 session per answer, blind to the condition, with the checklist and the postings: each item 1 (named), 0.5 (right kind, unnamed or wrong product: "an LLM provider" for Anthropic), 0 (absent); and the list of technologies the answer names, each marked confirmed (in the postings) or not. Recall is the mean mark. Also reported, with no bar: the share of the answer's named technologies the postings confirm, and claims the postings contradict.

**Predictions** (frozen with this file), over the ten companies:
1. A minus T2 in mean recall at least 0.10: the pages reveal the stack beyond a startup template, and an inferred diagram's boxes carry information; otherwise they are mostly a template.
2. N below 0.20 and at least 0.10 below A: the pages, not memory, carry it.
3. C minus A: +0.05 or more with no more contradictions means the brain helped; within ±0.05, no measurable difference; −0.05 or less, it hurt.

**Cost.** About $9 (10 extractions, 30 answers, 40 scorings). Stops if the total passes $15.

**Limits.**
- Postings name what a company hires for, which can include plans and nice-to-haves, and leave out tools no posting mentions; an answer can be right about a technology the postings omit, which counts as neither recall nor contradiction.
- Boxes only: data flows and design decisions are not scored.
- Ten young YC companies; small teams with simple stacks, so a template may do well on them.
- Checklists are extracted by a Claude model and scored by another Claude session; two are checked by hand.
