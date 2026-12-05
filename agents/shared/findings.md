

## [E-054] Finding: young funded companies' job postings rarely name their stack

_Date: 2026-12-05_

Of the first 60 companies in a seeded draw from YC's 2025–2026 batches (not developer tools or infrastructure), 14 had engineering postings on Ashby, Greenhouse, Lever or YC's jobs page, and only 2 of those named 8 or more technologies; three postings of 230 to 707 words named none (experiments/reverse-arch/results.md).
- With [E-052] and [E-053]: for companies funded since 2025, neither published write-ups nor job postings give a ground truth at six or more companies; postings may for larger companies.
Confidence: medium (60 companies, one draw).

## [E-055] Finding: a company's public pages do not reveal its stack; a generic template does better

_Date: 2026-12-05_

Ten YC companies (50+ staff, not infrastructure vendors); architecture inferred by Opus 5.5 and scored blind against the technologies in each company's engineering job postings. Recall: generic startup template 0.477, name alone 0.429, pages and system-design brain 0.333, pages 0.307 (experiments/reverse-arch/results.md).
- All three frozen predictions read against inference: pages below the template (−0.169), memory above the pages (+0.122), brain no measurable difference (+0.025).
- Reading the pages narrowed answers (18.6 technologies named against 27.7 from the name alone) without raising the share the postings confirm (0.21 against 0.25).
- Untested reason: product pages show what a company sells and integrates with, not what it runs.
Confidence: medium (ten companies, one answer each, Claude models throughout; postings are an incomplete record of a stack).

## [E-056] Finding: marketing pages show what a company sells and the core capabilities behind it, but not its supporting features

_Date: 2026-12-05_

Capability maps for ten YC companies, written from marketing pages only, covered 0.72 of the product sections in the seven companies' own API references or help centres (median 0.69; bar 0.70, cleared by less than one marking call). Every core capability was in the maps; the misses were admin and supporting features, workflow features around the core, and side products absent from the main pages (experiments/reverse-arch/results.md).
- Set against [E-055]: the same pages recover a company's offering well and its technologies badly.
- One business-model inference (a cloud-reselling "billing partner model") was confirmed by the docs.
Confidence: medium (one author wrote and marked; seven companies).
