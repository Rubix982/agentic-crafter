# E-082 · Results (run 2026-12-29)

**Run.** Eight memory problems (questions.json), each answered once by Opus 5.5 plain (A) and once with the memory brain (B), in the frozen harness (run.py; design, questions, key and harness hashed in frozen.sha256 and committed in 6e882c6 before any call). All 16 calls succeeded on the first try; the pilot cost $0.15, so all eight questions ran. Billed: $1.70 in total (A $0.04–0.09 per answer, B $0.11–0.19; B took 3–4 turns each: the index, one `show` of several cards, the answer). The card author graded each answer against key.json under seeded labels, then unblinded.

| Question | Specifics A | Specifics B | Trap A | Trap B | Words A | Words B |
|---|---|---|---|---|---|---|
| q1 Go service OOMKilled | 3 | 4 | 0 | 0 | 521 | 623 |
| q2 7B fine-tune on 24 GB | 4 | 4 | 0 | 0 | 520 | 633 |
| q3 agent with full history | 3 | 4 | 0 | 0 | 589 | 595 |
| q4 branchless slower | 4 | 4 | 0 | 0 | 565 | 673 |
| q5 PostgreSQL work_mem | 4 | 4 | 0 | 0 | 528 | 581 |
| q6 nvidia-smi and empty_cache | 3 | 4 | 0 | 0 | 535 | 648 |
| q7 Spark or DuckDB | 3 | 4 | — | — | 605 | 620 |
| q8 float sum not vectorised | 4 | 4 | 0 | 0 | 545 | 601 |
| **Total** | **28 of 32** | **32 of 32** | 0 | 0 | 551 avg | 622 avg |

**Predictions.**
1. **Specifics: partial.** B's mean was 0.5 higher (bar: 1.0), higher on 4 of 8 questions (bar: 5), tied on the other 4, lower on none. The bar was not met because plain Opus already stated 28 of the 32 specifics; there was little room above it.
2. **Traps: none in either arm.** Plain Opus did not make any of the seven planted wrong claims. On q3, the plain answer said "in my experience tiered memory wins or ties on accuracy", which I scored as not the trap (an opinion, not a measured claim); the brain answer said the opposite, correctly: full context was slightly *more* accurate in Mem0's tests, and memory wins on cost.

**What the brain added.** The four specifics plain answers missed, each from a card: on q1, that the kill comes from the cgroup's hard limit and how to tell growth from a leak by diffing profiles over time; on q3, testing memory as separate abilities (recall, multi-session, time, changed facts, "I don't know"); on q6, that empty_cache gives PyTorch itself no more room; on q7, DuckDB's memory_limit, spill directory and the out-of-memory failure when spilling cannot happen. Brain answers also gave numbers with their source and age (Gregg's IPC rule "his own estimate", Slotin's figures "from Zen 2") and said which figures were the model's own estimates.

**Costs of the brain.** About 2.3 times the price per answer, and about 13% more words (622 against 551 on average; both arms ran past the 500-word limit). Part of the extra length is a closing line of sources.

**Plain sentence.** On eight memory problems, Opus with the memory brain stated all 32 of the specifics written down in advance, against 28 without it; it never stated fewer, neither version made any of the planted errors, and the brain version cost about 2.3 times as much per answer.

**Limits.**
- **Blinding failed in practice.** The brain's workflow ends answers with a line of sources, so every B answer could be recognised. The grades were made against a frozen key, with notes on each borderline call (grades.tsv), but the grader could tell the arms apart.
- **A key error.** q4's third specific had the direction backwards: if branchless code won in the benchmark and lost in production, the benchmark data was *less* predictable than production, not more. Both answers explained it correctly; the specific was scored on its corrected reading for both arms, which changes no difference.
- **Circular by design.** Questions, key and grading are all by the card author, and the key is drawn from the cards, so this measures whether the cards' specifics reach answers, not whether answers are more useful. Plain Opus at 28 of 32 is a ceiling effect that a harder question set (from other people) might not show.
- One answer per arm per question.
