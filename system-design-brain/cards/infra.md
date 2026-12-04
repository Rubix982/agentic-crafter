# Infrastructure for a small team (DevOps books)

Sources, from the user's library:
- tia: Scott Winkler, *Terraform in Action* (Manning, 2021); cited by printed page.
- dd: Nigel Poulton, *Docker Deep Dive* (May 2020 ed.); the PDF has no printed page numbers, cited by PDF page.
- ha: Nick Ramirez, *Load Balancing with HAProxy* (2016); the PDF has no printed page numbers, cited by PDF page.

The local copy of Brikman's *Terraform: Up & Running* (1st ed., 2017) extracts as font-shifted text that cannot be quote-checked, so it is not used. Secrets handling is in websec.secrets-out-of-code; timeouts in general are in the releaseit.* cards; rollbacks in bl.* cards.

### tia.remote-state
- phase: operate
- ask: Where does the infrastructure-as-code state live: on one laptop, committed to the repository, or in a remote backend with locking, encryption and version history?
- drives: The backend for Terraform (or similar) state; locking so two applies cannot run at once; encryption at rest and access policy for the state, which holds secrets; state history for recovery.
- branches:
  - if state is on one person's machine -> nobody else can reconcile changes with what is deployed; move it to a shared remote backend before a second person or a CI pipeline runs apply (tia p. 129).
  - if state is committed to version control -> it can expose sensitive information and does not prevent race conditions (tia pp. 129–130).
  - if two runs can apply at the same time -> the state can fall out of sync with what is deployed ("corrupted state"); use a backend with a state lock (tia p. 130).
  - if you choose a backend -> check that it locks, stores sensitive data securely and keeps a history of state revisions; the S3 pattern adds a lock table, encryption with a managed key and a least-privilege policy (tia pp. 130–131).
- skip when: [inferred] A single person experimenting with throwaway infrastructure.
- story: The book's scenario: a colleague needs to change and redeploy, but without the state file there is no way to reconcile with production; and two people running apply and destroy at once corrupt the state (tia pp. 129–130).
- source: Winkler, "Terraform in Action", p. 129 (ch. 6 "Terraform with friends"; also p. 130)
- evidence: "Checking in the state file to a VCS repository is not recommended"

### tia.refactor-without-destroy
- phase: operate
- ask: When infrastructure code is reorganised (resources renamed, moved into a module), will the next apply treat them as new resources and destroy the old ones, including a database?
- drives: Reading every plan for destroys before applying; moving resources in state rather than letting them be recreated; protection on stateful resources; reviewing generated infrastructure code the same way.
- branches:
  - if a refactor changes resource addresses -> Terraform does not know the new addresses are the same resources and plans to destroy and recreate them; read the plan's destroy count before applying (tia p. 252).
  - if the resource holds data (a database, a bucket, logs) -> the risk is data loss, not just downtime; move its state to the new address first (tia pp. 252–253).
  - if you consider editing the state file by hand -> don't, except in niche cases such as correcting provider errors; use the tool's state-moving commands (tia p. 253).
  - if an AI assistant rewrites or tidies infrastructure code -> [inferred] treat any plan line with "destroy" on a stateful resource as a stop sign.
- skip when: [inferred] Stateless resources that can be recreated without loss or downtime.
- story: Moving IAM resources into a module produced "Plan: 9 to add, 0 to change, 7 to destroy": every resource would have been destroyed and recreated (tia p. 252).
- source: Winkler, "Terraform in Action", p. 252 (ch. 10 "Testing and refactoring")
- evidence: "Often, it isn’t an issue of resources being destroyed and re-created; it’s an issue of data loss."

### dd.small-images
- phase: operate
- ask: What goes into the production container image: only what the app needs to run, or also compilers, build tools, caches and test files?
- drives: Multi-stage builds; the base image; image size and pull time; vulnerability count; what an attacker finds inside a running container.
- branches:
  - if the image contains build tools -> they ship to production with it; use a multi-stage build, where each FROM starts a stage and the final stage copies in only the built artefacts (dd pdf pp. 112–114).
  - if images are large -> they are slower to build, push and pull, harder to work with, and carry more potential vulnerabilities and attack surface (dd pdf p. 112).
  - if secrets are needed at build time -> do not bake them in; see websec.secrets-out-of-code.
- skip when: [inferred] Local development images that never leave the machine.
- story: Poulton's example: build tools pulled in by a RUN instruction stay in the shipped image unless the build is split into stages (dd pdf p. 112).
- source: Poulton, "Docker Deep Dive", pdf p. 112 (chapter on containerising an app; also pp. 113–114)
- evidence: "Big means slow. Big means hard to work with."

### ha.health-checks
- phase: operate
- ask: How quickly does the load balancer stop sending users to a failed server, how slowly does it trust a recovered one, and do its checks test what users actually use?
- drives: Health-check interval, fall and rise thresholds; TCP versus HTTP checks; backup servers; connect, client and server timeouts in the defaults.
- branches:
  - if a server fails -> users keep reaching it for up to the check interval times the fall threshold; at 10 seconds and 2 failures, that is 20 seconds (ha pdf p. 65).
  - if checks run very often -> they add load to the servers; if rarely, users hit dead servers longer (ha pdf p. 65).
  - if a server comes back -> require several successful checks before it rejoins (the default is two); "fail fast and recover slow" (ha pdf p. 65).
  - if the service speaks HTTP -> a TCP check only proves the port is open; use HTTP checks and decide which responses count as healthy (ha pdf pp. 64–65).
  - in every case -> set connect, client and server timeouts in the defaults section; the book’s base configuration sets all three (ha pdf p. 28).
- skip when: [inferred] A single server with no load balancer in front.
- story: By default a server must fail three consecutive checks before it is considered down, to ride out momentary losses of connectivity (ha pdf p. 65).
- source: Ramirez, "Load Balancing with HAProxy", pdf p. 65 (chapter "Detecting and Reacting to Failure")
- evidence: "One tactic is to fail fast and recover slow"
