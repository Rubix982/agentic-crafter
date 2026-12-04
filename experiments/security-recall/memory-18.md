# R-126 · Adding MFA (OWASP Multifactor Authentication Cheat Sheet), from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Multifactor Authentication Cheat Sheet
- MF1 MFA is the best defence against password-related attacks; Microsoft's figure that MFA would have stopped 99.9% of account compromises is cited.
- MF2 Factors: something you know, have, are (and sometimes location / behaviour); passwords plus security questions are both "know" and so not MFA.
- MF3 Prefer phishing-resistant factors (FIDO2/WebAuthn security keys, passkeys); TOTP apps are good; SMS and phone calls are weaker (SIM swapping, interception) but better than nothing; email codes are weak.
- MF4 Require MFA again (re-authentication) for sensitive actions: changing password, email or MFA settings, disabling MFA, high-value transactions.
- MF5 Provide recovery: single-use backup/recovery codes generated at enrolment, stored hashed; account recovery through support with strong identity checks; resetting MFA must not be easier than bypassing it.
- MF6 When MFA fails after a correct password, tell the user (notify of a failed attempt) since the password is likely compromised; rate-limit MFA attempts (TOTP codes are brute-forceable).
- MF7 Implement MFA at the authentication step, not at a separate page that can be skipped (check the second factor server-side before issuing the full session).
- MF8 Offer "remember this device" with care; risk-based / adaptive MFA can reduce prompts.
