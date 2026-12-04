# R-101 · CSRF, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Cross-Site Request Forgery Prevention Cheat Sheet
- CS1 A malicious site makes the user's browser send a state-changing request to your site, which arrives with the user's cookies and is treated as genuine.
- CS2 Defences: the synchronizer token pattern (a per-session or per-request token checked by the server), a signed double-submit cookie when state cannot be kept, custom request headers for APIs called by JavaScript, checking Origin or Referer, and Fetch Metadata headers (Sec-Fetch-Site).
- CS3 SameSite cookie attributes (Lax or Strict) reduce CSRF but are defence in depth, not a replacement for tokens.
- CS4 Do not change state with GET requests.
- CS5 Any cross-site scripting (XSS) flaw defeats CSRF defences.
- CS6 Login forms need CSRF protection too (login CSRF).
