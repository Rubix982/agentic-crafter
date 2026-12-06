# E-081 · Does the body of a design read better as a story? (T-044)

**Why.** Rating the designs in E-073, the user found the sections on what is deferred and on the decisions that prevent failures ("losing capital", "trust") valuable but "written so succinctly, they don't read like a story", and "mentally taxing". E-073 changed only the opening and the diagrams. It is not known whether the same content, written as short chains, reads better to this reader, or what it costs in length.

**Material.** For each of co5 and co9, two versions:
- **R′**, exactly as rated in E-073 (the version the user preferred for both).
- **R‴**, the same text with two sections rewritten and nothing else changed: the deferred section, and the decisions grouped by the failure each prevents. In R‴ each failure group becomes one short paragraph in a fixed order: what is at stake, what goes wrong without the decision (one concrete case), then the decisions; each deferred item says what it is, why it can wait, and what would bring it back. Every decision and deferred item in R′ is kept; no new design facts are added. A script checks the keep rule mechanically (each decision's key terms present in R‴) before the page is built. R‴ is written by the card author (Claude, in this session), who has read the user's notes.

**Page.** As E-073's last page: three panels (Version A, Version B, the rating), one company per tab, labels by `random.Random("E-081-<company>")`, the key local (gitignored) with its hash committed before the user sees the page; both versions' diagrams rendered.

**Questions** (each version, 1–10):
1. **Overall**, E-067's criterion word for word.
2. **Follow the reasons:** in the sections on what is deferred and on preventing failures, can you follow why each decision is there?
3. **Effort:** how easy are those sections to read without going back over them?
Plus which version you would hand over, and notes.

**Predictions, fixed before R‴ is written** (a tie is not a win):
1. **The story body helps** if R‴ scores above R′ on question 2 for both companies; **it does not** if for neither; **mixed** if one.
2. Question 3 and overall are reported with no bar, with the word count of each version.

**What follows.** If prediction 1 holds, the system-design brain's Output and crafter's round trip say to write the deferred and failure-prevention parts as short chains (stake, what goes wrong, the decision), and the memory of the user's reading preference records it. Otherwise the user's notes decide.

**Limits.** One reader, two designs; the reader knows the purpose and may recognise the rewrite; R‴ is by the same model that wrote R′ and the brains.
