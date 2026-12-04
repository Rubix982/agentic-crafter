# R-113 · OWASP ASVS 5.0, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Application Security Verification Standard
- AS1 ASVS 5.0.0 was released in May 2025 (at OWASP Global AppSec EU, Barcelona), replacing 4.0.3 (2021).
- AS2 Three levels: L1 the minimum, for all applications (in 4.0 described as "low assurance", fully penetration-testable); L2 for most applications handling sensitive data (the recommended level for most apps); L3 for the most critical applications (high-value transactions, medical, critical infrastructure), requiring deeper verification.
- AS3 Each level includes the one below it; requirements are cumulative.
- AS4 In 5.0 the levels were re-based on risk reduction and the effort to implement, and L1 is no longer defined as "testable from outside with no access to code" (the 4.0 black-box definition of L1 was dropped).
- AS5 5.0 has about 350 requirements across 17 chapters (V1–V17), renumbered from 4.0; requirement IDs take the form v5.0.0-1.2.3 to be unambiguous across versions.
- AS6 5.0 removed requirements that were not testable or were duplicates, and dropped direct CWE mappings for each requirement.
- AS7 ASVS is meant to be used as a requirements checklist for developers, as a basis for testing (with the OWASP Web Security Testing Guide), and for procurement/contracts; organisations are encouraged to fork and adapt it rather than apply it blindly.
- AS8 ASVS is not a certification; nobody can claim an "ASVS certified" product from OWASP.
