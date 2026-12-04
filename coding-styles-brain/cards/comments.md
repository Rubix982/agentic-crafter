# Names, comments and self-explaining code

Sources (local only; quotes checked by `style_audit.py`, results in `verified.tsv`):
- cleancode: Robert C. Martin, *Clean Code* (2008), ch. 4 "Comments", cited by printed page; refactoring: Martin Fowler, *Refactoring* (1st ed., 1999), cited by PDF page. Both from the user's library.
- knuth: Donald E. Knuth, "Literate Programming", *The Computer Journal* 27(2), 1984; PDF from literateprogramming.com, cited as a whole document.
- sicp: Abelson & Sussman, *Structure and Interpretation of Computer Programs*, preface to the first edition (local copy, as in core.md).
- pike: Rob Pike, "Notes on Programming in C" (1989), from doc.cat-v.org, cited as a whole document (added R-069).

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

### style.naming
- dial: descriptive names ↔ concise names
- ask: How long should each name be: long enough to explain itself anywhere, or short enough that the code around it stays readable; and does the answer change with how far the name travels?
- schools:
  - Clean Code (p. 18): a name should say why it exists, what it does and how it is used; "If a name requires a comment, then the name does not reveal its intent." `int d; // elapsed time in days` becomes `elapsedTimeInDays`.
  - Clean Code (pp. 20–21): make meaningful distinctions; `ProductInfo` and `ProductData` beside `Product` differ without meaning anything different, because Info and Data are noise words.
  - Clean Code (p. 22): single-letter names only as local variables inside short methods; "The length of a name should correspond to the size of its scope."
  - Clean Code (pp. 23–26): no encodings or `m_` prefixes; classes are nouns (and not Manager, Processor, Data or Info), methods are verbs; one word per concept (not fetch, retrieve and get for the same thing); don't pun.
  - Pike, "Notes on Programming in C" (1989): "Length is not a virtue in a name; clarity of expression is." A rarely used global may deserve `maxphysaddr`; a loop index needs no more than `i`, and `elementnumber` obscures the computation. He prefers "minimum-length but maximum-information names" and lets the context supply the rest.
  - Pike: procedure names say what they do, function names say what they return: `if(validsize(x))`, not `if(checksize(x))`, whose result could mean either.
- tune:
  - more descriptive -> rename anything that needs a comment to explain it, add the unit (`daysSinceCreation`), and give wide-scope names the most words (cleancode pp. 18, 22).
  - more concise -> shorten names whose scope is a few lines (indices, local pointers, lambda parameters) and drop noise words and type encodings; keep long names for things used far from where they are defined (pike; cleancode pp. 21–23).
  - more consistent -> one word per concept across the codebase, and related names built the same way (cleancode p. 26; pike: "If you call one variable maxphysaddr, don't call its cousin lowestaddress").
  - with AI-generated code -> [inferred] models tend toward long names everywhere, including loop indices and short lambdas; shorten those, and check that two names for one concept (fetchUser, getUser) have not crept in across files.
- choose when:
  - if the name is used far from its definition (globals, exported functions, configuration keys) -> long and evocative; there is little context where it is used (pike; cleancode p. 22).
  - if the name lives for three lines -> short; the surrounding code is the context (pike; cleancode p. 22).
  - if a function returns a boolean used in a condition -> name what it returns, so the condition reads correctly (pike).
  - if two names differ only by a noise word -> rename one so the difference means something (cleancode p. 21).
- niche:
  - The two schools agree on the rule (length follows scope) and differ on the default: Martin leans long, Pike short (cleancode p. 22; pike).
  - Pike's case against long names is partly typographic: huge names make the computation harder to see (pike).
  - Clean Code bans Manager, Processor, Data and Info from class names (cleancode p. 25).
- evidence:
  - "The length of a name should correspond to the size of its scope" [cleancode p. 22]
  - "If a name requires a comment, then the name does not reveal its intent." [cleancode p. 18]
  - "Length is not a virtue in a name; clarity of expression is." [pike]
