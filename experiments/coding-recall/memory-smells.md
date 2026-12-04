# R-150 · Bad Smells in Code (Fowler and Beck, Refactoring 1st ed.), from memory

Written 2026-12-05 by Claude from memory, before reading the chapter.

Refactoring (1999), ch. 3 "Bad Smells in Code" (by Kent Beck and Martin Fowler)
- SM1 The smells answer "when should you refactor?": no precise criteria; human intuition about indications of trouble; the chapter lists 22 smells with the refactorings that cure them.
- SM2 Duplicated Code is number one in the stink parade.
- SM3 Long Method; Large Class; Long Parameter List.
- SM4 Divergent Change: one class commonly changed in different ways for different reasons. Shotgun Surgery: one change requires many small edits across many classes (the opposite).
- SM5 Feature Envy: a method more interested in another class's data than its own; Data Clumps: the same group of data items appearing together in many places; Primitive Obsession: using primitives instead of small objects (money, ranges, phone numbers).
- SM6 Switch Statements (repeated type switches → polymorphism); Parallel Inheritance Hierarchies; Lazy Class; Speculative Generality ("Oh, I think we need the ability to do this kind of thing someday").
- SM7 Temporary Field; Message Chains; Middle Man; Inappropriate Intimacy; Alternative Classes with Different Interfaces; Incomplete Library Class; Data Class; Refused Bequest; Comments.
