# E-073 · Results (rated 2026-12-06)

**Run.** The user rated two versions of each of two first-release designs (co5 and co9 from E-067), side by side on a local page: R, as rated in E-067, and R′, the same text with a plain opening (99 and 95 words) and R's single diagram replaced by two diagrams from the software-diagrams skill (a context diagram and one of the core path, each introduced by a sentence and captioned). Both versions' diagrams were shown as rendered images. Labels by seeded shuffle; the key's hash was committed (9e19793) before the user saw the page, and checked before scoring. At the user's request the page was rebuilt as three side-by-side panels before rating; the labels did not change. No billed calls.

| | co5: R′ vs R | co9: R′ vs R |
|---|---|---|
| 3. Diagrams | **10 vs 5** | **10 vs 6** |
| 2. Easy to follow from the start | **8 vs 5** | **10 vs 5** |
| 1. Overall (E-067's criterion) | 9 vs 5 | 8 vs 8 |
| Would hand over | R′ | R′ |

**Predictions.**
1. **Diagrams: holds.** R′ above R for both designs: the skill's diagrams read better to this reader.
2. **Opening: holds.** R′ above R for both designs: the gentle opening helps.
3. **Overall** (no bar): R′ higher for co5, tied for co9. The content was the same, so the co5 difference is the presentation's.

**The user's notes.** On co5: R′ "focuses heavily on the intuition from the diagrams"; R's diagram "explains the internal flows before explaining the use cases. I gave up on it." On co9: R "says, Client talks to the CDN ... no need to directly head into just in depth, just what the client does and what is the client served with." Both notes say the same thing: context before internals.

The co5 note also names what is still wrong in both versions: the sections on what is deferred and on the decisions that prevent failures ("losing capital", "trust") "are great sections, but they are written so succinctly, they don't read like a story", and reading them is "mentally taxing". The test changed only the opening and the diagrams; the body is as compressed as before. Opened as T-044.

**What follows** (as frozen). The software-diagrams skill's Limits report the result, and crafter's step 4 no longer says it is being tested; the gentle-opening rule goes into the system-design brain's Output and the company brain's Workflow (marked as tested on design documents only). The coding brain is left as it is: its answers are code changes, which this test did not cover.

**Plain sentence.** Rating the same two designs blind, the user scored the versions with a plain opening and the new skill's diagrams 10 and 10 for their diagrams against 5 and 6, and 8 and 10 for ease of following against 5 and 5, and would hand over the new version of both.

**Limits.** One reader, two designs. The reader knew what had been built and could probably tell the versions apart (R′ has captions and keys). R′ was written by the same model that built the skill, after reading the reader's E-067 notes. The overall score moved for one design only.
