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
