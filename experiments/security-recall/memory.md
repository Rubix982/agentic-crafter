# R-045 · What the OWASP Cheat Sheets say, from memory

Written 2026-12-04 by Claude from memory, before fetching them.

Authorization Cheat Sheet
- AZ1 Deny by default; enforce least privilege; validate permissions on every request, server-side, never only in the UI.
- AZ2 Prefer attribute- or relationship-based access control over role-based for complex apps.
- AZ3 Check access at the object level, not only the function level; unit and integration tests for authorization.

Insecure Direct Object Reference (IDOR) Prevention Cheat Sheet
- ID1 Check that the user may access each object referenced by an identifier on every request.
- ID2 Random or indirect identifiers make guessing harder but are not access control.

Secrets Management Cheat Sheet
- SM1 Centralise secrets in a vault or managed service; no hard-coded secrets; least privilege per secret.
- SM2 Rotate secrets automatically; detect leaked secrets in repositories and CI (pre-commit hooks, scanning).
- SM3 Short-lived, dynamic secrets where possible; audit access to secrets.

Password Storage Cheat Sheet
- PS1 Argon2id first, then scrypt, then bcrypt (work factor 10 or more), PBKDF2 for FIPS; salts are automatic in these.
- PS2 A pepper stored separately is optional defence in depth; bcrypt has a 72-byte input limit.

Session Management Cheat Sheet
- SE1 Session IDs with at least 64 bits of entropy; cookies Secure, HttpOnly, SameSite; regenerate the ID after login.
- SE2 Idle and absolute timeouts; invalidate the session on the server at logout.

Authentication Cheat Sheet
- AU1 Generic error messages ("invalid username or password") to avoid account enumeration; same response time.
- AU2 Multi-factor authentication is the strongest single defence; protect against credential stuffing and brute force with lockout or throttling.
- AU3 Minimum password length 8 with MFA, 15 without (NIST), maximum at least 64; no composition rules; check against breached passwords.

SQL Injection Prevention Cheat Sheet
- SQ1 Primary defences: prepared statements with parameterised queries, properly built stored procedures, allow-list input validation; escaping user input is strongly discouraged as a last resort.
- SQ2 Table and column names cannot be parameterised: map from an allow-list.

Cross Site Scripting Prevention Cheat Sheet
- XS1 Output encoding for the context (HTML body, attribute, JavaScript, CSS, URL); frameworks auto-escape, but escape hatches (dangerouslySetInnerHTML, bypassSecurityTrust*) reintroduce the risk.
- XS2 HTML sanitisation (DOMPurify) when users submit HTML; a Content Security Policy as defence in depth.

File Upload Cheat Sheet
- FU1 Allow-list extensions; do not trust Content-Type; validate the file signature; rename files; store outside the web root or on a separate domain; size limits; scan for malware.

Logging Cheat Sheet
- LG1 Log authentication and authorization failures and input validation failures; never log secrets, session IDs or passwords; protect logs from injection.
