---
name: coding-styles-brain
description: Look up how different programming schools answer the same everyday coding decisions (types versus operations, where state lives, data versus objects, layers of abstraction, function size, recursion and early exits), with what SICP, Clean Code and Refactoring each recommend, how to tune code toward simpler, more abstract or architecture-heavy, more functional or more object-oriented, when each choice fits, and the less-known points the books make, every quote checked against its page or section. Use when writing, reviewing or refactoring code and the user wants a particular style or direction ("make this more functional", "simpler", "less abstraction", "more OO"), asks what a school or book says about a coding choice, or asks to compare paradigms on a concrete piece of code.
---

# Coding-styles brain

Cards on everyday coding decisions where programming schools give different advice. Each card has:
- **dial**: the direction it tunes (for example functional ↔ object-oriented);
- **schools**: what each book recommends, with section or page;
- **tune**: what to do to move the code in each direction;
- **choose when**: conditions that favour each choice;
- **niche**: less-known points from the books, ones Claude did not bring up from memory when tested (experiments/coding-recall);
- **evidence**: one verbatim quote per book, checked at its page or section.

Six cards as of 2026-11-28, from SICP (2nd ed.), Clean Code (2008) and Refactoring (1st ed., 1999).

Tool: `python3 <this skill's folder>/lookup.py`
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top 10 cards for a coding decision.
- `show ID...`: the whole card, then a `checked:` line per quote saying where it was found when audited.
- `page sicp 2.4.3`, `page cleancode 97`, `page refactoring 68`: the cited text, if the source is on this machine; otherwise the recorded check. The sources are not shipped.

## Workflow

1. **Name the decisions in the code.** A switch on a type field is `style.types-vs-operations`; a setter called from outside is `style.where-state-lives`; a getter chain is `style.data-or-objects`, and so on. Read the index once.
2. **If the user named a direction** (simpler, more functional, more abstraction, more object-oriented), apply that card's **tune** line and say which school it comes from.
3. **If no direction was named**, choose by the card's **choose when** conditions and say why. Where the schools point different ways, name both in one line each; do not present one school as the only right answer.
4. **Bring in the niche points that apply.** They are the reason the cards exist: Claude's recall of these books' headline advice was already 94% accurate (E-029), so restating headlines adds little.
5. **Lines marked [inferred]** are the card writer's reasoning, not the book's; say so if one decides the change.

## Limits

- Six decisions, three books. Functional voices beyond SICP (errors as values, illegal states made unrepresentable, a functional core inside an imperative shell) are not carded yet.
- Refactoring is cited from the first edition (Java); the second edition (2018, JavaScript) renames several refactorings.
- Clean Code and Refactoring are written for object-oriented, mostly Java code; SICP for Scheme. Translate the advice to the language at hand, and say when a recommendation depends on a language feature (tail calls, for example).
