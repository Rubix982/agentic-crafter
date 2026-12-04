# R-123 · Password reset and sign-in links (OWASP Forgot Password Cheat Sheet), from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Forgot Password Cheat Sheet
- FP1 Return a consistent message for existing and non-existing accounts ("If that email is in our system, we will send you a reset link") and keep response times uniform, to prevent user enumeration.
- FP2 Rate-limit or otherwise protect the reset request against automated flooding of a user's inbox (and use CAPTCHA if needed).
- FP3 Reset tokens must be randomly generated with a cryptographically secure generator, long enough, stored securely (e.g. hashed), single use, and expire after an appropriate period.
- FP4 Do not build the reset URL from the Host header (host header injection); use a hard-coded / configured trusted domain.
- FP5 Send the link over HTTPS; the reset page should add a Referrer-Policy (no-referrer) to avoid leaking the token through the Referer header to third parties.
- FP6 After a successful reset, do not log the user in automatically? (OWASP says users should log in again rather than be signed in automatically); invalidate existing sessions (offer or force logging out other sessions), and notify the user that the password was changed.
- FP7 Ask the user to enter the new password twice, and apply the normal password policy.
- FP8 Security questions should not be the sole mechanism; OWASP discourages them.
- FP9 Do not change the account (lock it) merely because a reset was requested.
