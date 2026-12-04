# R-181 · OWASP Secure Coding with AI cheat sheet, from memory

Written 2026-12-05 by Claude from memory, before reading it. I do not know this
cheat sheet's content; these are guesses at what it likely says.

OA1 Treat AI-generated code as untrusted: review it like code from an unknown contributor; run SAST, dependency scanning and tests on it.
OA2 Verify every package the assistant suggests exists and is the intended one (slopsquatting / package hallucination); pin versions.
OA3 Don't paste secrets, credentials or proprietary/sensitive data into prompts; configure tools so code isn't used for training; use enterprise settings.
OA4 Give coding agents least privilege: restrict file system, network and shell access; require approval for commands; run in sandboxes/containers.
OA5 Watch for prompt injection via repository content (README, comments, issues) that steers agents; rules files / instruction files can be poisoned.
OA6 Ask for secure patterns explicitly in prompts (parameterized queries, input validation) but don't rely on prompting alone.
OA7 Keep a human accountable for merged code; label AI-assisted changes for review.
