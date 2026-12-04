# R-176 · Class responsibility (Clean Code ch. 10; Clean Architecture ch. 7; Refactoring smells), from memory

Written 2026-12-05 by Claude from memory, before reading the books.

CR1 Clean Code ch. 10: "The first rule of classes is that they should be small. The second rule of classes is that they should be smaller than that." Size is measured by responsibilities, not lines.
CR2 Clean Code: a class name should describe its responsibilities; if you can't derive a concise name, or the name includes weasel words like Processor, Manager or Super, it probably has too many; you should be able to describe the class in about 25 words without "if", "and", "or" or "but".
CR3 Clean Code: SRP states a class or module should have one, and only one, reason to change. Example: SuperDashboard with too many methods, cut down to a Version class.
CR4 Clean Code: "a system with many small classes has no more moving parts than a system with a few large classes"; like toolboxes with small labelled drawers rather than a few drawers you toss everything into.
CR5 Clean Code: cohesion: classes should have a small number of instance variables, and each method should manipulate one or more of them; maximal cohesion when every method uses every variable; when cohesion is lost, split the class; breaking large functions into smaller ones often lets classes split.
CR6 Clean Code: organizing for change: Open-Closed Principle; Sql class example split into subclasses per statement; isolating from change via interfaces (Dependency Inversion), e.g. Portfolio depending on a StockExchange interface.
CR7 Clean Architecture ch. 7: the SRP is often misread as "do one thing"; the final version: "A module should be responsible to one, and only one, actor." Example: Employee class with calculatePay (CFO), reportHours (COO), save (CTO); accidental duplication (regularHours shared) and merges as symptoms; solutions: separate data from functions, a Facade.
CR8 Refactoring smells: Large Class (too many instance variables, duplicated code); Divergent Change (one class changed in different ways for different reasons, e.g. database change and new financial instrument both touch it → split, Extract Class); Shotgun Surgery (one change requires many small edits across many classes → Move Method/Field to bring together, Inline Class); the two are opposites.
