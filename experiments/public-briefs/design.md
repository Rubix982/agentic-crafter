# E-051 · Do the revised brain workflows hold on other people's questions, under two judges? (T-027)

**Why.** With the revised workflows (write the answer first, then check it against the cards, sources in one closing line), the three brains' answers scored level with or above plain answers under one Opus 5.5 judge: company −0.04, system design +0.96, coding −0.33 out of 10 (E-046, E-047, E-050). Every question in those tests was written by the card author, and the revisions were written after reading that judge's complaints. This test changes both: questions real people asked, and a second judge.

**Questions** (`select.py`; the rule is fixed here before any fetch). Plain `curl`, public APIs, no keys. Posted between 2026-01-01 and 2026-11-30 UTC. Text is third-party, so it stays in `sources/` (gitignored); the repo keeps URLs, the selection log and SHA-256 hashes.
- **Company brain: Ask HN posts** (hn.algolia.com search API, `tags=ask_hn`), found by any of the queries startup, founder, SaaS, customers, pricing, co-founder, fundraising, side project; at least 5 points; post text of at least 100 words. Ranked by points; screened in that order; the first eight that ask for advice on a decision the poster faces about their own company, startup or product are taken.
- **System-design brain: Software Engineering Stack Exchange** (api.stackexchange.com `search/advanced`, `site=softwareengineering`), tagged any of architecture, design, microservices, database-design, scalability, distributed-system; score at least 2; body of at least 100 words. Ranked by score; the first eight that ask how to design or structure a system or a major part of one, for the poster's own project, are taken.
- **Coding brain: Code Review Stack Exchange** (`site=codereview`), tagged any of python, javascript, typescript, go, java; score at least 2; body of at most 8,000 characters. Ranked by score; the first eight that ask for a review or improvement of code the poster wrote are taken.
- Every taken question is read in full before any run. A question that contains instructions addressed to an AI, or commands to run, is skipped with a note: brain sessions can run `python3`. Every skip and its reason goes into `selection-log.md`.
- The question is given as its title, a blank line, then its body as plain text (HTML stripped, code blocks kept).

**Conditions** (`run.py`), Opus 5.5, `claude -p --bare` in an empty temporary folder, one answer per question:
- **A, plain** and **P, placebo:** the prompts and word caps of the earlier test for that brain (company 400 words, E-035; system design 600, E-047; coding 600 with code, E-050).
- **C, brain:** that test's brain prompt word for word, with the brain's live SKILL.md appended (which now carries the revised workflow). Brain sessions may run `python3`, `cd` and Read, with `--add-dir` for the brain's folder (E-049: tried here; refused commands are counted).

**Judging** (`judge.py`). For each brain, the judge prompt of its earlier test, unchanged (company: `experiments/company-test/judge.py`; system design: `experiments/sd-judge/judge.py`; coding: `experiments/code-judge/judge.py`), read from those files at run time. Seeded order as before; each question judged twice with the order rotated. Two judges: Opus 5.5 (as before) and Sonnet 5.5. So each brain-and-judge cell has 16 judgments.

**Predictions, fixed before any fetch.**
1. **Holds.** In a cell, the revised workflow holds if C − A is above −0.5. The workflows **hold beyond the author's questions** if at least five of the six cells hold; **mixed** if three or four; **do not hold** if two or fewer.
2. **Still using the cards.** In each brain, at least 6 of 8 C answers cite a page or name a source from that brain (each experiment's `score.py` pattern list).
3. **Judge agreement** is reported (the share of judgments where Opus and Sonnet pick the same best answer), with no bar.

**What follows.** Hold: each SKILL.md's Limits says the revised workflow held on public questions under two judges, with the numbers. Mixed or not: the Limits name the brains and judges where it failed, and the README's claims are narrowed to the author's questions.

**Cost.** About $17 (24 plain, 24 placebo and 24 brain answers; 96 judgments). Caps per call: brain answers $1.50 (system design) or $1.00, plain and placebo $0.40, judgments $0.30. The run stops if the total passes $30.

**Limits.**
- Posts from January to June 2026 may be in the models' training data, with their published answers; plain and brain answers would both benefit.
- Selection is by a fixed rule, but the screen ("asks for advice on their own decision") is applied by the card author.
- Two judges, both Claude models; a judge from another model family, or a person, would need an account or the user's time, and is left to the user.
- One answer per question and condition; eight questions per brain.
