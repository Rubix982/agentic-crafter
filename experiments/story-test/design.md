# E-088 · Does one story instruction make Claude's explanations easier for the user to read?

Card 249, ticket E-088, thread T-054. Frozen before any billed call; hashes in frozen.sha256.

**Why.** In E-087 the user preferred plain explanations to the writing brain's in 7 of 8 blind pairs, said the chosen ones "were just easier to read without too much technical verbosity", and asked for explanations told as a story: why it matters, a mystery, a turn, an end.

**Arms.** Same eight topics as E-087 (experiments/writing-test/topics.json). A: E-087's plain prompt, word for word, fresh calls (the user has read E-087's plain answers). S: the same prompt plus the story instruction in run.py (`STORY`). Opus 5.5, no tools, $0.40 cap per call, one call at a time, stop before any call once the total passes $1.50.

**Reading.** The shared page (experiments/blindpair.py): pairs side by side as X and Y, seeded "E-088-<topic>", click sentences reread, pick X, Y or equal.

**Decision rule.** Story preferred in 7 or 8 of 8: adopt the instruction as the standing rule for explanations. In 0 or 1: drop it. Otherwise: no clear difference at this size. Check that the instruction took, stated in advance: S carries fewer symbols, single-letter variables and numbers per 100 words than A (`run.py density`); if not, the instruction did not take, whatever the preference.

**Limits known in advance.** One reader, who asked for this style and knows which instruction is being tested; eight topics in mathematics and statistics; one sample per arm. A story-shaped answer may be recognisable as the S arm from its shape alone, so this tests the instruction with the reader partly aware of it.
