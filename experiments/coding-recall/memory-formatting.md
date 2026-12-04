# R-124 · Formatting, from memory

Written 2026-12-04 by Claude from memory, before reading the formatting passages.

Effective Go, "Formatting"
- FM1 Formatting issues are the most contentious but the least consequential; with Go, the machine (gofmt) takes care of most formatting, so programmers adapt to the tool's output instead of arguing.
- FM2 gofmt uses tabs for indentation; Go has no line length limit (wrap if a line feels too long, indent with an extra tab); fewer parentheses are needed.

Google engineering practices, code review guide
- FM3 On matters of style, the style guide is the absolute authority; any purely style point not in the style guide is a matter of personal preference, and the author's style should be accepted if it is consistent with the guide.
- FM4 Reviewers should mark style preferences as "Nit:" (not blocking); a CL should not mix major style changes (reformatting) with functional changes — reformat in a separate CL.

Robert C. Martin, Clean Code, ch. 5 "Formatting"
- FM5 Formatting is about communication; a team should agree on a single set of formatting rules and everyone should follow them (use an automated tool).
- FM6 The newspaper metaphor: a source file should read like a newspaper article, high-level at the top, details increasing downward.
- FM7 Vertical openness (blank lines between concepts) and vertical density (related lines close together); vertical distance: variables declared close to their usage, dependent functions close, caller above callee.
- FM8 Files of about 200 lines (up to 500) are typical in significant systems (FitNesse); line length: keep lines short, Martin's limit is 120 characters.
