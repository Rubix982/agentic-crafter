# R-098 · Code review, from memory

Written 2026-12-04 by Claude from memory, before fetching the sources.

Google Engineering Practices, code review guide
- CR1 The standard: approve a change once it definitely improves the overall code health of the system, even if it is not perfect; "there is no such thing as perfect code, there is only better code".
- CR2 Reviewers may leave optional polish comments marked "Nit:"; the author is not required to address them.
- CR3 Small changes (CLs) are reviewed more quickly and thoroughly and are less likely to introduce bugs; about 100 lines is usually reasonable and 1,000 lines is usually too large.
- CR4 Speed: respond to a review request within one business day at most; slow reviews slow the whole team and push developers to complain about the process.
- CR5 Reviewers look at design, functionality, complexity, tests, naming, comments, style and documentation, and look at every line they are asked to review.
