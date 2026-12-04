# R-064 · NIST SP 800-63B-4 password and authenticator rules, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

NIST SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management (final, 2025)
- NB1 Passwords used as the only factor must be at least 15 characters; passwords used with another factor at least 8; verifiers should allow at least 64.
- NB2 Verifiers shall not impose composition rules (requiring mixtures of character types).
- NB3 Verifiers shall not require periodic password changes, but shall force a change when there is evidence of compromise.
- NB4 Verifiers shall compare new passwords against a blocklist of commonly used, expected or compromised values.
- NB5 No password hints and no knowledge-based security questions.
- NB6 Verifiers shall allow password managers and autofill (including paste).
- NB7 All printing ASCII characters, the space and Unicode characters should be accepted.
- NB8 One-time codes sent by SMS or phone call are a "restricted" authenticator.
- NB9 At AAL2, verifiers must offer a phishing-resistant option; syncable authenticators (passkeys) are allowed at AAL2 under conditions.
