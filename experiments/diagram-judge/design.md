# E-073 · Do the software-diagrams skill and a gentle opening make a design easier to read? (T-040, T-041)

**Why.** In E-067 the user rated the round-trip first-release designs and marked one down for "diving right in" without pacing; the user also asked for better diagrams, and the diagrams brain and the software-diagrams skill (E-072) were built for that. Neither change has been read by a person. In E-067 the page showed each diagram as Mermaid source text, not as a picture.

**Material.** For each of the two companies rated in E-067 (co5 and co9), two versions of the same round-trip first-release design:
- **R**, as rated in E-067 (`rt_test.final(slug, "R")`): one diagram, no title, key or caption.
- **R′**, the same text with two changes only: (1) a plain opening paragraph of at most 120 words before everything else (what the product is, who it is for, what this first release must prove), and (2) R's one diagram replaced by a set drawn with the software-diagrams skill (a context diagram, then one diagram of the core path), each introduced by one sentence and captioned, passing `check.py` with no errors and rendered and looked at. The diagrams show only what R's text and diagram already say. Every other word of R is kept as it is.
R′ is written by the card author (Claude, in this session), who has read the user's E-067 notes. Both versions' diagrams are rendered as images on the page.

**Blindness.** Labels A and B per company by `random.Random("E-073-<company>")`; the key stays local (`local/key.json`, gitignored) and its hash is committed before the user rates. The versions differ visibly in style, and the user knows what was built, so the user may recognise R′; this is a limit, not a flaw to hide.

**Questions** (per company, each version scored 1–10):
1. **Overall**, E-067's criterion word for word (useful to hand a founding team of two to four engineers who start building next month).
2. **Easy to follow from the start**: does it say what the product is and for whom before the detail, in plain words, at a pace you can follow?
3. **Diagrams**: can you tell from the diagrams alone what the system is, who uses it and how the main path works?
Plus which version you would hand over, and notes.

**Predictions** (frozen with this file; a tie is not a win):
1. **Diagrams.** R′ scores above R on question 3 for both companies: the skill's diagrams read better to this reader. For neither: they do not. One: mixed.
2. **Opening.** R′ scores above R on question 2 for both companies: the gentle opening helps. For neither: it does not. One: mixed.
3. **Overall** (question 1) is reported with no bar; the content is the same, so any difference is the presentation's.

**What follows.** If prediction 1 holds, the software-diagrams skill's Limits say a reader preferred its diagrams on two designs, and crafter's step 4 drops "being tested". If prediction 2 holds, the gentle-opening rule (T-041) goes into the other brains' output sections. If either fails, the user's notes decide what changes.

**Limits.** One reader, two designs, the reader knows the purpose and may recognise R′; R′ is by the same model that wrote R and the skill.
