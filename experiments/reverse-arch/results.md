# E-052 results · inferring funded companies' architectures from public pages (T-031)

_2026-12-05. Design: [design.md](design.md), frozen in 2c4877e, with two deviations recorded before the material they changed was read (a7a141c, c2be816). No billed calls: $0._

**The stop rule fired.** The design needed at least five VC-funded application companies whose own engineers published a whole-system architecture write-up dated 2026-07-01 or later (after the answering model's training cutoff), naming at least 8 components. None was found:

| Route | Screened | Qualified |
|---|---|---|
| Web search: 6 fixed and 10 extra queries | about 30 candidate pages | 0 |
| engineeringblogs.xyz front page (406 feeds) | 300 newest posts | 0 |
| Hacker News search API: stories since 2026-07-01, 20+ points, architecture-style titles | 94 stories | 0 |

What did turn up after the cutoff, and why each was out:
- **Infrastructure vendors writing about their own systems** (a database, a streaming platform, a CDN, a notification service, an application runtime). Excluded by criterion 3: their docs already describe their internals.
- **One-component posts** (a realtime layer, a filesystem for an agent, a proxy). Fail criterion 2.
- **Vendor case studies about a customer** (for example a database vendor's write-up of a fintech's analytics pipeline). Written by the vendor, and about one slice of the system.
- **Older write-ups** (2025 or before July 2026), which the answering model may have read in training.

The screen log with names and reasons is kept locally (`selection.json`, gitignored, as the user chose for company-specific material).

**What this says.** Funded application startups rarely publish how their whole system is built, and the few who do are hard to find within months of publication with a web-search tool, an engineering-blog aggregator or Hacker News. A test scored against companies' own post-cutoff write-ups is therefore not feasible at six companies with these sources. Diagrams inferred for funded companies stay unchecked unless the ground truth comes from somewhere else: older write-ups with the company's name removed from the pages, or people who know the system.

**Limits.** The search tool covers recent pages thinly; a paid news or search API, or a longer wait for indexing, might find candidates these routes missed. The screen was applied by the card author.

# E-053 results · older write-ups, name-stripped pages (T-031)

_2026-12-05. Design: [design-e053.md](design-e053.md), frozen in 18b28d4. No billed calls: $0._

**The stop rule fired again.** The Hacker News search API returned 548 stories from 2023-01-01 to 2026-12-05 with 50 or more points and an architecture-style title (391 after dropping news, academic and social-media domains). Read newest first, at most one could meet the criteria, against five needed:
- one subsystem of a company that sells infrastructure for AI agents (2026), unverified;
- a game studio's whole-system post (2024), but the studio was acquired and has no venture round since 2025;
- one-component posts from small companies (an app generator, a Swift interpreter);
- infrastructure vendors (a PaaS, a tunnelling service, a JavaScript runtime and registry);
- a cloud vendor's post about two other companies' systems (not their own engineers).

Only 7 stories since 2023 with "how we built" in the title reached 50 points. Whole-system write-ups by funded application companies are rare in either period, so ground truth for this test has to come from a source other than such write-ups.

# E-054 results · stacks inferred from public pages, scored against job postings (T-031)

_2026-12-05. Design: [design-e054.md](design-e054.md), frozen in 09f8f9c. Spent $0.05 (nine extraction sessions); no answers or scorings were run._

**The stop rule fired.** Of 1,163 eligible YC companies (Winter 2025 to Fall 2026 batches, active, not developer tools or infrastructure), the first 60 in the seeded order were screened:

| Step | Companies |
|---|---|
| Engineering postings found (Ashby 4, Greenhouse 1, YC jobs page for the rest) | 14 of 60 |
| ...and at least two site pages for the pack | 9 |
| ...and postings naming at least 8 technologies | **2** (12 and 14 technologies) |

Six were needed. The other seven checklists held 0 to 7 technologies; three postings of 230 to 707 words named none ("you'll work across the entire engineering stack"). The extraction was checked by reading one of the empty postings: it does not name its stack.

**What this says.** Companies one or two years past their YC batch mostly have one or two engineering openings, and those postings describe the role, not the stack. Job postings are a usable ground truth only for larger companies.

Scripts (`pick.py`, `probe.py`, `extract.py`, `build_pack.py`, `run.py`, `score.py`, `common.py`) are kept for a rerun on a different population; the screen log and postings stay local.

# E-055 results · stacks inferred from public pages, scored against job postings, larger YC companies (T-031)

_2026-12-05. Design: [design-e055.md](design-e055.md) (frozen ddd9eb4; postings cap recorded before extraction, 1d18723); inputs hashed before any answer ([frozen-inputs-e055.sha256](frozen-inputs-e055.sha256), b6ae37a). Cost $16.97 (including E-054's $0.05); the user raised the cap from $15 to $17.50 when it was reached with 14 scorings left._

Ten YC companies (active, hiring, 50+ staff, not infrastructure), the first ten in the seeded order whose engineering postings name 8 or more technologies (8 to 30; first 14 extracted). Each company's architecture was inferred three ways by Opus 5.5, and each answer, plus a fixed generic startup template, was scored blind by Opus 5.5 against the technologies named in the company's postings.

| Condition | Recall (frozen judge, 1 / 0.5 / 0) | Strict name match (secondary) | Technologies named | Share confirmed by postings | Contradicted claims |
|---|---|---|---|---|---|
| T2 template (same text for all) | **0.477** | 0.367 | 31.0 | 0.20 | 6 |
| N name and one-liner only | 0.429 | 0.363 | 27.7 | 0.25 | 2 |
| C pages and system-design brain | 0.333 | 0.244 | 19.4 | 0.22 | 3 |
| A company's public pages | 0.307 | 0.213 | 18.6 | 0.21 | 1 |

1. **Prediction 1 fails.** Pages minus template: −0.169 (pages lower for 7 companies, higher for 2). The technologies in a diagram inferred from a company's public pages are less of its real stack than a generic React, Python, Postgres and AWS default.
2. **Prediction 2 fails.** The name alone (0.429) beat the pages by 0.122 and was lower for only 1 of 10 companies. The model knows something about these older companies, and reading their pages narrowed the answer to fewer technologies (18.6 against 27.7) without raising the share confirmed.
3. **Prediction 3: no measurable difference.** Brain minus pages: +0.025, within ±0.05, with 3 contradictions against 1.

A possible reason, not tested: product pages show what a company offers and integrates with (payment rails, CRMs, partner APIs), while engineering postings name the internal stack; the pages pull the answer toward the first.

**Checks.** Two checklists were read against their postings by hand (8 and 14 items): every item is in the postings and no named technology was missed; 3 of the 22 items (REST twice, JSON) are styles or formats the rule would have left out. The name-only sessions made no web searches or fetches (24 refused shell commands). One pack held null bytes from a fetched page; they were stripped when sending, and the run resumed from that company.

**Limits.** Ten companies, one answer each. Postings name what a company hires for, not everything it runs, so an answer can be right about technologies the postings omit (the low confirmed shares, 0.20 to 0.25, are a floor, not a precision). The scorer, extractor and answering model are all Claude models. Boxes only: services and data flows were not scored.
