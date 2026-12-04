# R-067 · Comments or self-explaining code, from memory

Written 2026-12-04 by Claude from memory, before reading any source.

Clean Code (Martin, 2008), ch. 4 "Comments"
- CC1 "The proper use of comments is to compensate for our failure to express ourself in code"; comments are, at best, a necessary evil.
- CC2 Comments lie, because code moves and comments are not maintained; only the code tells the truth.
- CC3 Good comments: legal, informative, explanation of intent, clarification, warning of consequences, TODO, amplification, public API documentation.
- CC4 Bad comments: mumbling, redundant, misleading, mandated (a javadoc for every function), journal comments, noise, position markers, closing-brace comments, attributions, commented-out code.
- CC5 Prefer explaining yourself in code: replace a comment with a well-named function or variable.

Refactoring (Fowler)
- RF1 "Comments" is listed among the code smells as a deodorant: comments are often there because the code is bad.
- RF2 When you feel the need to write a comment, first try to refactor so that any comment becomes superfluous; Extract Function and Rename are the usual moves.
- RF3 A good time to use a comment is when you don't know what to do, or to say why you did something.

SICP preface; Knuth, "Literate Programming" (1984)
- KN1 SICP: "programs must be written for people to read, and only incidentally for machines to execute."
- KN2 Knuth: instead of instructing a computer what to do, concentrate on explaining to human beings what we want the computer to do; the program is a work of literature, ordered for human understanding (WEB, with TANGLE and WEAVE).
