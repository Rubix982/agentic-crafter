# R-178 · Clean Architecture ch. 11 (DIP), from memory

Written 2026-12-05 by Claude from memory, before reading the chapter.

DI1 The most flexible systems are those in which source code dependencies refer only to abstractions, not to concretions; in statically typed languages, use/import/include should refer only to source modules containing interfaces, abstract classes or other abstract declarations.
DI2 Treating this as a rule is unrealistic: depending on stable concrete things like java.lang.String is fine, because they rarely change; it's the volatile concrete elements we want to avoid depending on.
DI3 Stable abstractions: interfaces are less volatile than implementations; good designers work hard to reduce the volatility of interfaces.
DI4 Coding practices: don't refer to volatile concrete classes (refer to abstract interfaces; use Abstract Factories to create objects); don't derive from volatile concrete classes; don't override concrete functions; never mention the name of anything concrete and volatile.
DI5 Factories: creating volatile concrete objects requires special handling because creating needs a source dependency on the concrete class; the Abstract Factory pattern; the curved line (architectural boundary) separating the abstract from the concrete; dependencies cross it pointing toward the abstract side; flow of control goes the opposite way — hence "inversion".
DI6 Concrete components: DIP violations cannot be entirely removed; they can be gathered into a small number of concrete components (main) and kept separate from the rest of the system.
