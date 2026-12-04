# Infrastructure for a small team (DevOps books)

Sources, from the user's library:
- tia: Scott Winkler, *Terraform in Action* (Manning, 2021); cited by printed page.
- dd: Nigel Poulton, *Docker Deep Dive* (May 2020 ed.); the PDF has no printed page numbers, cited by PDF page.
- ha: Nick Ramirez, *Load Balancing with HAProxy* (2016); the PDF has no printed page numbers, cited by PDF page.
- doc cron-k8s-cronjob: Kubernetes documentation, "CronJob" (concept page), and doc cron-gha-schedule: GitHub Docs, "Events that trigger workflows" (schedule), both fetched 2026-12-04, cited as whole documents (added R-074).
- doc twelve-factor: The Twelve-Factor App (12factor.net), factors III Config, IV Backing services, IX Disposability, X Dev/prod parity, XI Logs, fetched 2026-12-04, cited by "## " section (added R-099).
- doc docker-owasp: OWASP Docker Security Cheat Sheet (markdown, fetched 2026-12-04), cited by "## " section (added R-107).
- doc net-cisa-aa23-278a: NSA and CISA joint advisory AA23-278A, "NSA and CISA Red and Blue Teams Share Top Ten Cybersecurity Misconfigurations" (5 October 2023; the media.defense.gov PDF refused plain curl with 403, so the cisa.gov HTML is used); doc net-aws-vpc-practices, net-aws-private-nat: AWS VPC User Guide pages; doc net-aws-rds-scenarios, net-aws-rds-vpc: AWS RDS User Guide pages; fetched 2026-12-04 (added R-115).
- doc push-fcm-tokens: Firebase documentation, "Best practices for FCM registration management" (fetched 2026-12-04; FCM is moving from registration tokens to Firebase Installation IDs, and the guide covers both) (added R-128).
- doc edge-nginx-limit-req: nginx.org, "Module ngx_http_limit_req_module"; doc edge-nginx-blog-2017: NGINX Community Blog, "Rate Limiting with NGINX" (Amir Rawdat, 12 June 2017), whose editor's note says its description of bursts and two-stage limiting is inaccurate, so only its section on multiple limits is used; fetched 2026-12-05 (added R-133).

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

### kur.liveness-vs-readiness
- phase: operate
- ask: For each service in Kubernetes (or any orchestrator), what tells the platform to restart a container, and what tells it to stop sending traffic, and are those two checks kept separate?
- drives: A liveness check that tests whether the app works, not just whether the process runs; a readiness check that gates traffic during start-up, deploys and overload; what each endpoint checks (its own state, not every dependency). [inferred: the dependency point is not in the book]
- branches:
  - if only the process is checked -> a deadlocked app still looks healthy; add an application-level liveness check, such as an HTTP request to a health path (kur p. 54).
  - if one check is used for both purposes -> liveness failures restart the container, while readiness failures only remove it from the load balancer; mixing them restarts containers that merely need time, or sends traffic to ones that cannot serve (kur p. 55).
  - if probes have default timings -> the book's example waits 5 seconds before the first probe, allows 1 second per response, probes every 10 seconds and restarts after three consecutive failures; set these for your app's start-up time (kur p. 55).
- skip when: [inferred] No orchestrator; a single process supervised by the host.
- story: The book's kuard demo: clicking "Fail" on the liveness tab makes Kubernetes kill and recreate the container once the probes fail (kur p. 55).
- source: Burns, Beda & Hightower, "Kubernetes: Up and Running", p. 55 (2nd ed., ch. 5; also p. 54)
- evidence: "Containers that fail readiness checks are removed from service load balancers."

### kur.requests-and-limits
- phase: operate
- ask: For each container, what CPU and memory does it request, what limits does it have, and what happens to it when the machine runs short?
- drives: Requests (what scheduling reserves) and limits (what the kernel enforces) per container; out-of-memory restarts; CPU throttling; how many replicas fit on a node.
- branches:
  - if only requests are set -> a container may use spare CPU beyond its request, shared among pods on the node; but when the node runs out of memory, containers using more than they requested are terminated and restarted (kur pp. 57–58).
  - if limits are set -> the kernel enforces them even when the machine is idle: a 0.5-core limit only ever gets 0.5 cores, and past a memory limit allocations fail (kur p. 59).
  - if nothing is set -> [inferred] scheduling cannot plan capacity and one noisy container can starve its neighbours; see saas.noisy-neighbour for the tenant version.
- skip when: [inferred] A single container per machine with nothing else competing.
- story: The book's arithmetic: one pod requesting 0.5 CPU alone on a 2-core machine uses all 2 cores; with four such pods each gets the 0.5 it requested (kur p. 58).
- source: Burns, Beda & Hightower, "Kubernetes: Up and Running", p. 59 (2nd ed., ch. 5; also pp. 57–58)
- evidence: "A container with a CPU limit of 0.5 cores will only ever get 0.5 cores, even if the CPU is otherwise idle."

### gha.pin-and-least-privilege
- phase: security
- ask: Do the CI workflows run third-party actions pinned to exact commits, with the narrowest token permissions, without pasting untrusted text into shell scripts, and without public pull requests reaching your own machines?
- drives: Action references by full commit SHA; the default GITHUB_TOKEN permissions; how event data (issue titles, branch names, pull request bodies) reaches scripts; where runners run; short-lived cloud credentials via OpenID Connect.
- branches:
  - if actions are referenced by tag or branch -> a compromised action repository can change what runs; pin to a full-length commit SHA, and use tags only for creators you trust ("Pin actions to a full-length commit SHA").
  - if workflow tokens have broad permissions -> anyone with write access can read the repository's secrets; give the GITHUB_TOKEN the minimum permissions each job needs ("Principle of least privilege").
  - if a run step interpolates event data directly -> it allows script injection; pass the value through an intermediate environment variable ("Good practices for mitigating script injection attacks").
  - if the repository is public and uses self-hosted runners -> anyone can open a pull request and run code on your machine; self-hosted runners should almost never be used for public repositories ("Self-hosted runners").
  - if workflows deploy to a cloud -> [inferred from the page's OpenID Connect guidance] exchange a short-lived token instead of storing long-lived keys; see websec.secrets-out-of-code.
- skip when: [inferred] No CI, or only first-party actions in a private repository with no secrets.
- story: The page's own reasoning: pinning to a commit SHA means an attacker who backdoors the action's repository would also need a SHA-1 collision for a valid Git object ("Pin actions to a full-length commit SHA").
- source: GitHub Docs, "Secure use reference" for GitHub Actions, section "Pin actions to a full-length commit SHA" (also "Principle of least privilege", script injection, "Self-hosted runners") [doc gh-secure-use]
- evidence: "self-hosted runners should almost never be used for public repositories on GitHub"

### pcs.mfa-for-privileged-access
- phase: security
- ask: Do the accounts that can change everything (the cloud account owner, administrators, the domain registrar, the email account that can reset all the others) require a second factor, and which kind?
- drives: Second factors on every privileged and recovery account; which second factor (authenticator app or hardware key rather than text message); where the initial authenticator secrets are kept; single sign-on that enforces it centrally.
- branches:
  - if lost or stolen credentials would have high impact (privileged access, sensitive data, or an email account that can reset other passwords) -> two-factor authentication is a must; for most other access it should be the default (pcs p. 29).
  - if the second factor is a text message -> it is falling out of favour because phone numbers can be stolen by SIM cloning or number porting, and messages intercepted; new setups should not use it, and existing ones should move off it (pcs p. 30).
  - if you use time-based one-time passwords -> the initial secret (usually a QR code) lets any device generate valid codes; forget it or keep it somewhere physically safe after setup (pcs p. 30).
  - if staff sign in through single sign-on -> the provider may already enforce two factors; check that it does (pcs p. 29).
  - for your customers' logins -> see websec.passwords-and-sessions.
- skip when: Never for privileged or recovery accounts.
- story: Dotson's banking example: reading a balance may be low-impact, but transferring money is high-impact and should require two factors (pcs p. 29).
- source: Dotson, "Practical Cloud Security", p. 29 (ch. 4, "Multi-Factor Authentication"; also p. 30)
- evidence: "2FA should really be the default for most access"

### cron.scheduled-jobs
- phase: operate
- ask: For each job that runs on a schedule (nightly billing, reports, cleanups, syncs), what happens if the scheduler starts it twice, skips it, starts it late, or starts the next run while the last is still going; and who finds out when it did not run?
- drives: Idempotent jobs keyed by the scheduled time; a no-overlap policy or a lock; a deadline after which a late run is skipped; the time zone of the schedule; an alert when an expected run does not happen ("dead man's switch"); not scheduling on the hour.
- branches:
  - in every case -> make the job idempotent: Kubernetes creates a job approximately once per scheduled time, and in some circumstances two jobs or none (cron-k8s-cronjob).
  - if a run can take longer than the interval -> choose the overlap policy: Allow (the default) runs them concurrently, Forbid skips the new run, Replace stops the running one and starts the new (cron-k8s-cronjob).
  - if a run starts late -> set a deadline for how late it may still start; after it, that run is skipped. With more than 100 missed schedules, Kubernetes starts only the most recent and never the earlier ones (cron-k8s-cronjob).
  - if the job runs on GitHub Actions -> scheduled runs can be delayed at times of high load, especially at the start of every hour, and some may be dropped; schedule at another minute, and remember the minimum interval is every 5 minutes (cron-gha-schedule).
  - if the repository is public and quiet -> scheduled workflows are disabled automatically after 60 days without repository activity (cron-gha-schedule).
  - if the schedule is in a time zone with daylight saving -> on GitHub a run in the skipped spring-forward hour moves to the next valid time (2:30 AM becomes 3:00 AM); Kubernetes uses the controller's local time zone unless one is set (cron-gha-schedule; cron-k8s-cronjob). [inferred] Prefer UTC for anything that must run exactly once a day.
  - if a missed run would cost money or data (billing, backups, certificate renewal) -> [inferred] alert on the absence of a success signal, not only on failure; a job that never starts never fails.
- skip when: [inferred] Jobs whose occasional double or missed run is harmless, such as cache warming.
- story: GitHub's own note: during high load "some queued jobs may be dropped", so a schedule written for the top of the hour is the one most likely to be late or not run at all (cron-gha-schedule).
- source: Kubernetes documentation, "CronJob", section "Job creation" [doc cron-k8s-cronjob]
- evidence: "there are certain circumstances where two Jobs might be created, or no Job might be created"

### twelve.parity-and-disposability
- phase: operate
- ask: Does the app run on the same kinds of backing services in development as in production, can any process be stopped at any moment without losing work, and does everything that varies between deploys live outside the code?
- drives: Local services matching production (the same database engine, queue and cache); config in environment variables; how web and worker processes handle SIGTERM; whether jobs are idempotent and return to the queue; logs written to stdout and routed by the platform.
- branches:
  - if development uses a different database or cache than production (SQLite locally, PostgreSQL in production) -> resist it, even behind an adapter: tiny incompatibilities make code that passed tests fail in production (twelve-factor, "Dev/prod parity").
  - if code reaches production days or weeks after it is written, or someone else deploys it -> shrink the time and personnel gaps: deploy within hours, and have the author watch the deploy (twelve-factor, "Dev/prod parity").
  - if config lives in code -> move everything that varies between deploys (resource handles, credentials, hostnames) into environment variables; the test is whether the code could be made public at any moment without exposing credentials (twelve-factor, "Config"; secrets in websec.secrets-out-of-code).
  - if a process is stopped for a deploy or scale-down -> on SIGTERM a web process stops accepting requests and finishes current ones; a worker returns its current job to the queue; this assumes jobs are reentrant, through a transaction or idempotency (twelve-factor, "Disposability"; see ddia.retry-twice).
  - if the machine dies without warning -> use a queue that returns jobs when a worker disconnects or times out, and design for unexpected termination (twelve-factor, "Disposability").
  - if the app writes its own log files -> write unbuffered to stdout and let the environment collect and route the stream (twelve-factor, "Logs"; what to log in websec.logging-what-and-what-not).
  - if you want to swap a local database for a managed one -> treat each backing service as an attached resource, changed by config, not code (twelve-factor, "Backing services").
- skip when: [inferred] A prototype that runs only on the developer's machine and is never deployed.
- story: The methodology's own example of the tools gap: developers on Nginx, SQLite and OS X while production runs Apache, MySQL and Linux (twelve-factor, "Dev/prod parity").
- source: The Twelve-Factor App, section "Dev/prod parity" (also "Config", "Backing services", "Disposability", "Logs") [doc twelve-factor]
- evidence: "The twelve-factor developer resists the urge to use different backing services between development and production"

### dd.run-least-privilege
- phase: security
- ask: When a container runs, as which user, with which kernel capabilities, with what access to the Docker daemon and the host's network, and could a compromise inside it become control of the host?
- drives: The USER in the Dockerfile or run command; --cap-drop all with only needed capabilities added; no --privileged; no-new-privileges; never mounting the Docker socket; how ports are published on a host firewall; read-only filesystems; resource limits; image scanning in CI.
- branches:
  - if a container mounts /var/run/docker.sock (or the daemon listens on TCP) -> anyone who reaches it has unrestricted root on the host; mounting the socket read-only does not make the API read-only (docker-owasp, "Rules").
  - if the image runs as root -> set an unprivileged user; the sheet calls this the best way to prevent privilege escalation (docker-owasp, "Rules").
  - if the container has default or extra capabilities -> drop all and add back only what is needed, never use --privileged, and run with --security-opt=no-new-privileges so setuid binaries cannot raise privileges (docker-owasp, "Rules").
  - if the host relies on UFW or a similar firewall -> Docker writes its own iptables rules and bypasses it: publishing -p 8000:8000 opens the port on all interfaces even if the firewall says deny; bind published ports to 127.0.0.1 for services only the host should reach (docker-owasp, "Rules").
  - if the app does not need to write to its filesystem -> make the root filesystem and volumes read-only, and set limits on memory, CPU, processes and restarts (docker-owasp, "Rules").
  - in every case -> keep the host and Docker patched, and scan images in CI (docker-owasp, "Rules"; dependencies in deps.*).
- skip when: [inferred] A managed platform that runs your code without giving you control of the container runtime; check its equivalent settings instead.
- story: The sheet's firewall trap: an operator adds a UFW rule to deny a port, publishes a container on that port, and the service is still reachable from the internet because Docker's rules are applied before the deny (docker-owasp, "Rules").
- source: OWASP Docker Security Cheat Sheet, section "Rules" [doc docker-owasp]
- evidence: "Giving someone access to it is equivalent to giving unrestricted root access to your host."

### net.what-the-internet-can-reach
- phase: security
- ask: Which parts of the system can be reached from the internet (only the load balancer or the platform's front door, or also app servers, the database, admin panels and caches), and if one part is taken over, what else can it reach?
- drives: Public and private subnets; where the database lives and whether it has a public address; database rules that name the app servers' security group rather than address ranges; outbound access through NAT; production separated from staging, CI and office machines; default credentials and settings changed before deploy; flow logs and an access analyser to find unintended paths.
- branches:
  - if servers run on a cloud network you control -> put the app servers in private subnets that receive requests only through a load balancer in the public subnets, with outbound internet through a NAT gateway; this is AWS's own production example (net-aws-private-nat).
  - if the database has a public access setting -> leave it off, so the instance has only a private address inside the network; when it is on, the endpoint resolves to a public address from outside and only the security group's rules stand between it and the internet (net-aws-rds-vpc).
  - if the app must reach the database -> allow the app servers' security group as the source on the database port, rather than an address range (net-aws-rds-scenarios).
  - if production shares a network with staging, CI or office machines -> segment it: NSA and CISA list lack of network segmentation among the ten most common misconfigurations they find, because a foothold anywhere lets an attacker move laterally; one of their mitigations is separate VPCs for essential cloud systems (net-cisa-aa23-278a).
  - if a component ships with default credentials or settings (admin consoles, databases, dashboards) -> change them before deployment; default configurations come first on the list (net-cisa-aa23-278a).
  - if customers deploy your software themselves -> the advisory asks software makers to carry the burden: no shared default passwords (make administrators set a strong one at installation), MFA on by default for privileged users, audit logs at no extra charge (net-cisa-aa23-278a).
  - if you want to know what is actually reachable -> flow logs show the traffic, and a tool such as AWS Network Access Analyzer finds unintended access paths (net-aws-vpc-practices).
  - if you run on a managed platform or a hosted database -> [inferred] the provider owns most of the network; what stays yours is the database's network setting, its address allow-list and its credentials.
- skip when: [inferred] A local prototype with no real data; never once production data exists.
- story: NSA and CISA assessment teams have often got into operational technology networks that organisations had assured them were fully air gapped, through special-purpose, forgotten or even accidental connections (net-cisa-aa23-278a).
- source: NSA and CISA, "NSA and CISA Red and Blue Teams Share Top Ten Cybersecurity Misconfigurations", advisory AA23-278A (5 October 2023) [doc net-cisa-aa23-278a]
- evidence: "Insufficient network segmentation allows an actor who has compromised a resource on the network to move laterally across a variety of systems uncontested."

### ha.algorithm-and-stickiness
- phase: operate
- ask: Once there is more than one server, how is each request assigned (in turn, to the least busy, by URL, or fill one server first); must a user keep returning to the same server; and if so, what happens to that user when the server fails?
- drives: The balancing algorithm for each backend; server weights; slow start for servers coming back under least-connections; maxconn per server so the load balancer does the queueing; whether sessions are sticky, and by cookie or source address; redispatch when a connection fails; static files excluded from stickiness; spare capacity for one or two failed servers.
- branches:
  - if requests are short and similar (web pages, static content) -> roundrobin, the default: each server in turn, equal shares; it does not check how busy a server is before sending it the next request (ha pdf p. 47).
  - if request times vary or connections are long (database queries across read replicas) -> leastconn: each request goes to the server with the fewest active connections; add slowstart so a server that comes back is not hit by the whole rush at once (ha pdf p. 49).
  - if servers differ in power -> give them weights (0 to 256); weight 0 or `disabled` takes one out for maintenance; a small weight on one server can carry a canary release, which works best when each client stays on one server (ha pdf p. 48).
  - if the backends are caches -> hash the URI so the same file always goes to the same cache, which raises the hit rate (ha pdf pp. 50–51).
  - if you want to keep server costs down -> `first` fills one server up to its maxconn before using the next, so idle ones can be switched off; set maxconn per server in any case, so connections queue at the load balancer, which can send them elsewhere, rather than at a slow server (ha pdf pp. 51–52).
  - if sessions live in one server's memory -> make them sticky: an inserted cookie is the most dependable way and stays unique per user even behind a shared address; a stick table keyed on source address also works for TCP, but sends everyone behind one NAT to the same server (ha pdf pp. 80–81).
  - if a server with sticky users fails -> health checks reroute its users once it is marked down, and `option redispatch` moves them as soon as a connection fails; redispatch covers failed connections only, not 500 errors (ha pdf pp. 83–84).
  - if static files go through the same backend -> exclude them from stickiness so any server can serve them (ha pdf pp. 85–86).
  - if sessions can be kept out of server memory -> [inferred] put them in a shared store or a signed token so any server can answer and stickiness is not needed; see twelve.parity-and-disposability and websec.session-lifetime.
- skip when: [inferred] One server, or a managed platform whose load balancer you cannot configure; the question of where sessions live still applies.
- story: Ramirez's warning on sticky cookies: without the `nocache` option, an intermediary proxy may cache the response that sets the cookie, and "all users may have gotten the same, cached cookie", putting everyone on one server; `nocache` sends Cache-Control: private (ha pdf p. 80; compare http.personal-responses-not-shared).
- source: Ramirez, "Load Balancing with HAProxy", pdf p. 47 (chapter "Load Balancing Algorithms"; also pp. 48–52, 80–86)
- evidence: "The roundrobin algorithm doesn't check how much load is on a server before sending the next request."

### push.device-tokens
- phase: operate
- ask: For each app install that can receive push notifications, does the server store its registration (token or installation ID) with a last-seen timestamp, refresh it regularly, delete it when the push service says it is invalid, and stop sending to (and unsubscribe from topics) installs that have gone stale?
- drives: A registrations table keyed by user and install, with a timestamp updated on every upload; a scheduled refresh from the app (monthly is typical; never more often than weekly); a staleness window checked before sending and by a daily clean-up job; handling of invalid-registration errors; topic resubscription when the ID changes and unsubscription when stale.
- branches:
  - if the app uploads its registration once -> upload it on start-up and whenever it changes, and store it with a timestamp updated on every upload, so the server knows when the install last synchronised (push-fcm-tokens).
  - if registrations are never refreshed -> have the app re-send its current registration on a schedule and update the timestamp even if it did not change; a monthly refresh is the example, and there is no benefit to refreshing more often than weekly (push-fcm-tokens).
  - if old registrations stay in the table -> pick a staleness window (FCM's default view is one month without connecting), check it before sending, and delete stale ones in a daily job; on Android, FCM expires a registration after 270 days of inactivity and rejects sends to it, while iOS relies on APNs, which has no such expiry (push-fcm-tokens).
  - if a send returns UNREGISTERED (404), or INVALID_ARGUMENT (400) when the payload is certainly valid -> delete that registration; it will never be valid again (push-fcm-tokens).
  - if the product uses topics -> resubscribe whenever the installation ID changes, and unsubscribe installs idle beyond the staleness window (push-fcm-tokens).
  - if delivery rates suddenly look terrible -> check for stale registrations first: sending to them shows up as a dramatic but not valid drop in delivery rates in the console and BigQuery exports (push-fcm-tokens).
  - if FCM's identifiers are changing under you -> FCM is moving from registration tokens to Firebase Installation IDs; both are supported during the transition, and the same practices apply to both (push-fcm-tokens).
- skip when: [inferred] The product has no mobile app or web push; email and SMS have their own address-hygiene rules (mail.sender-requirements, websec.sms-pumping).
- story: The guide's own warning: a device can be lost, destroyed or put into storage and forgotten, and sends and topic fan-outs to its stale registration are unlikely ever to be delivered, while still counting against your delivery figures (push-fcm-tokens).
- source: Firebase documentation, "Best practices for FCM registration management" [doc push-fcm-tokens]
- evidence: "There is no benefit to doing the refresh more frequently than weekly."

### edge.nginx-limit-req
- phase: security
- ask: If NGINX (or a similar proxy) limits request rates in front of the app, what key does it count by, what rate and burst does each location allow, are excess requests delayed or rejected, what status do rejected clients see, and was the limit tried in dry-run mode before it was switched on?
- drives: The limit_req_zone key ($binary_remote_addr, a user or API-key variable, $server_name) and zone size; rate per location (r/s, or r/m below one a second); burst, nodelay or delay; limit_req_status; several limits stacked (per address and per server); dry-run and log level; which paths are limited (login, search, expensive APIs).
- branches:
  - if a limit is set with no burst -> the maximum burst defaults to zero, so any request faster than the rate is terminated with an error at once; set a burst sized to legitimate spikes (edge-nginx-limit-req).
  - if a burst is set without nodelay -> excess requests up to the burst are delayed so they are processed at the configured rate, and only beyond the burst are they rejected; add nodelay if delaying them is not wanted, or delay=N (since 1.15.7) to let the first N excess requests through and delay the rest (edge-nginx-limit-req).
  - if clients should be told to slow down -> rejected requests get 503 by default; set limit_req_status (since 1.3.15) to the code you want, typically 429 (edge-nginx-limit-req; sdi.rate-limit-distributed).
  - if limits are needed per client and overall -> use several limit_req directives, for example one keyed by client address and one by server name; all matching limits apply, so the most restrictive wins and the longest delay is used (edge-nginx-limit-req; edge-nginx-blog-2017).
  - if the key is the client address -> use $binary_remote_addr (4 bytes for IPv4, 16 for IPv6) rather than $remote_addr; one megabyte of zone holds about 16 thousand states on 32-bit platforms or 8 thousand on 64-bit; when full, the least recently used state is dropped, and if that is not enough the request fails (edge-nginx-limit-req).
  - if the key is empty for a request -> that request is not counted at all, which matters when the key is a variable such as an API key that some requests lack (edge-nginx-limit-req).
  - if you are about to switch a limit on -> run it with limit_req_dry_run on (since 1.17.1), which counts excess requests without limiting, and watch $limit_req_status and the logs first (edge-nginx-limit-req).
  - if you read tutorials on bursts -> check them against the module documentation; NGINX's own 2017 blog post now carries an editor's note that its description of bursts and two-stage limiting is inaccurate, because burst and delay work at a sliding millisecond rate (edge-nginx-blog-2017).
- skip when: [inferred] The product sits behind a platform or CDN whose rate limiting you use instead; the same questions (key, rate, burst, status, dry run) apply to its settings.
- story: NGINX's own explanation of rate limiting, introduced as "one of the most useful, but often misunderstood and misconfigured, features of NGINX", was itself found to describe bursts inaccurately, and an editor's note now sends readers to the module documentation (edge-nginx-blog-2017).
- source: nginx.org, "Module ngx_http_limit_req_module" [doc edge-nginx-limit-req]
- evidence: "Excessive requests are delayed until their number exceeds the maximum burst size in which case the request is terminated with an error."
