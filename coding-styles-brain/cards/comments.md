# Comments or self-explaining code

Sources (local only; quotes checked by `style_audit.py`, results in `verified.tsv`):
- cleancode: Robert C. Martin, *Clean Code* (2008), ch. 4 "Comments", cited by printed page; refactoring: Martin Fowler, *Refactoring* (1st ed., 1999), cited by PDF page. Both from the user's library.
- knuth: Donald E. Knuth, "Literate Programming", *The Computer Journal* 27(2), 1984; PDF from literateprogramming.com, cited as a whole document.
- sicp: Abelson & Sussman, *Structure and Interpretation of Computer Programs*, preface to the first edition (local copy, as in core.md).

### style.comments
- dial: code explains itself ↔ prose explains the code
- ask: When code needs explaining, does the explanation go into names, smaller functions and assertions, or into comments; and which comments earn their place: why, warnings and intent, or what each line does?
- schools:
  - Clean Code (pp. 53–54): comments are "at best, a necessary evil"; their proper use is to make up for failing to express ourselves in code; and they lie, because code moves and changes while comments are not maintained. The chapter opens with Kernighan and Plauger: "Don't comment bad code—rewrite it."
  - Clean Code (p. 55): most intent can be put into code in a few seconds, often as a function that says what the comment would have said (`employee.isEligibleForFullBenefits()` instead of a comment over a flag check).
  - Clean Code (pp. 56–59): comments worth keeping: legal notices, informative comments, explanation of intent, clarification, warnings of consequences, TODOs, and documentation of public APIs. Pp. 60–70: comments to delete: redundant, misleading, mandated ("a rule that says that every function must have a javadoc"), journal entries, noise, commented-out code, too much information.
  - Refactoring (pdf pp. 71–72): comments are "a sweet smell", but are often used as a deodorant over bad code; refactor first (Extract Method for what a block does, Rename Method if it still needs a comment, Introduce Assertion for required state) and the comments often become superfluous. A comment is the place to say why you did something, or where you are not sure.
  - Knuth, "Literate Programming" (1984): the other pole. Treat a program as a work of literature written for people, ordered for the reader rather than the compiler; the author is an essayist who "chooses the names of variables carefully and explains what each variable means".
  - SICP (preface to the first edition): programs must be written for people to read, and only incidentally for machines to execute.
- tune:
  - fewer comments -> delete comments that restate the code, journal entries and commented-out code (version control keeps both), and turn "what this block does" comments into function and variable names (cleancode pp. 55, 63–68).
  - more explanation -> keep or add comments that say why: intent, the alternative rejected, a warning, an outside constraint such as a library bug or a rule from the business (cleancode pp. 56–58; refactoring p. 72).
  - fully literate -> for code whose readers are people first (a tutorial, a notebook, an explanation of an algorithm), write prose and code together, in the order a reader needs (knuth).
  - with AI-generated code -> [inferred] generated code tends to narrate each step; strip the narration, keep any comment that records a decision or a constraint the code cannot show, and ask for the why where it is missing.
- choose when:
  - if a comment says what the next lines do -> extract a function named for it (refactoring p. 71; cleancode p. 67).
  - if a comment says why (a business rule, a workaround, a performance reason) -> keep it beside the code it explains (cleancode p. 56).
  - if a rule demands a comment on every function -> drop it for internal code and keep documentation for public APIs (cleancode pp. 59, 63).
  - if the code's readers are learners or reviewers new to the domain -> lean towards literate exposition (knuth).
- niche:
  - Fowler does not call comments the smell; the smell is the code the comment is covering (refactoring p. 71).
  - Comments are the place to record uncertainty: "A good time to use a comment is when you don't know what to do" (refactoring p. 72).
  - Knuth found that a program written as a web can be explored "in a psychologically correct order", neither strictly top-down nor bottom-up (knuth).
- evidence:
  - "The proper use of comments is to compensate for our failure to express ourself in code." [cleancode p. 54]
  - "comments often are used as a deodorant" [refactoring p. 71]
  - "let us concentrate rather on explaining to human beings what we want a computer to do" [knuth]
