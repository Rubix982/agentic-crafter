# E-055 · E-054 rerun on larger YC companies (T-031)

**Why.** E-054 stopped because young companies' engineering postings rarely name their stack (2 of 60 named 8 or more technologies). The user chose to rerun the same design on larger YC companies, whose postings usually do.

**Changed from [design-e054.md](design-e054.md)** (everything else is unchanged: criteria 1 to 3, ground-truth extraction, pack, template T2, conditions N, A and C, scoring, predictions, $15 cap):
- **Eligible:** any batch; status Active; flagged hiring; team size at least 50; same exclusions (developer tools, infrastructure, databases, DevOps, cloud; Character.AI). 262 companies in the dataset fetched for E-054 (counted before any of their pages were fetched).
- **Order:** sorted by slug, shuffled with `random.Random("E-055")`.
- **Criterion 1 of E-052 (a venture round since 2025) is not checked:** every company is YC-backed and active with 50+ staff, which in practice means later venture rounds, but their dates are not verified.
- **Stop rule:** fewer than six qualify among the first 60 drawn.

**Added limit.** These companies are older and better known, so the model is more likely to have read about their stacks; condition N measures how much of each score memory alone reaches.

**Deviation (2026-12-05, after the screen, before any extraction).** Some boards are very large (one company's engineering postings run to 162,000 words), past what the $0.10 extraction call can read. Extraction and scoring therefore see the first 15,000 words of engineering postings, in the board's order, cut at a posting boundary where one falls within the cap. The checklist is the technologies named in that text.
