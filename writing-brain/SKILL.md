---
name: writing-brain
description: How to write for a reader, from checked sources. Who the reader is and what they need (the curse of knowledge); putting the one main point in the title and at the start; context before content at every scale; old information at the start of a sentence and new at the end; subject close to its verb; the action in the verb, not hidden in a noun; when the passive is right; one idea per sentence and one name per thing (terms, acronyms, "this"); stale phrases and Orwell's six rules; documentation by kind (tutorial, how-to guide, reference, explanation); headings and lists; when a passage that will not come out means the thinking is unfinished; testing on a reader. From Gopen and Swan's "The Science of Scientific Writing", Olah and Carter's "Research Debt", the US plain-language guidelines, Google's Technical Writing One, Diátaxis, Orwell's "Politics and the English Language" and Mensh and Kording's "Ten simple rules for structuring papers", every quote checked. Use when writing or revising technical prose, documentation, a README, a design document, a paper, a report or a post; when a draft is hard to follow, wordy, badly ordered or full of jargon; when deciding how to split documentation into pages; or when someone asks what a writing guide says about a choice.
---

# Writing brain

Cards on writing for a reader, each with its question, what it drives, if → then branches, when to skip it, a story from the source, a line saying whether code could check it, and quotes checked against the saved document. Fourteen cards as of 2026-12-31 (`write.*`).

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables.
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top cards for a writing question.
- `show ID...`: the whole card, then where each quote was checked.
- `page DOC`: the saved source, if it is on this machine; otherwise its URL and the recorded checks.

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
   - before it goes out → write.test-on-a-reader.
3. **Apply the principle, not the slogan.** Gopen and Swan call theirs principles, not rules; Orwell's last rule is to break the others rather than write something barbarous. Where sources disagree (passive voice, acronyms, the point first or context first), say which way you went and why.
4. **Keep the sources out of the writing.** The finished text does not cite this brain or its cards; tell the user in your reply which points the cards changed, with their sources.
5. **Pair with the checks that exist.** For an explanation aimed at newcomers, plain-story's check; for terms used before they are defined, research-legibility; for claims, research-writing.

## Limits

- Fourteen cards from web sources and papers (R-198). Williams's Style and Pinker's The Sense of Style are not included: there are no copies on this machine to check quotes against.
- Quotes are checked character for character, emphasis included (`writing_audit.py`, strict pass). Gopen and Swan are quoted from a retyped copy (a Word file from 2011 hosted at UC San Diego; the publisher's page refused automated requests), not the printed 1990 article: their wording is checked against that copy only, and its italics are lost.
- Recall before reading (R-198): of 20 claims written from memory, 19 were supported and 1 partly (the name of one Diátaxis axis); none was wrong. Claude already knows these sources well; the cards add their exact wording, their stories and their disagreements.
- The plain-language guidance is split: the current digital.gov guide has dropped some of the 2011 guidelines (must, not shall; addressing the reader as "you"), which are cited from the GSA's own archive.
- Not yet tested on output: whether reading these cards changes what Claude writes is unmeasured. Each card's `check:` line marks rules code could test (subject-verb distance, hidden verbs, noun strings, passives, stock phrases, acronyms before definition); none of those checks is built yet.
