# E-053 · Inferring funded companies' architectures from name-stripped public pages (T-031)

**Why.** E-052 stopped: no VC-funded application company had described its whole system after the model's training cutoff. The user chose to resume with older write-ups and the company's name removed from the pages, so the answer has to come from what the pages show rather than from recalling the company. Everything not listed here is as in [design.md](design.md) (E-052): signal pack sources and fetching, checklist rule, template baseline, answer request, scoring, caps, local-only company material.

**Companies** (fixed here before any fetch). Candidates come from the Hacker News search API (hn.algolia.com `search_by_date`, `tags=story`, created 2023-01-01 to 2026-12-05, at least 50 points), titles matching any of "how we built", "architecture", "how we scaled", "under the hood", "our stack", "tech stack", "how we run", "inside". They are screened newest first; the first six that meet all of these are taken:
1. The company raised a venture round (pre-seed to Series E) announced on or after 2025-01-01, so it is VC-funded now.
2. Its own engineers published the post (on the company's site or an engineer's blog) describing the system as a whole, naming at least 8 components or design decisions, dated 2023-01-01 or later.
3. As E-052: an application or platform for customers, not an infrastructure vendor; at least two signal sources fetchable with plain `curl`; not Character.AI.

Stop rule: fewer than five qualify after the full HN list, and the experiment stops without billed calls.

**Name stripping** (`build_pack.py`). In every pack, the company's name, product names, domain names and founders' names (taken from the home page and the write-up) are replaced by `[Company]`, `[Product]`, `[domain]`, `[Founder]`; case-insensitive, including possessives. Vendor names (AWS, Stripe, Postgres) are kept: they are the signal.

**Recognition check.** Before the answers, one fresh session per company (Opus 5.5, cap $0.20) gets the stripped pack and is asked which company it is, with a confidence, or "unknown". A correct name with medium or high confidence marks the company as **recognised**. Results are reported for all six and for the unrecognised ones alone.

**Conditions**, as E-052: N gets the real name and one-line description (memory alone); A gets the stripped pack; C gets the stripped pack and the system-design brain. Template T as fixed in design.md.

**Predictions** (frozen with this file). Same three as E-052, on all six companies:
1. A minus T in mean recall at least 0.10: inferred diagrams carry information beyond a template; otherwise they are mostly a template.
2. N below 0.20 and at least 0.10 below A: the pages, not memory, carry the inference; otherwise the result says what the model remembers.
3. C minus A: +0.05 or more with no more contradictions means the brain helped; within ±0.05, no measurable difference; −0.05 or less, it hurt.
If the predictions read differently on the unrecognised companies alone, both are reported and the unrecognised reading is the one carried into the Limits.

**Cost.** About $8 (6 recognition checks, 18 answers, 24 scorings). Stops if the total passes $15.

**Limits** (added to E-052's). A write-up from 2023 to 2025 may no longer describe the system the 2026 pages reflect; what the pages show and the write-up does not mention counts as neither recall nor contradiction, and a page fact the write-up contradicts would count against the answer, so older write-ups make the test harder, not easier. The model may have read the write-up in training; condition N and the recognition check measure that but cannot rule it out.
