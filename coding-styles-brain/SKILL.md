---
name: coding-styles-brain
description: How programming schools answer everyday coding decisions: types versus operations, where state lives, inheritance or composition, data versus objects, layers of abstraction, function and class size, arguments, recursion and early exits, errors as values or exceptions, fail fast or defend, parsing at the boundary, passing dependencies in, wrapping third-party code, effects at the edges, modularity, duplication versus abstraction, simple versus easy, building for today, measuring first, comments, names, formatting, concurrency, static or dynamic types; and testing: test first, mocks or real collaborators, changing untested code, example or property tests, testing the tests, code review, reviewing generated code, code smells, broken windows, knowing why code works, debugging, pairing, rewrite or refactor. From SICP, Clean Code, Refactoring, The Pragmatic Programmer and other books and writers listed in the body, with how to tune code toward simpler, more abstract, more functional or more OO, every quote checked. Use when writing, reviewing or refactoring code and the user wants a particular style or direction ("make this more functional", "simpler", "less abstraction", "more OO", "fewer comments", "better names"), asks what a school or book says about a coding choice, asks to compare paradigms on concrete code, or is deciding how to test code, including code an AI wrote.
---

# Coding-styles brain

Cards on everyday coding decisions where programming schools give different advice. Each card has:
- **dial**: the direction it tunes (for example functional ↔ object-oriented);
- **schools**: what each book recommends, with section or page;
- **tune**: what to do to move the code in each direction;
- **choose when**: conditions that favour each choice;
- **niche**: less-known points from the books, ones Claude did not bring up from memory when tested (experiments/coding-recall);
- **evidence**: one verbatim quote per book, checked at its page or section.

38 cards as of 2026-12-05; `index` lists them all. Of the first seventeen, four are on testing (cards/testing.md): test first or after, mocks or real collaborators, changing untested code, examples or properties, from Clean Code ch. 9, GOOS, Working Effectively with Legacy Code, the QuickCheck paper and Fowler's "Mocks Aren't Stubs". The first thirteen, as of 2026-11-28: six from SICP (2nd ed.), Clean Code (2008) and Refactoring (1st ed., 1999), and four that add functional voices: Hughes, "Why Functional Programming Matters"; Moseley & Marks, "Out of the Tar Pit"; King, "Parse, don't validate"; Minsky, "Effective ML Revisited"; Wlaschin, "Against Railway-Oriented Programming"; Seemann, "Impureim sandwich". Three more (and a fourth voice on function size) form a simplicity dial: Hickey, "Simple Made Easy"; Metz, "The Wrong Abstraction"; Fowler, "Yagni"; Carmack on inlined code; tef, "Write code that is easy to delete, not easy to extend".

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables (E-049).
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top 10 cards for a coding decision.
- `show ID...`: the whole card, then a `checked:` line per quote saying where it was found when audited.
- `example ID...`: a runnable before-and-after example in Python for the card (28 of 38 cards; the process cards have none). Each file's check asserts the difference the card names; `python3 <this skill's folder>/examples/check.py` runs them all. They are for human readers: shown to Claude on four coding tasks (E-084), they made no visible difference to the code it wrote beyond what the cards already did.
- `page sicp 2.4.3`, `page cleancode 97`, `page hughes 9`, `page king practice`: the cited text, if the source is on this machine; otherwise the recorded check and the source's URL. The sources are not shipped.

## Workflow

1. **Write the change from the developer's code and situation first,
   without the cards.** Work out what this code must do and what is wrong
   with it: bugs, the cases it gets wrong, their language and conventions,
   their team and constraints. Prefer concrete code to general principles.
2. **If the user named a direction** (simpler, more functional, more
   abstraction, more object-oriented), move the code that way.
   **A refactor keeps behaviour:** keep what callers see (signature,
   return value, results, bugs included) unless the user asked for a
   change, and list each bug or risk you found after the refactor as a
   separate change with its fix, for the developer to take or leave.
3. **Then check your change against the cards.** Read the index once and
   open the cards that bear on the decisions in this code (a switch on a
   type field is `style.types-vs-operations`, a setter called from outside
   is `style.where-state-lives`, a getter chain is `style.data-or-objects`,
   and so on). Use a card's **tune** line to check the direction the user
   named, and its **choose when** conditions where they named none.
4. **Change the code only where a card changes what to do:** a bug or risk
   you missed, a structure that fits this case better, a niche point that
   applies here. Put it in the code, or in one sentence beside it, in your
   own words. A card that agrees with your change adds nothing; leave it
   out.
5. **Where schools disagree on a choice that matters for this code,** give
   each side in one sentence and leave the choice to the user. Lines marked
   [inferred] are the card writer's reasoning; if one decides a change, say
   it is a judgement.
6. **Keep books, authors and school names out of the body** unless one is
   the reason for a change; then a clause. End with one line of sources for
   the points you took from cards. Do not mention the brain, the cards or
   this workflow.
7. **Give the reader a check they can do themselves.** Include one small
   case the reader can work through by hand or paste and run: an input,
   the output to expect, and why (an assert with its value, or a short
   trace). Do not say that code was run, tested or timed. (A blind judge
   doubted claimed and shown runs in 4 of 16 judgments; with this step it
   doubted none and credited the checks in 6, E-080.)

## A project style profile

If the project keeps a style file (STYLE.md, or house rules in CLAUDE.md), follow it over the cards' defaults: it records the setting this team chose on each dial. If the user wants code to come out the same way every time, offer to write one: one line per dial they have decided (for example: parse input once at the boundary into dataclasses; expected failures as `Ok`/`Err`; no boolean or switch parameters; the clock and clients passed in; tolerate duplication until the third use). In a test (experiments/style-profile, E-076), a five-line profile took Claude's code from 2 of 14 to 14 of 14 checks on four tasks.

## Limits

- **Judged blind (experiments/code-judge, E-050, 2026-12-05).** On six coding requests, answers that named the school and book behind each change scored 6.5 of 10 against 8.6 for plain answers, below plain in 23 of 24 judgments. With the workflow above they scored 7.7 against 8.0, best in 8 of 24 (plain 14), and every one still named the sources. Level, not better: on a request to make code more functional, answers that changed its behaviour (signature, return type, money type) lost every judgment to plain answers that kept behaviour and flagged the bugs separately. When refactoring, keep behaviour unless asked. One judge model; requests written by the card author.
- **Keeping behaviour (experiments/code-judge, E-068, 2026-12-06).** One added line ("a refactor keeps what callers see, bugs included, and lists each bug as a separate change") made both "more functional" answers keep behaviour (before: neither) and turned that request from 2.75 below plain to 0.75 above; on the other five requests the answers scored 0.3 below plain, missing the frozen bar of 0.25 by an amount inside the noise (standard error about 0.4), Shipped in step 2 on 2026-12-29 by the user's decision: the gain on refactoring is clear, and the test could not see a cost of that size either way (it detects about 1 point, E-079), so any cost elsewhere is unmeasured.
- **Public questions (experiments/public-briefs, E-051, 2026-12-05).** On eight Code Review Stack Exchange posts the judges split: 8.4 against 8.0 for plain answers under an Opus judge (best 11 of 16), 7.3 against 8.1 under a Sonnet judge (best 5 of 16, plain 10). Sonnet called the closing citations padding and doubted answers that said they had run the code. All eight named a source. Both judges are Claude models.
- **Unit tests for code that calls a library and the clock (experiments/test-quality, E-070, 2026-12-06).** Asked only to write tests for a 44-line billing job, plain Opus caught all 20 planted bugs but 40 of its 53 tests broke when the code passed the same values by keyword (they assert exact calls on a `Mock` repo); with this brain, the same 20 bugs were caught and 1 of 49 tests broke (fakes that record results, citing `style.mocks-or-real`). One task, three runs each, at about 30% more cost.
- **Reviewing diffs (experiments/review-pass, E-071, 2026-12-06).** On ten diffs with one planted design problem each, plain review found 8 and a card-by-card review pass found 10 (graded blind); plain review was already near the ceiling, so no effect was detected and the review section is not above. The one stable miss: plain review approved tests that assert exact calls on mocks, the same pattern E-070 found in the tests plain Claude writes.
- **Showing code that was run (experiments/public-briefs, E-069, 2026-12-06).** Told to show the command and output of any code it ran, the brain did so in all 7 answers that said they ran something (before: 0 of 2), but Sonnet doubted the runs in 4 of 16 judgments, as often as before ("unverifiable"), while Opus credited them and checked one by hand. The sessions also hit 32 refused commands (before: 8), cost 50% more, and twice let the setup leak into the answer (a sandbox remark, a local path). Not in the Workflow. Step 7 (a check the reader can do) replaced this: in E-080 it removed the doubt that shown runs did not.
- The functional and simplicity sources are short essays and posts by individual practitioners; they argue a position, and two of them (Wlaschin, King) qualify their own advice, which the cards keep.
- **Examples and habits of generated code (experiments/example-test, E-084, 2026-12-29).** On four new-code tasks, answers with the brain had 11 counted instances of the habits these cards warn about (fallback values, call-asserting mocks, flag parameters, clients built inside functions) against 20 for plain answers, almost all from mocks (10 to 0); adding the runnable examples gave 7, but the whole gap was one dispatcher written with **options instead of explicit flags. One model, two samples per task, counts by script.
- Refactoring is cited from the first edition (Java); the second edition (2018, JavaScript) renames several refactorings.
- Clean Code and Refactoring are written for object-oriented, mostly Java code; SICP for Scheme. Translate the advice to the language at hand, and say when a recommendation depends on a language feature (tail calls, for example).

## Sources covered

Books and papers cited on the cards: SICP; Clean Code; Refactoring; Growing Object-Oriented Software; Working Effectively with Legacy Code; The Pragmatic Programmer; Software Engineering: A Practitioner's Approach (Pressman & Maxim, 8th ed.); Software Engineering (Sommerville, 9th ed., Lehman's laws); The Clean Coder (Martin); Clean Architecture (Martin, the SRP chapter); The Costs and Benefits of Pair Programming (Cockburn & Williams); Peng et al. on GitHub Copilot (2023); METR's 2025 trial and 2026 update; Spolsky, "Things You Should Never Do, Part I" (2000); Pearce et al., "Asleep at the Keyboard?" (IEEE S&P 2022); Perry et al., "Do Users Write More Insecure Code with AI Assistants?" (CCS 2023); OWASP, "Secure Coding with AI Cheat Sheet"; QuickCheck (Claessen & Hughes); Mocks Aren't Stubs (Fowler); Literate Programming (Knuth); Notes on Programming in C (Pike); Effective Go; Armstrong's Erlang thesis; Type Systems (Cardelli); To Type or Not to Type (Gao, Bird & Barr); Google's code review guide; functional writers Hughes (Why Functional Programming Matters), Moseley & Marks (Out of the Tar Pit), King, Minsky, Wlaschin, Seemann; simplicity writers Hickey, Metz, Fowler (Yagni), Carmack, tef.
