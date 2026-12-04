# R-135 · Rewrite or refactor, from memory

Written 2026-12-05 by Claude from memory, before reading the essay or the book pages (the essay was fetched to check the site serves it, not read).

Joel Spolsky, "Things You Should Never Do, Part I" (April 2000)
- RW1 Netscape made "the single worst strategic mistake that any software company can make" by deciding to rewrite the code from scratch (Navigator 4 to the version that became 6), leaving about three years between major releases while competitors (Internet Explorer) took the market.
- RW2 Programmers want to rewrite because it is harder to read code than to write it.
- RW3 Old code that looks ugly contains years of bug fixes; each odd-looking line may fix a bug found in testing or in the field ("It's harder to read code than to write it"; old code has been used and tested).
- RW4 When you throw code away and start over, you throw away all that knowledge and you will not be better at it the second time; the new version will have new bugs.
- RW5 You hand competitors a gift of years; the alternative is to refactor: improve architecture problems, efficiency, and ugliness one piece at a time.
- RW6 Spolsky also cites Borland's rewrite of dBase/Quattro Pro and Microsoft's planned Word rewrite (Pyramid) that was cancelled.

Martin Fowler, Refactoring (1999)
- RW7 Refactor when you add a function, fix a bug, or do a code review; the rule of three (the third time you do something similar, refactor).
- RW8 When not to refactor: when the code is so bad you should rewrite from scratch, notably when it does not work (bugs everywhere) — "code has to work mostly correctly before you refactor"; and close to a deadline.
- RW9 A compromise: break a big piece of software into components with strong encapsulation and decide refactor vs rebuild one component at a time.
