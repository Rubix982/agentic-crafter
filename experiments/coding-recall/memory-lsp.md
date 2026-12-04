# R-177 · Clean Architecture ch. 9 (LSP), from memory

Written 2026-12-05 by Claude from memory, before reading the chapter.

LS1 Barbara Liskov's 1988 definition: "If for each object o1 of type S there is an object o2 of type T such that for all programs P defined in terms of T, the behavior of P is unchanged when o1 is substituted for o2 then S is a subtype of T."
LS2 Guiding the use of inheritance: a License class with calcFee(), subclasses PersonalLicense and BusinessLicense; the Billing application depends on License and doesn't depend on the subtypes; they're substitutable.
LS3 The square/rectangle problem: Square is not a proper subtype of Rectangle because Rectangle's width and height are independently mutable while Square's must change together; a user that sets width 5 and height 2 and asserts area 10 fails for a Square; the only defence is adding if-statements checking the type, which breaks substitutability.
LS4 LSP and architecture: over the years LSP became a broader principle of software design pertaining to interfaces and implementations (Java interfaces, Ruby duck typing, REST services).
LS5 Example: a taxi dispatch aggregator using REST URIs per driver company; one company (Acme) abbreviates "destination" as "dest", forcing a special case (if driver from Acme); the fix is a configuration database keyed by URI rather than an if-statement; violation of substitutability pollutes the architecture with extra mechanisms.
LS6 Conclusion: LSP can and should be extended to the level of architecture; a simple violation can cause a system's architecture to be polluted with a significant amount of extra mechanisms.
