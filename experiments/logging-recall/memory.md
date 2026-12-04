# R-080 · Application logging, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

OWASP Logging Cheat Sheet
- LG1 Never log directly: session identifiers (hash them if needed), access tokens, passwords, database connection strings, encryption keys and other secrets, payment card data, bank account details; sensitive personal data should be removed, masked, sanitised, hashed or encrypted.
- LG2 Log injection: sanitise event data, especially carriage returns and line feeds, so attackers cannot forge log entries.
- LG3 Events to log include input and output validation failures, authentication successes and failures, authorisation (access control) failures, session management failures, application errors and system events, and use of higher-risk functions (user and permission changes, admin actions, data import and export).
- LG4 Each entry records when, where, who and what (time, application and address, user identity, event type, severity and description).
- LG5 Protect logs from tampering and unauthorised access, and set retention by legal and business needs.
