---
name: writing-brain
description: A reference on writing for a reader, and on how classic papers and math books explain hard problems, from checked sources: who the reader is (the curse of knowledge); the main point in the title; context before content; old information before new; subject near its verb; the action in the verb; when the passive is right; one idea per sentence and one name per thing; stale phrases and Orwell's rules; documentation by kind (tutorial, how-to, reference, explanation); headings and lists; testing on a reader; and the moves of Darwin, Einstein, Shannon, Turing, Watson and Crick, Feynman, Knuth with Halmos, Axler and "Zoom In". From Gopen and Swan, Research Debt, the US plain-language guidelines, Google's Technical Writing One, Diátaxis, Orwell and Mensh and Kording; every quote checked, with 28 reference passages. Use when revising a draft for a problem someone has named (hard to follow, wordy, badly ordered, jargon, a renamed term, a missing why), when splitting documentation into pages, or when asked what a writing guide or one of these papers actually says. Do not use it to draft explanations: in a blind test the user preferred explanations written without it in 7 of 8 pairs.
---

# Writing brain

Cards on writing for a reader, each with its question, what it drives, if → then branches, when to skip it, a story from the source, a line saying whether code could check it, and quotes checked against the saved document. Twenty-three cards as of 2026-12-31: fourteen from writing guides (`write.*`) and nine from classic papers and math books that describe hard problems simply (`explain.*`), each with the passage that does it.

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables.
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top cards for a writing question.
- `show ID...`: the whole card, then where each quote was checked.
- `page DOC`: the saved source, if it is on this machine; otherwise its URL and the recorded checks.
- `python3 <this skill's folder>/check.py FILE`: run on a draft before handing it over. It warns on verbs hidden in nouns, noun strings and acronyms used before they are spelled out, and notes sentences over 40 words or with two semicolons; each line names the card that explains the fix. A flag is a question, not a verdict: read the card's branches before changing the sentence.
- `passages`, then `passage ID...`: two dozen whole passages (a paragraph or a few) from the sources, such as Shannon's requirements for a measure of information or Orwell's Ecclesiastes in "modern English"; `show` lists a card's passages. Read one when the card's move needs to be seen at length.

## Workflow

**Tested (E-087).** Opus 5.5 explained eight hard ideas (the most upvoted "intuition" questions on Mathematics and Cross Validated) once plainly and once after reading these cards and running `check.py`. Judging blind, as a reader learning each idea, the user preferred the plain explanation in 7 of 8 pairs, the brain's in none, with one tie. So the brain is a reference, not a recipe for drafting:

1. **Draft without it, as a story.** Do not read the cards before writing an explanation, and do not run `check.py` as a drafting step. Follow this instruction, which the user preferred in 8 of 8 blind pairs against plain explanations (E-088): "Tell it as a short story. Open on why this idea matters and what is puzzling or unknown about it, so the reader has a question to hold. Then give the clues, the turn where the obvious view fails or the key idea lands, and an end that says what is now settled and what is not. Use only as many symbols, letters standing for numbers and worked numbers as the story needs."
2. **Use a card when a specific problem has been named**, by the user, a reviewer or a sentence someone had to reread, and only the card for that problem:
   - sentences hard to follow → write.old-before-new, write.subject-near-verb, write.action-in-the-verb, write.one-idea-at-a-time;
   - wordy or stale → write.stale-phrases, write.action-in-the-verb;
   - terms, acronyms, renamed things → write.one-name-per-thing;
   - active or passive → write.active-or-passive (the sources disagree; the card says where);
   - documentation pages → write.documentation-by-kind, write.headings-and-lists;
   - a piece with no clear point or order → write.point-in-the-title, write.context-before-content;
   - a passage that will not come out → write.when-it-will-not-come-out;
   - mathematics or formulas in prose → explain.words-around-symbols;
   - claims ahead of the evidence → explain.claims-that-could-be-wrong.
3. **Use the passages and quotes to say what a source says**, with its wording exact, for example when someone asks what Gopen and Swan or Shannon actually wrote.
4. **Run `check.py` only when asked.** In E-087 its flags did not track the reader's preference: the plain versions carried more flags (19 against 11) and were preferred.
5. **Keep the sources out of the writing.** The finished text does not cite this brain or its cards; tell the user in your reply which points the cards changed, with their sources.

## Limits

- Fourteen guide cards from web sources and papers (R-198); eight exemplar cards (R-199) from Darwin (Gutenberg's first edition), Einstein (the 1923 translation), Shannon (the 1998 re-typeset reprint), Feynman (Caltech's scan; quoted passages transcribed from the page images), Knuth, Larrabee and Roberts (including Halmos's guest lecture), Axler (open access) and "Zoom In"; and (R-200) Turing, from the user's retyped copy (only passages free of visible typing errors are quoted), and Watson and Crick, from the user's scan, transcribed from the page images.
- Recall of the exemplars before reading (R-199): 15 supported, 1 partly, 0 wrong; twelve famous sentences recalled word for word all had every word right, but two lost the original's italics and two their quote marks. Nature's own landing page misquotes Watson and Crick's most famous sentence (an extra "that"); the printed page does not. Quote from the source, not from memory. Williams's Style and Pinker's The Sense of Style are not included: there are no copies on this machine to check quotes against.
- Quotes are checked character for character, emphasis included (`writing_audit.py`, strict pass). Gopen and Swan are quoted from a retyped copy (a Word file from 2011 hosted at UC San Diego; the publisher's page refused automated requests), not the printed 1990 article: their wording is checked against that copy only, and its italics are lost.
- Recall before reading (R-198): of 20 claims written from memory, 19 were supported and 1 partly (the name of one Diátaxis axis); none was wrong. Claude already knows these sources well; the cards add their exact wording, their stories and their disagreements.
- The plain-language guidance is split: the current digital.gov guide has dropped some of the 2011 guidelines (must, not shall; addressing the reader as "you"), which are cited from the GSA's own archive.
- Reference passages (E-085, R-200): 28, cut by `passages.py` from the saved sources by their first and last words and fingerprinted in `passages.lock.tsv`; footnotes they point to are appended. The 11 from public-domain or openly licensed sources (Darwin, Einstein, "Zoom In", "Research Debt", Mensh and Kording, Axler) are published in `passages-public/` with their licences; the 17 others stay on the machine that fetched the sources. Passages with mathematics (Shannon, Axler) and all of Feynman and Watson and Crick were transcribed by Claude from the page images; a person's second reading would catch a misread that the checks cannot.
- The check (E-086) was calibrated by a rule frozen before it ran, on 17 examples the sources label as bad and on the reference passages: hidden verbs and noun strings caught 5 of 5 (warning), acronyms raised one flag in 3,751 words of exemplars (warning), long sentences caught 3 of 3 but also Darwin, Einstein, Feynman and the King James Bible (note only). Passives were dropped (the exemplars use more than the bad examples do) and so were Orwell's stock phrases (his lists caught none of his own five specimens). Subject-verb distance needs a parser and is not built. Results: experiments/writing-check/results.md.
- The story instruction in step 1 was tested once (E-088): the same reader, the same eight topics, one sample per arm; story preferred in 8 of 8 ($0.90). It halved symbols and variables (2.6 against 5.2 per 100 words) but not worked numbers (5.3 against 5.1). The reader had asked for this style and could see which answers were stories.
- Tested on output once (E-087): one reader (the user), eight explanations of mathematics and statistics, one sample per arm; plain preferred in 7 of 8, the brain in 0, one tie ($2.92). Which part hurt (reading cards before drafting, the check, or the longer process) is not separated. Each card's `check:` line marks rules code could test (subject-verb distance, hidden verbs, noun strings, passives, stock phrases, acronyms before definition); none of those checks is built yet.
