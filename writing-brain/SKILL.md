---
name: writing-brain
description: How to write for a reader, and how classic papers and math books explain hard problems simply, from checked sources. Who the reader is (the curse of knowledge); the main point in the title; context before content; old information before new in a sentence; subject near its verb; the action in the verb; when the passive is right; one idea per sentence and one name per thing; stale phrases and Orwell's rules; documentation by kind (tutorial, how-to, reference, explanation); headings and lists; testing on a reader. From Gopen and Swan, Research Debt, the US plain-language guidelines, Google's Technical Writing One, Diátaxis, Orwell and Mensh and Kording; and from Darwin, Einstein, Shannon, Turing, Watson and Crick, Feynman, Knuth with Halmos, Axler and "Zoom In": the problem first, a concrete case, what is set aside, what a definition must do, the arithmetic, the route that shows why, words around symbols, claims that could be wrong. Every quote checked. Use when writing or revising technical prose, documentation, a README, a design document, a paper or a post; when a draft is hard to follow, wordy, badly ordered or full of jargon; when splitting documentation into pages; or when explaining a hard technical, scientific or mathematical idea simply.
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

1. **Name the reader first** (write.who-is-reading): what they know, what they need to do or know afterwards. Everything else follows from it.
2. **Read the index and `show` the cards the task points to**:
   - drafting a piece → write.point-in-the-title, write.context-before-content;
   - sentences hard to follow → write.old-before-new, write.subject-near-verb, write.action-in-the-verb, write.one-idea-at-a-time;
   - wordy or stale → write.stale-phrases, write.action-in-the-verb;
   - terms, acronyms, renamed things → write.one-name-per-thing;
   - active or passive → write.active-or-passive (the sources disagree; the card says where);
   - documentation pages → write.documentation-by-kind, write.headings-and-lists;
   - a passage that will not come out → write.when-it-will-not-come-out;
   - before it goes out → write.test-on-a-reader;
   - explaining a hard idea (a theory, a proof, a model, a result) → explain.state-the-problem-first, explain.replace-a-vague-question, explain.start-from-a-case, explain.set-aside-what-does-not-matter, explain.ask-what-it-must-do, explain.do-the-arithmetic, explain.choose-the-route-that-shows-why;
   - mathematics or formulas in prose → explain.words-around-symbols;
   - claims ahead of the evidence, or a theory with objections → explain.claims-that-could-be-wrong.
3. **Apply the principle, not the slogan.** Gopen and Swan call theirs principles, not rules; Orwell's last rule is to break the others rather than write something barbarous. Where sources disagree (passive voice, acronyms, the point first or context first), say which way you went and why.
4. **Run `check.py` on the draft**, then judge each flag against its card: a noun string may be the right name for a mathematical object, and a long sentence may stay on one idea.
5. **Keep the sources out of the writing.** The finished text does not cite this brain or its cards; tell the user in your reply which points the cards changed, with their sources.
6. **Pair with the checks that exist.** For an explanation aimed at newcomers, plain-story's check; for terms used before they are defined, research-legibility; for claims, research-writing.

## Limits

- Fourteen guide cards from web sources and papers (R-198); eight exemplar cards (R-199) from Darwin (Gutenberg's first edition), Einstein (the 1923 translation), Shannon (the 1998 re-typeset reprint), Feynman (Caltech's scan; quoted passages transcribed from the page images), Knuth, Larrabee and Roberts (including Halmos's guest lecture), Axler (open access) and "Zoom In"; and (R-200) Turing, from the user's retyped copy (only passages free of visible typing errors are quoted), and Watson and Crick, from the user's scan, transcribed from the page images.
- Recall of the exemplars before reading (R-199): 15 supported, 1 partly, 0 wrong; twelve famous sentences recalled word for word all had every word right, but two lost the original's italics and two their quote marks. Nature's own landing page misquotes Watson and Crick's most famous sentence (an extra "that"); the printed page does not. Quote from the source, not from memory. Williams's Style and Pinker's The Sense of Style are not included: there are no copies on this machine to check quotes against.
- Quotes are checked character for character, emphasis included (`writing_audit.py`, strict pass). Gopen and Swan are quoted from a retyped copy (a Word file from 2011 hosted at UC San Diego; the publisher's page refused automated requests), not the printed 1990 article: their wording is checked against that copy only, and its italics are lost.
- Recall before reading (R-198): of 20 claims written from memory, 19 were supported and 1 partly (the name of one Diátaxis axis); none was wrong. Claude already knows these sources well; the cards add their exact wording, their stories and their disagreements.
- The plain-language guidance is split: the current digital.gov guide has dropped some of the 2011 guidelines (must, not shall; addressing the reader as "you"), which are cited from the GSA's own archive.
- Reference passages (E-085, R-200): 28, cut by `passages.py` from the saved sources by their first and last words and fingerprinted in `passages.lock.tsv`; footnotes they point to are appended. The 11 from public-domain or openly licensed sources (Darwin, Einstein, "Zoom In", "Research Debt", Mensh and Kording, Axler) are published in `passages-public/` with their licences; the 17 others stay on the machine that fetched the sources. Passages with mathematics (Shannon, Axler) and all of Feynman and Watson and Crick were transcribed by Claude from the page images; a person's second reading would catch a misread that the checks cannot.
- The check (E-086) was calibrated by a rule frozen before it ran, on 17 examples the sources label as bad and on the reference passages: hidden verbs and noun strings caught 5 of 5 (warning), acronyms raised one flag in 3,751 words of exemplars (warning), long sentences caught 3 of 3 but also Darwin, Einstein, Feynman and the King James Bible (note only). Passives were dropped (the exemplars use more than the bad examples do) and so were Orwell's stock phrases (his lists caught none of his own five specimens). Subject-verb distance needs a parser and is not built. Results: experiments/writing-check/results.md.
- Not yet tested on output: whether reading these cards changes what Claude writes is unmeasured. Each card's `check:` line marks rules code could test (subject-verb distance, hidden verbs, noun strings, passives, stock phrases, acronyms before definition); none of those checks is built yet.
