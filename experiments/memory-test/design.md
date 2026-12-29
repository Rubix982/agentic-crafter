# E-082 · Does the memory brain change answers to real memory problems? (T-049)

**Why.** Across four batches (R-194 to R-197) Claude's recall was right or partly right on 63 of 65 claims, so the memory brain's cards mostly add specifics (thresholds, defaults, which comparison a number belongs to) rather than corrections. It is not known whether answers written with the brain carry those specifics, or avoid the few wrong claims, compared with plain answers.

**Material.** Eight questions written by the card author in a user's voice, describing symptoms, three on CPU and RAM (one of them a data-engineering choice), two on GPU memory, two on low-level code and one on agent memory (questions.json). They are written to need the cards' specifics, so they favour the brain; this is stated as a limit, not hidden.

**Arms.** Opus 5.5, one answer per question per arm, `claude -p --bare --no-session-persistence`, in an empty temporary folder, each told to answer "as an experienced engineer, in at most 500 words".
- **A (plain):** the question only, no tools.
- **B (brain):** the memory brain's SKILL.md appended to the system prompt, Bash limited to python3 and Read, and the instruction to consult the brain (index, then show the cards that bear on the problem) and follow its workflow before answering.

**Cost and stops.** A pilot (q1, arm B, cap $1.50) sets B's cap to max($1.00, 2 × its cost); A's cap is $0.40. If the pilot costs more than $0.45, only the first six questions run (frozen order). One call at a time; no call starts once the running total passes $5.

**Measures, from key.json, frozen before any call.** For each answer: (1) how many of the question's 4 specifics it states (0–4); (2) whether it makes the question's trap claim (0/1; q7 has none). Answers are copied under seeded random labels and graded blind to arm by the card author, then unblinded. Also reported: words per answer, cards shown by B, cost.

**Predictions** (a tie is not a win):
1. **Specifics.** The brain carries its specifics if B's mean is at least 1.0 higher than A's and B scores higher on at least 5 of the questions run (4 of 6 if six run); it does not if the mean difference is under 0.5 or B is higher on fewer than half; otherwise partial.
2. **Traps.** Reported as counts per arm, with no bar (too few to test).

**What follows.** If 1 holds, the memory brain's Limits and the README say answers with it carried more of its specifics in this test (with the limits below). If it fails, they say so, and the logs are read for whether the cards were opened at all. Either way T-049 is answered.

**Limits.** One answer per arm per question; questions, key and grading all by the card author, who wrote the cards; the key is drawn from the cards (except q5's fourth specific, common practice), so (1) measures delivery of the cards' specifics, not whether answers are better overall; a person or another model would be a better judge of usefulness.
