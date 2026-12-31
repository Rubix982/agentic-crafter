# E-087 · Does the writing brain make Claude's explanations easier for the user to learn from?

Card 248, ticket E-087, thread T-050. Frozen before any billed call; hashes in frozen.sha256.

**Question.** Opus 5.5 explains eight hard ideas twice: once plainly (A) and once with the writing brain (B: its skill appended, its cards and check.py available, told to consult the explain.* cards and check the draft). The user, reading as someone learning each idea, judges each pair blind.

**Topics.** Not chosen by the card author. The Stack Exchange API's questions tagged "intuition", sorted by votes, on Mathematics (4) and Cross Validated (4); the highest-voted, skipping only questions that ask for books, references or a list (none were skipped). `run.py topics` applies the rule to the saved API results; topics.json holds the titles, scores and links (question text CC BY-SA, linked).

**Prompt (both arms).** The question's title and site, then: explain to a reader comfortable with school algebra who has not studied the subject, about 300 words of plain prose, no headings, no bullet lists, no sources or notes line. Arm B is told to consult the brain first. Any trailing sources or notes line is stripped from both arms before reading.

**Calls.** Pilot B on the first topic with a $1.50 cap; then A capped at $0.40 and B at max($1.00, twice the pilot); one call at a time; stop before any call once the total passes $5. The user approved the spend on 2026-12-31.

**Reading.** reading.html shows each pair side by side as X and Y, the order seeded per topic (key in blind-key.json, not opened before the user's answers are in). The user clicks each sentence they had to reread and picks X, Y or equal; the page copies the answers as JSON.

**Decision rule.** Brain preferred in 7 or 8 of 8: it helps this reader (one-sided sign test p = 0.035 at 7 of 8). In 0 or 1 of 8: it hurts. Otherwise: no clear difference at this size. Rereads are reported as counts per arm.

**Limits known in advance.** One reader, eight pairs, one sample per arm; the reader is also the person the brain was built for; arm B may be longer or styled differently in ways that hint at its arm; topics are mathematics and statistics only.

**Amendment (before the main runs, after the pilot).** The pilot (math1, B, $0.34) tried to pass its draft to check.py with a command starting with `cat`, which arm B's permissions refuse, so its check step may not have run. The B prompt now gives the one allowed form (`python3 check.py - <<'EOF'` ... `EOF`). The pilot's answer is kept as runs/pilot-math1-B-v1.* and not read; math1-B is called again under the amended prompt. Nothing else changed; frozen.sha256 is re-hashed for run.py and design.md.
