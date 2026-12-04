---
name: coding-styles-brain
description: Look up how different programming schools answer the same everyday coding decisions (types versus operations, where state lives, data versus objects, layers of abstraction, function size, recursion and early exits, errors as values or exceptions, parsing input at the boundary, keeping effects at the edges, what makes code modular, duplication versus abstraction, simple versus easy, building only for today; comments or self-explaining code, descriptive or concise names; and testing: test first or after, mocks or real collaborators, changing untested code, example or property tests), with what SICP, Clean Code, Refactoring, testing writers (Freeman & Pryce's GOOS, Feathers' Working Effectively with Legacy Code, Claessen & Hughes's QuickCheck, Fowler's Mocks Aren't Stubs), Knuth's Literate Programming on code written to be read, Pike's Notes on Programming in C on names, functional writers (Hughes, Out of the Tar Pit, King, Minsky, Wlaschin, Seemann) and simplicity writers (Hickey, Metz, Fowler on YAGNI, Carmack, tef) each recommend, how to tune code toward simpler, more abstract or architecture-heavy, more functional or more object-oriented, when each choice fits, and the less-known points the books make, every quote checked against its page or section. Use when writing, reviewing or refactoring code and the user wants a particular style or direction ("make this more functional", "simpler", "less abstraction", "more OO"), asks what a school or book says about a coding choice, asks to compare paradigms on a concrete piece of code, or is deciding how to test code, including code an AI wrote.
---

# Coding-styles brain

Cards on everyday coding decisions where programming schools give different advice. Each card has:
- **dial**: the direction it tunes (for example functional ↔ object-oriented);
- **schools**: what each book recommends, with section or page;
- **tune**: what to do to move the code in each direction;
- **choose when**: conditions that favour each choice;
- **niche**: less-known points from the books, ones Claude did not bring up from memory when tested (experiments/coding-recall);
- **evidence**: one verbatim quote per book, checked at its page or section.

Seventeen cards as of 2026-12-04. Four on testing (cards/testing.md): test first or after, mocks or real collaborators, changing untested code, examples or properties, from Clean Code ch. 9, GOOS, Working Effectively with Legacy Code, the QuickCheck paper and Fowler's "Mocks Aren't Stubs". The first thirteen, as of 2026-11-28: six from SICP (2nd ed.), Clean Code (2008) and Refactoring (1st ed., 1999), and four that add functional voices: Hughes, "Why Functional Programming Matters"; Moseley & Marks, "Out of the Tar Pit"; King, "Parse, don't validate"; Minsky, "Effective ML Revisited"; Wlaschin, "Against Railway-Oriented Programming"; Seemann, "Impureim sandwich". Three more (and a fourth voice on function size) form a simplicity dial: Hickey, "Simple Made Easy"; Metz, "The Wrong Abstraction"; Fowler, "Yagni"; Carmack on inlined code; tef, "Write code that is easy to delete, not easy to extend".

Tool: `python3 <this skill's folder>/lookup.py`
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top 10 cards for a coding decision.
- `show ID...`: the whole card, then a `checked:` line per quote saying where it was found when audited.
- `page sicp 2.4.3`, `page cleancode 97`, `page hughes 9`, `page king practice`: the cited text, if the source is on this machine; otherwise the recorded check and the source's URL. The sources are not shipped.

## Workflow

1. **Name the decisions in the code.** A switch on a type field is `style.types-vs-operations`; a setter called from outside is `style.where-state-lives`; a getter chain is `style.data-or-objects`, and so on. Read the index once.
2. **If the user named a direction** (simpler, more functional, more abstraction, more object-oriented), apply that card's **tune** line and say which school it comes from.
3. **If no direction was named**, choose by the card's **choose when** conditions and say why. Where the schools point different ways, name both in one line each; do not present one school as the only right answer.
4. **Bring in the niche points that apply.** They are the reason the cards exist: Claude's recall of the headline advice was already good (34 of 36 claims for the three books, 14 of 16 for the six functional sources, 15 of 15 for the five simplicity essays; E-029), so restating headlines adds little.
5. **Lines marked [inferred]** are the card writer's reasoning, not the book's; say so if one decides the change.

## Limits

- Thirteen decisions. The functional and simplicity sources are short essays and posts by individual practitioners; they argue a position, and two of them (Wlaschin, King) qualify their own advice, which the cards keep.
- Refactoring is cited from the first edition (Java); the second edition (2018, JavaScript) renames several refactorings.
- Clean Code and Refactoring are written for object-oriented, mostly Java code; SICP for Scheme. Translate the advice to the language at hand, and say when a recommendation depends on a language feature (tail calls, for example).
