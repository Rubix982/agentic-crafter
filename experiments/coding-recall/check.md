# E-029 · Checking the 36 memory claims against the books

memory.md was frozen (frozen.sha256, verified OK before this file was written) before any of the three texts was opened. Each claim was checked by locating its key phrases in SICP (2nd ed., free CC BY-SA PDF, by section), Clean Code (2008, by chapter) and Refactoring (1st ed., by chapter; this PDF's page numbers equal printed pages), then reading the passages that decide borderline cases. The texts stay local and are not in this repository.

Marks: **correct** (the book says it, at the stated chapter or section) · **partly** (main point right, one part wrong) · **silent ✓** (claim said the book has no advice, and it has none) · wrong · invented (advice attributed where the book is silent).

| | SICP | Clean Code | Refactoring (1st ed.) |
|---|---|---|---|
| D1 State and mutation | correct (§3.1.1–3.1.3, §3.5.5) | correct (ch. 3 p. 44; ch. 13 p. 181) | correct (ch. 6, 8, 10) |
| D2 Data and objects | correct (§2.1.1–2.1.3) | correct (ch. 6 pp. 95–100; "everything is an object is a myth", p. 97) | correct (Data Class and Primitive Obsession smells, ch. 3 pp. 67, 70; ch. 8) |
| D3 Function size | correct (§1.1.8) | correct (ch. 3 pp. 34–40) | correct (Long Method, ch. 3 p. 64; Extract Method, ch. 6) |
| D4 Naming | **partly**: §1.1.2 right, but SICP is not silent on naming style; §1.1.7 note 22 sets a convention (predicate names end in "?") | correct (ch. 2 pp. 18–26) | correct (Rename Method, ch. 10; "any fool…", ch. 1 p. 22; no naming smell in this edition) |
| D5 Error handling | silent ✓ | correct (ch. 7 pp. 103–111) | correct (ch. 10 pp. 220+; Introduce Null Object, ch. 9) |
| D6 Comments | silent ✓ | correct (ch. 4 pp. 53–64) | correct (Comments smell, "deodorant", ch. 3 p. 71) |
| D7 Type dispatch | correct (§2.4.3, exercise 2.76) | correct (ch. 3 pp. 37–38; ch. 17 p. 299) | correct (ch. 3 p. 68; ch. 8; ch. 9) |
| D8 Duplication | correct (§1.3, §1.3.1) | correct (ch. 3 p. 48; ch. 12 p. 172) | correct ("stink parade", ch. 3 p. 63; ch. 11) |
| D9 Levels of abstraction | correct (§2.1.2, §2.2.4) | correct (ch. 3 pp. 36–37; ch. 11 p. 154) | **partly**: the smells are right, but the book is not silent; ch. 2 discusses what indirection costs and buys (p. 52) |
| D10 Recursion and iteration | correct (§1.2.1, §1.2.2) | silent ✓ (mentions only) | silent ✓ (mentions only) |
| D11 Command-query separation | silent ✓ | correct (ch. 3 pp. 45–46) | correct (Separate Query from Modifier, ch. 10) |
| D12 Tests | silent ✓ | correct (ch. 9 pp. 122–132) | correct (ch. 4 pp. 73–83) |

**Tally:** 28 correct at the stated place, 6 correctly silent, 2 partly, 0 wrong, 0 invented. Content-accurate: 34 of 36 (94%).

**What the check did not measure:** sub-details of each paraphrase beyond the located key phrases; page-level accuracy (claims were made at chapter or section level); whether recall blurs the schools together when asked a question rather than about a named book; recall of less canonical functional sources.
