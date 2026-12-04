# Names, comments and self-explaining code

Sources (local only; quotes checked by `style_audit.py`, results in `verified.tsv`):
- cleancode: Robert C. Martin, *Clean Code* (2008), ch. 4 "Comments", cited by printed page; refactoring: Martin Fowler, *Refactoring* (1st ed., 1999), cited by PDF page. Both from the user's library.
- knuth: Donald E. Knuth, "Literate Programming", *The Computer Journal* 27(2), 1984; PDF from literateprogramming.com, cited as a whole document.
- sicp: Abelson & Sussman, *Structure and Interpretation of Computer Programs*, preface to the first edition (local copy, as in core.md).
- pike: Rob Pike, "Notes on Programming in C" (1989), from doc.cat-v.org, cited as a whole document (added R-069).
- go: Effective Go (go.dev), section "Formatting"; review: Google Engineering Practices, code review guide (as in testing.md); cleancode ch. 5 "Formatting" (added R-124).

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

### style.formatting
- dial: argue about layout by hand ↔ let one tool and one style decide
- ask: Who decides how the code is laid out (indentation, line length, braces, blank lines): a formatter run on every change, a written style guide, or each person and each AI tool as it goes; and do style comments in review block a change or only suggest?
- schools:
  - Effective Go ("Formatting"): formatting issues are "the most contentious but the least consequential"; rather than a long style guide, Go lets the machine decide: gofmt rewrites code into the standard layout, and if its answer looks wrong you rearrange the program (or file a bug), you do not work around it. Tabs for indentation; no line length limit, wrap a line that feels too long.
  - Google's code review guide: on matters of style, the style guide is the absolute authority; any purely style point not in it is personal preference, so follow the existing code, and if there is none accept the author's. Mark such comments "Nit:" and never block a change on personal style. Reformatting goes in its own change, separate from functional changes, because mixing them hides what changed and complicates merges and rollbacks.
  - Clean Code (pp. 77–79, 85–86, 90): a source file should read like a newspaper article, high-level ideas at the top and detail increasing downward; blank lines separate concepts and related lines stay together. Significant systems (FitNesse, about 50,000 lines) were built from files typically under 200 lines, none over 500. Programmers prefer short lines; Martin sets his limit at 120 characters. "The team rules": the FitNesse team agreed a style in about 10 minutes, encoded it in the IDE's formatter, and Martin followed it although the rules were not his preference.
- tune:
  - less arguing -> adopt the language's standard formatter (or one agreed config), run it on save and in CI, and stop discussing what it decides (go; cleancode p. 90).
  - easier review -> reformatting in its own change, functional changes in another (review section "The Standard of Code Review").
  - more readable files -> order each file top-down like a newspaper and keep files small (cleancode pp. 77–78).
  - with AI-generated code -> [inferred] run the same formatter and linter over generated code before review, so the review is about what the code does, not how the tool happened to lay it out.
- choose when:
  - if the language has a standard formatter (gofmt, and comparable tools elsewhere) -> use it unchanged (go).
  - if a style point is not in the guide -> it is a preference: mark it "Nit:" and do not block (review section "The Standard of Code Review").
  - if the existing code is formatted differently from what you prefer -> follow the existing code (review section "The Standard of Code Review"; cleancode p. 90).
- niche:
  - Go needs fewer parentheses than C or Java, and its shorter precedence hierarchy makes x<<8 + y<<16 mean what the spacing suggests (go).
  - Martin on line width: across seven Java projects lines cluster around 45 characters, and he calls going beyond 120 "probably just careless" (cleancode pp. 85–86).
- evidence:
  - "Formatting issues are the most contentious but the least consequential." [go]
  - "On matters of style, the style guide is the absolute authority." [review section "The Standard of Code Review"]
  - "A team of developers should agree upon a single formatting style, and then every member of that team should use that style." [cleancode p. 90]
