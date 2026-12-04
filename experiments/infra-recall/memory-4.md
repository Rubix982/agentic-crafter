# R-099 · Twelve-Factor App, from memory

Written 2026-12-04 by Claude from memory, before reading the factor pages (only the introduction had been seen).

The Twelve-Factor App (12factor.net, Heroku contributors)
- TF1 Config: store config, everything that varies between deploys, in environment variables; a test is whether the codebase could be made open source at any moment without compromising credentials; avoid grouping config into named environments such as "development" and "staging", which do not scale.
- TF2 Dev/prod parity: keep the time gap, the personnel gap and the tools gap small; resist using different backing services in development and production (for example SQLite locally and PostgreSQL in production), because small incompatibilities break code that passed tests.
- TF3 Disposability: processes start fast and shut down gracefully on SIGTERM; a worker returns its current job to the queue; processes should be robust against sudden death.
- TF4 Logs: treat logs as event streams; the app writes them unbuffered to stdout and does not manage log files; the environment routes them.
- TF5 Backing services: databases, queues, mail services and caches are attached resources, swappable by changing config, with no distinction between local and third-party services.
