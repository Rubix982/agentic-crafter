# Cards — Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield; O'Reilly 2020)

Chapters read: ch. 2 "Understanding Adversaries" (pp. 15–34), ch. 4 "Design Tradeoffs" (pp. 43–59), ch. 5 "Design for Least Privilege" (pp. 61–88), ch. 6 "Design for Understandability" (pp. 89–119; pp. 115–116 on typed injection sinks skimmed as code-level), ch. 8 "Design for Resilience" (pp. 143–181), ch. 9 "Design for Recovery" (pp. 183–215), ch. 10 "Mitigating Denial-of-Service Attacks" (pp. 217–229). Page numbers are printed pages (PDF index = printed + 36). Cards are ranked by how much the answer would change a typical new design.

### bsrs.who-would-attack
- phase: security
- ask: Who would gain from breaking into or disrupting this system, and what would they be after? (attacker motivations and profiles)
- drives: How much to spend on defense and on what kind: basic account protection first, then layered controls and fast restore, or a long-running program against a well-funded adversary. The book says to cover simple basics such as two-factor login before exotic threats, because attackers pick the cheapest method that works (pp. 32–33).
- branches:
  - if the system stores private messages, location data or similar personal information -> expect interest from intelligence or law-enforcement agencies; protect the most sensitive assets early and keep adding layers, aiming to make an attack expensive and likely to be caught rather than impossible (pp. 20–21).
  - if it hosts user content, touches a controversial cause, or is used by activists -> plan for patched, layered controls, resistance to traffic floods, and backups that can restore system and data quickly (p. 22).
  - if the likely attacker is a criminal after money -> make the easy paths costly; criminals go for the cheapest route and will move to a softer victim (p. 23).
  - if it holds something usable against other people, such as a code-signing certificate -> it is a stepping stone even if its own data is dull; Adobe's signing certificate was the attackers' goal in 2012 (p. 32).
- skip when: The book offers no case; its conclusion warns against underestimating your own value as a target (p. 34). [inferred] A throwaway prototype with no real users, data or credentials.
- story: A fitness-tracking company published a heatmap of users' runs, and in 2018 analysts noticed it revealed secret military bases in Syria because soldiers had logged their workouts (p. 21).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 2 "Understanding Adversaries", p. 21 (branches also pp. 20, 22–23, 32–34)
- evidence: "Sometimes you might be a target without realizing it."

### bsrs.hold-sensitive-data
- phase: data
- ask: Does the system need to keep the sensitive data at all, or could the data go straight to a specialist provider and never be stored here?
- drives: Whether to build storage, at-rest protection, compliance work and fraud checks in-house, or hand them to a third party and design around that dependency instead.
- branches:
  - if a provider can take the data (the book's case is card payments) -> less to leak, possibly simpler compliance, no at-rest protection to build, and the provider's fraud tools; in exchange you pay fees, follow their API changes on their schedule, and inherit their outages (pp. 51–52).
  - if transaction volume is high -> past some volume, processing in-house is probably cheaper (p. 51).
  - if you add a local queue so purchases survive a provider outage -> you are storing the sensitive data again (some payment data may never touch disk at all), and an insider can cut the provider link on purpose to make data pile up in the queue (p. 52).
  - if the provider's integration means linking its library into your server or loading its script in your web page -> that code runs with your privileges; prefer an open-protocol API, isolate payment pages in a separate web origin, or use a redirect at some cost to user experience (p. 53).
- skip when: [inferred] The system handles nothing that is regulated or harmful if leaked. The book also notes a product-level change, such as an ad-funded model, can remove payment handling entirely (p. 50).
- story: The book follows one chain: outsourcing payments to cut a security risk adds an availability risk; a buffer queue to cover the availability risk puts sensitive data back at rest; and that queue gives insiders a reason to break the provider link deliberately (p. 52).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 4 "Design Tradeoffs", p. 51 (also pp. 50, 52–53)
- evidence: "the best way to mitigate security concerns about sensitive data is to not hold that data in the first place"

### bsrs.smallest-trusted-core
- phase: boundaries
- ask: For your most important protection (for example, "only a user can see their own address"), which parts of the system must all be free of bugs for it to hold, and can that set be made small? (trusted computing base, security boundary)
- drives: How the system is split: which code and which data each component can reach, whether back-end services trust their internal callers, and whether sensitive pages get their own web origin.
- branches:
  - if one application process uses one database that every module can read and write -> the whole application, its database and the OS are inside the set; an injection bug in catalog search can leak every shipping address (pp. 107–108).
  - if a back end returns any user's data whenever an internal front end asks -> the front end is inside the set; require a short-lived per-user ticket minted by a central login service, so a hijacked front end reaches only users active during the attack (pp. 109–110).
  - if every page is served from one web origin -> a script-injection bug in a harmless page can act on checkout; serve purchasing from a separate origin (pp. 110–111).
  - if data consistency across features matters -> separation does not require separate databases; one database with table groups granted per workload identity still gives it (p. 108, footnote 13).
- skip when: [inferred] Every part of the system handles data of the same sensitivity for the same user, so there is no smaller core to carve out.
- story: In the book's widget-store monolith, a SQL injection in catalog search or a remote-code-execution bug in the web server is enough to read or change any user's data, because everything sits inside one trust boundary (p. 108).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 6 "Design for Understandability", p. 107 (also pp. 108–111)
- evidence: "it’s valuable to keep TCBs as small as possible, and to exclude any components that aren’t actually involved"

### bsrs.damage-by-access
- phase: security
- ask: Which data and which actions would do the most harm if someone with legitimate access misused them, whether by a typo, a stolen login, or on purpose? (least privilege, insider risk)
- drives: A small set of access tiers and the controls on each: who gets access, read or write, standing or temporary, and which actions need a second approver or a ticket reference.
- branches:
  - if the data or action is high-impact (user data, secrets, admin calls that delete data or bypass controls) -> no standing access; grant it temporarily and tie it to a ticket or a second person's approval (Table 5-1, ch. 5 p. 64; pp. 81–85).
  - if outsiders get insider-like access (open-source contributors, third-party API developers, contractors) -> treat them as insiders: review what they submit and limit what the API lets them reach (ch. 2 pp. 26–27).
  - if analysts or testers need production data -> give them separate environments and credentials, anonymized data, or short-lived read access; the book admits this is not cheap and says to start small, but warns that people without a usable test setup will test in production and bypass the controls (ch. 5 pp. 72–73).
  - if the asset is low-sensitivity (the book's example is source code) -> a relaxed policy can be worth its risk, because engineers learn, fix things outside their role, and broad visibility makes bad code harder to hide (ch. 5 p. 86).
- skip when: The book gives no case where the question can be skipped, only where the answer can be light: a small system may need just two or three ad hoc labels (ch. 5 p. 63), and strict control of low-sensitivity assets costs collaboration (p. 86).
- story: A man fired for poor performance was convicted of deleting 23 of his former employer's virtual servers, which cost the company key contracts (p. 26). Separately, one "/" accidentally added to Google's list of malware sites made Search warn on every result for about 40 minutes in 2009 (p. 29).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 2 "Understanding Adversaries", p. 25 (also ch. 2 pp. 26–29; ch. 5 "Design for Least Privilege" pp. 63–64, 72–73, 81–86)
- evidence: "Any permissions or privileges you assign to your insiders become available to an attacker."

### bsrs.blast-radius
- phase: boundaries
- ask: If one piece is compromised or fails (one service's credentials, one data center, one key, one customer's instance), how much else breaks or leaks with it? (blast radius, compartmentalization)
- drives: Where to draw compartments: a separate service account per class of data, per-location certificates and keys, credential rotation, and shared versus per-customer instances.
- branches:
  - if two services that touch different data (the book's example is photos and chat messages) run under one service account -> stealing one is stealing both; run them as separate roles even if one team owns both (p. 162).
  - if one certificate is shared by servers in every location -> a break-in at one site forces replacing it everywhere; per-location certificates let you revoke one site and keep serving from the rest (p. 164).
  - if a multi-region service depends on a back end that lives in one data center -> a local fire or fiber cut becomes a global outage (p. 163).
  - if compartments are cut very fine (per allowed parameter value) -> policy grows with clients times methods and needs coordinated client and server changes; one compartment per RPC method is the book's balance point, while whole-server compartments are easy but worth much less (p. 161).
- skip when: The book places this at the cheap end of resilience: it ranks failure domains and blast-radius controls as the lowest-cost measures and recommends them first for smaller organizations (pp. 143, 179). [inferred] A single small service holding one class of data has little to divide.
- story: During a Red Team test, a wireless device plugged into an open port on a datacenter rack was neatly zip-tied by a technician who assumed it belonged there, which is one reason Google does not grant trust based on physical location (p. 165).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 8 "Design for Resilience", p. 160 (also pp. 143, 161–166, 179)
- evidence: "a security breach or traffic overload in one compartment does not jeopardize all of the compartments."

### bsrs.degrade-order
- phase: what-working-means
- ask: When the system is overloaded or partly broken, which features must keep working, and which can be slowed or switched off first? (controlled degradation)
- drives: Feature priorities and costs built into the system: reduced-feature modes, which requests get shed or delayed first, and how clients behave when the back end is unreachable.
- branches:
  - if the order is decided in advance -> the system gives way at chosen points (Gmail's simple HTML mode, Blogger going read-only) instead of breaking wherever it happens to be weakest (pp. 151–152; ch. 10 p. 224).
  - if the client app must reach the back end before showing anything -> users see nothing, not even cached data, and any fix moves at the slow pace of app updates; keep critical failure points on servers you control (p. 154).
  - if each request carries a priority and a cost -> servers can shed or delay the least valuable work first and keep security-critical functions running (p. 156).
  - if the organization is small or not especially risk-averse -> the book puts automated load shedding and throttling after cheaper measures, to be added when scale or risk aversion justifies the automation (p. 180).
- skip when: The automated machinery can wait (p. 180); the ranking itself is cheap. [inferred] A system with only one feature has nothing to rank.
- story: A mobile app built to fetch the freshest content from its back end on launch shows nothing when the user has turned off connectivity, even though cached data is on the device (p. 154).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 8 "Design for Resilience", p. 152 (also pp. 151, 154, 156, 180; ch. 10 p. 224)
- evidence: "It’s better to make the essential and difficult choices in advance rather than when under pressure during an incident."

### bsrs.dependency-down
- phase: integration-failure
- ask: What must be running for the system to start and to serve, including quiet things like DNS and the clock, and what still works while each of those is down?
- drives: The dependency list and startup order, and whether to pay for a redundant or stripped-down copy of critical components.
- branches:
  - if a dependency is needed at startup -> asking the same back end to skip that dependency through a request parameter is not enough, because the system stays one process restart from disaster; also check for cycles where you wait on a system that needs you to be up (ch. 4 p. 48; p. 172).
  - if a failure of the main fleet would hit every user -> run a high-availability copy with fewer dependencies and older, slower-changing code; little operational overhead, but its resources grow with the fleet (p. 170).
  - if even that is not enough -> build a low-dependency alternative that shares no failure domain with the main path and accepts fewer features and users (p. 171).
  - if a backup path is rarely used, or quietly becomes part of normal operation -> it rots, or it gets overloaded in the real outage; have on-call staff use it in their normal work so it stays tested (pp. 173, 177).
- skip when: The book says low-dependency solutions are expensive and rarely used; to decide, estimate how long bringing up the dependencies of business-critical services would take and compare that with the cost (p. 180). Keeping local data copies as a general fallback often costs more than it returns (p. 171).
- story: A burglar's plan includes cutting a home's internet to disable its alarm; a local server that offers the same API (logging events locally, serving emergency numbers) plus a hidden landline keeps the alarm working (p. 171).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 8 "Design for Resilience", p. 171 (also pp. 170, 172–173, 177, 180; ch. 4 p. 48)
- evidence: "a severely degraded service is better than an unavailable one."

### bsrs.fail-open-or-closed
- phase: what-working-means
- ask: When a safety check cannot run, because its service is down or its rules failed to load, should the system let requests through or turn them away? (fail open / fail closed)
- drives: The failure behavior of each check, the minimum security posture that is never traded for uptime, and whether checks rely on locally cached data rather than live lookups.
- branches:
  - if the check protects security (second-factor login, access lists, revoked credentials) -> do not fail open, or a traffic flood alone switches the protection off; a bank may prefer an outage to unauthorized access (pp. 152, 159).
  - if the protection is new and optional for users (the book's example is early opt-in two-factor login) -> letting users in without it during an outage can be acceptable (p. 152).
  - if checks depend on a live central service, such as a certificate validity database -> push revocation lists that servers cache and use until they get better data, instead of timing out and allowing (ch. 9 p. 201).
  - if the controller of a defensive system fails (Google's denial-of-service mitigation) -> "fail static" and keep the last policy; this let the controller be less available than the front ends, which lowered its cost (ch. 10 p. 225).
- skip when: [inferred] The system has no checks whose failure would change who can do what.
- story: If a certificate validity service accepts every signed credential whenever it cannot reach its time service, a simple traffic flood against the time service makes long-revoked credentials valid again for as long as the flood lasts (ch. 9 p. 201).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 8 "Design for Resilience", p. 159 (also p. 152; ch. 9 p. 201; ch. 10 p. 225)
- evidence: "Security-critical operations should not fail open."

### bsrs.shared-enforcement-framework
- phase: first-slice
- ask: Will each part of the system implement its own login checks, permission checks, audit logging and timeouts, or will one shared layer apply them to every request? (application framework, centralized responsibility)
- drives: The choice of service and web framework, and a central, policy-driven authorization layer that denies by default, versus per-endpoint code.
- branches:
  - if each service or endpoint does its own -> a reviewer must read every method to know a rule holds, and sooner or later someone forgets authorization so that any authenticated caller can call (pp. 96, 112).
  - if one framework applies the checks to every request from a central policy, denying unlisted callers -> reviewers read the framework and its configuration only, and a new control such as multi-party approval can reach every endpoint with one library change (pp. 96–97, 112; ch. 5 p. 80).
  - if you design your own policy language -> too simple and decisions leak back into application code; too general and nobody can reason about it (ch. 5 p. 80).
  - if you rely on such a framework -> know its limits: it can rule out classes like cross-site scripting but not bugs in business logic (p. 119).
- skip when: [inferred] A single service with a handful of endpoints, where reading every handler is cheap. The book's cost argument is that the up-front work is spread across all applications built on the framework (p. 97), so it is weakest when there is only one.
- story: A developer exposes a new service, sets up authentication but forgets authorization; it works, but every authenticated client in the company can call it, including, in the book's example, a method that reconfigures all of a datacenter's network switches (p. 112).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 6 "Design for Understandability", p. 112 (also pp. 96–97, 119; ch. 5 p. 80)
- evidence: "providing safe defaults by disallowing all clients that aren’t explicitly permitted."

### bsrs.defer-or-build-in
- phase: scale-and-stakes
- ask: Is the plan to add security and reliability later, "once we have customers", and what would retrofitting them cost at that point? (initial versus sustained velocity)
- drives: What goes into the first release: automated tests, a reliable build-and-deploy pipeline, staged rollouts with rollback, separate rollout of code and configuration (feature flags), and a framework that blocks common vulnerability classes.
- branches:
  - if deferred -> the first demo comes faster, but the book warns the project may well be behind schedule by the third release, and the later changes are invasive, add risk of their own, and may have to be made in a hurry during an incident (pp. 49, 56, 58).
  - if built in from the start -> the investment is modest and keeping it up takes only incremental effort (p. 58).
  - if tests are retrofitted to a mature system -> they can end up locking in the current buggy behavior rather than the intended one (p. 58).
  - if the organization runs many projects -> the cost can be shared, and each project mainly commits to using the central frameworks and workflows (p. 58).
- skip when: The book says these investments pay off for projects of all sizes (p. 58). [inferred] A prototype that will be thrown away rather than grown.
- story: The internet's core protocols were designed for a closed network of trusted institutions, with no way to authenticate a sender; about 50 years later, a substantial share of web traffic still does not use HTTPS (p. 57).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 4 "Design Tradeoffs", p. 58 (also pp. 49, 56–57)
- evidence: "This investment is typically modest when made early in a product’s lifecycle"

### bsrs.restore-from-loss
- phase: data
- ask: If stored data were corrupted or deleted, by a bug, an operator or an attacker, how soon would you notice, and could you restore just the damaged part from a copy you trust?
- drives: Integrity protection on backups and restore tools that check it, data partitioning that allows partial restores, deletion rules, and whether core services can be rebuilt as a second instance. The book's design-document template also asks how long each kind of loss would take to notice (ch. 4 p. 48).
- branches:
  - if backups lack integrity protection, or the restore tool does not verify it -> an insider can alter a backup and then force a restore from it (p. 208).
  - if data can only be restored as a whole -> recovering 0.01% means reading and checking the other 99.99%; pick a chunk size with recovery time in mind, and run routine data migrations through the restore path so it gets exercised (p. 209).
  - if some data must be deletable (legally or on request) -> make sure a restore cannot bring it back; deleting encryption keys instead of data works only if keys are divided to match what must be deletable (p. 209).
  - if a core service (storage, naming, identity) is built as one global instance -> support multiple instances from the first deployment, because recovery may mean building a fresh copy (p. 207).
- skip when: The book notes that for some stateless services, restoring the infrastructure alone is enough (p. 208). [inferred] Systems whose state lives entirely in code and configuration.
- source: Adkins et al., Building Secure and Reliable Systems, ch. 9 "Design for Recovery", p. 208 (also pp. 207, 209; ch. 4 p. 48)
- evidence: "your backups need the same level of integrity protection as your primary storage."

### bsrs.narrow-admin-paths
- phase: boundaries
- ask: How will operators and automation change production: through a general-purpose shell, or through a few narrow commands that each do one thing? (small functional APIs, administrative API)
- drives: The shape of the administrative surface (deploy, push configuration, restart, repair data), and therefore what can be audited and what least privilege can express.
- branches:
  - if automation logs in over SSH as the server's own user -> it can stop servers or read any data, one bug can take down every server at once, and stolen automation credentials amount to every server compromised (p. 75).
  - if each action is a narrow command -> logs can record exactly what was done (for example, the hash of the pushed configuration), permissions can be granted per action, and a second approver knows precisely what they are approving (pp. 68, 75, 82).
  - if the configuration is signed separately from the system that pushes it, and an independent rate limiter issues per-host tokens -> a compromised or buggy pusher can neither install a malicious configuration nor outrun the rollout (pp. 77–78).
  - if the narrow commands are not enough in an emergency -> provide a breakglass path to the broad interface, limited to on-call staff, monitored, tested regularly and reviewed by the team; repeated breakglass use points to a missing narrow command (pp. 68–70, 74).
- skip when: [inferred] Production runs entirely on a managed platform whose admin interface you cannot shape; the question then shrinks to scoping your own credentials on it.
- story: Recording an interactive session is weak protection: an attacker escapes bash history logging by running commands from inside vim, and the session recording fills with screen-control characters (p. 67).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 5 "Design for Least Privilege", p. 65 (also pp. 66–70, 74–78, 82)
- evidence: "avoid open-ended interactive interfaces—instead, design around small functional APIs."

### bsrs.cheapest-overload
- phase: integration-failure
- ask: What is the cheapest thing an outsider, or your own clients retrying, could send that would use up your capacity, and which resource would run out first? (denial of service)
- drives: Layered traffic defenses, which expensive operations to guard, caching and fewer requests per page, client retry rules, and when a human gets paged.
- branches:
  - if expensive operations such as search or large downloads are open to anyone -> they are the attacker's lever; reject bad requests early, put a challenge such as a CAPTCHA in front of them, and rate-limit or deprioritize large responses (pp. 218, 222; ch. 8 p. 153).
  - if you write the clients -> retry with exponential backoff and random jitter; if you do not (for example, authoritative DNS, where retries reach about 30 times normal traffic) -> answer as many requests as you can while throttling upstream (p. 228).
  - if the plan is to absorb attacks by overprovisioning -> the book calls this costly and rarely the cheapest option; shared defenses at the network edge, load balancers, or a commercial mitigation service give an economy of scale that per-service capacity cannot (pp. 219, 221, 228).
  - if an attack is not hurting users -> absorb it without paging anyone; alert only when demand exceeds capacity and the automated defenses have engaged (p. 223).
- skip when: The book says every online service should prepare, including those that do not think of themselves as targets (p. 228). [inferred] Systems with no network exposure, though retry storms from your own clients still apply.
- story: In 2009 a burst of Google searches for German words sharing a prefix looked like a botnet, but came from viewers playing along with a TV game show; Google answered with a design change, word completion as you type (p. 227).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 10 "Mitigating Denial-of-Service Attacks", p. 220 (also pp. 218–219, 221–223, 227–228; ch. 8 p. 153)
- evidence: "compare threats according to the number of machines an attacker would need to control in order to cause user-visible disruption"

### bsrs.emergency-change-speed
- phase: other
- ask: How fast could you push a fix to every running copy today if you had to, and would you use the same tool you use for ordinary releases? (rollout design, rollback policy)
- drives: The release system: built for maximum speed with the rate set as adjustable policy, a separate rate-limiting service, and rules about which old versions may be rolled back to.
- branches:
  - if the emergency path is a separate tool -> it is rarely exercised and likely to fail when needed; make it the regular rollout with the limits raised (pp. 187–188).
  - if the release schedule is built into the tooling (for example, monthly images) -> changing the policy later means intrusive rewrites; keep what changes separate from how fast it changes (pp. 187–189).
  - if any old version may be rolled back to -> a rollback, accidental or by an attacker, can bring back a known vulnerability; if none may, a bad update has no way back; between the two, keep a deny list of bad versions or a minimum acceptable security version (pp. 192–193).
  - if the component updates itself (firmware, a package-manager daemon) -> rollback control is much harder and the full scheme is "a huge undertaking", so add one mechanism at a time; for ordinary application software a deny list in the deployment system is enough (pp. 192–194).
- skip when: The book says these principles apply well below Google's scale (p. 186). [inferred] Software you ship once and never update, though the missing update path is then a risk in itself.
- story: Google built its machine-image tooling around a monthly rollout; as security-patch exceptions piled up, the monthly assumption stopped fitting, and the team rebuilt it around per-package releases with the rollout rate decoupled (pp. 188–189).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 9 "Design for Recovery", p. 187 (also pp. 186, 188–189, 192–194)
- evidence: "We recommend designing your emergency push system to simply be your regular push system turned up to maximum."

### bsrs.responder-access
- phase: integration-failure
- ask: If the login system, the network or the team's chat tool is down, or in an attacker's hands, how do the people fixing it get in and talk to each other? (emergency access)
- drives: Low-dependency credentials and login paths, an emergency communication channel, credential lifetimes, and keeping defensive and response tools off the infrastructure they protect.
- branches:
  - if admin credentials come from single sign-on or an outside identity provider -> an outage there locks out the responders as well; provision offline alternative credentials with equally strong policy, limited to the few people who must act first (pp. 211–212).
  - if credentials are short-lived -> they become a time bomb when an outage outlasts them; lifetimes must exceed expected outages, which is an accepted security cost (p. 211).
  - if emergency tools differ from everyday ones -> responders under stress will not know how to use them; build emergency modes into daily tools and require periodic practice (p. 213).
  - if defense tools, playbooks and team communication run on the production services an attack would hit -> move them to independent infrastructure (ch. 10 p. 225).
- skip when: [inferred] A very small team on a single provider, where waiting for the provider is the only option; the book notes that failures in layers outside your control are not actionable and that you are only as available as the sum of your dependencies (p. 211).
- story: Google's corporate access relies on device trust checks, single sign-on with two-factor login, and multi-party approval; since a failure in any of them could lock out incident responders, Google provisioned offline credentials and alternative login for a restricted few (p. 212).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 9 "Design for Recovery", p. 211 (also pp. 210, 212–213; ch. 10 p. 225)
- evidence: "It’s critical that the organization’s access control services don’t become single points of failure for all remote access."

## Added 2026-11-27 (R-016): ch. 7 "Design for a Changing Landscape" — conclusion and pp. 122–129 read in full (medium- and long-term case studies pp. 130–140 skimmed); ch. 14 "Deploying Code" — conclusion and pp. 307–311, 314, 317, 325, 328–329 read in full (threat table and verifiable-build internals skimmed).

### bsrs.patch-readiness
- phase: operate
- ask: When a vulnerability in a dependency or a new security requirement lands, can the system be patched and rolled out quickly without breaking it, and how fast should each change go?
- drives: Dependency update cadence, rebuild and redeploy frequency, immutable images, change rollout properties, and urgency rules by severity.
- branches:
  - if dependencies lag behind -> a critical fix may need merging with a backlog of changes; keep them current so the patch applies directly (pp. 123–124).
  - if builds are rare -> new releases and their security patches only arrive when you rebuild; rebuild and redeploy often so an emergency rollout is routine (p. 124).
  - if deploying containers -> keep them immutable: patch images in the registry and roll them out like code, use the registry to find which running versions are vulnerable, monitor container age, and allow only recently built images into production (pp. 124–125).
  - if making any change, security included -> keep it small and separate from refactoring, document the how and why, test it, put it behind a flag, qualify it, and stage it with canarying; slow and steady is worth it (pp. 122–123).
  - if deciding how fast -> speed up only when a vulnerability is critical, actively exploited and applicable to you; otherwise go slower, wait out sensitive periods such as a holiday shopping event, and respect embargo and regulatory dates (pp. 127–128).
  - if a zero-day appears -> make sure you're patched for the critical vulnerabilities of recent years first; then find which systems run the affected binary, monitor for exploitation, and verify the patch, remembering that failing to trigger an exploit doesn't prove safety (p. 129).
- skip when: [inferred] Software with no third-party dependencies and no network exposure.
- story: When a vulnerability was found in SSL renegotiation, a limit in Google's front-end layer protected every service behind it at once (p. 127).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 7 "Design for a Changing Landscape", p. 124 (also pp. 122–123, 125, 127–129)
- evidence: "you’ll be ready to roll out a new version when you need to"

### bsrs.front-layer
- phase: security
- ask: Will there be one layer in front of all services that terminates connections, absorbs attacks and overload, and adopts new protocols once for everyone, or does each service face the internet on its own?
- drives: A shared edge or front-end layer, TLS and certificate termination, DDoS and overload protection, separation of data plane and control plane, and network segmentation behind the edge.
- branches:
  - if every service is exposed directly -> each must handle TLS, attacks, overload and protocol changes itself; a shared front layer (Google's GFE) keeps services off the internet and handles these once (pp. 126–127).
  - if a backend is overloaded -> the front layer can drop or absorb connections before load reaches it, so not every inner layer needs its own load protection (p. 127).
  - if adopting a new protocol or fixing a protocol vulnerability -> do it at the front layer (IPv6, TLS, renegotiation limits) even before backends are ready (p. 127).
  - if a data centre fails -> global load balancing at the front layer moves traffic, shortening mitigation (p. 126).
  - if using a service mesh -> separate the data plane (handling requests) from the control plane (policy and configuration) (p. 127).
  - if relying on a network perimeter -> microservices let you segment trust inside it, down to no inherent trust between services; keep shared security functions (cryptography, monitoring) in a few well-owned libraries or services (pp. 125–126).
- skip when: [inferred] A single application behind a managed load balancer or CDN that already provides these functions.
- source: Adkins et al., Building Secure and Reliable Systems, ch. 7 "Design for a Changing Landscape", p. 127 (also pp. 125–126)
- evidence: "not every layer in a microservices architecture needs its own load protection"

### bsrs.deploy-what-was-reviewed
- phase: security
- ask: Is the code and configuration running in production exactly what was reviewed, built and tested, or could a person or a compromised machine deploy something else?
- drives: Mandatory review, automated build and deploy, signature or provenance checks at deploy time, configuration as code, and secret storage.
- branches:
  - if listing supply-chain threats -> include a malicious build script that steals the signing key and a backdoored compiler, then map each threat to a mitigation and note the gaps (p. 307).
  - if code review is optional -> an adversary simply skips it; make it mandatory, since mandatory review is a form of multi-party authorisation (pp. 307–308).
  - if engineers build production binaries on workstations -> wrong versions and unreviewed changes slip in, and a compromised laptop can swap in a malicious binary; script and automate build, test and deploy, review changes to the pipeline itself, and close paths that bypass review (SSH, editing the pipeline directly) (pp. 308–309).
  - if deployment checks only who deployed -> that person can err or be malicious; deployment environments should verify what is being deployed (only images signed by CI, with breakglass use audited) (p. 309).
  - if configuration changes skip review -> treat configuration as code: checked in, reviewed and tested, since pointing a production frontend at a test backend is a security and reliability problem (p. 310).
  - if secrets are needed -> never put them in version control or source; use a secret manager or KMS, give access to services only when needed, and never to humans directly (p. 311).
  - if using third-party code -> apply the same rigour as to your own and patch quickly when vulnerabilities are reported (p. 314).
- skip when: [inferred] A one-person project with no production users.
- source: Adkins et al., Building Secure and Reliable Systems, ch. 14 "Deploying Code", p. 309 (also pp. 307–308, 310–311, 314)
- evidence: "deployment environments should verify what is being deployed"

### bsrs.provenance-policies
- phase: security
- ask: For larger or security-sensitive organisations, can each deployed artifact prove how it was built (from which source, by which builder), and does each environment have one clear policy that checks that proof at a choke point?
- drives: Binary provenance, deployment policies per environment, enforcement choke points, error messages, rollout pace, and a breakglass path.
- branches:
  - if only signing binaries -> you need a key per source repository and must trust the build system's configuration; instead have every build emit provenance (inputs, transformation, builder) signed with one key, and let each environment's policy list what it accepts (pp. 314, 317).
  - if the policy can be bypassed -> enforce it at a choke point all deployments pass through (e.g. the Kubernetes control plane, with worker nodes accepting only its requests) (p. 325).
  - if provenance is stored in a database keyed by artifact hash -> duplicate builds create ambiguity (the empty file had 497,129 records), errors become unhelpful, checks blow the latency budget, and failed asynchronous uploads cause mysterious rejections; carry provenance inline with the artifact (pp. 328–329).
  - if more than one policy could apply -> design so only one does, with any organisation-wide rule as a meta-policy over them (p. 329).
  - if a deployment is rejected -> say exactly what failed and how to fix it; a flexible policy language that can't explain its decisions was abandoned for a limited one (p. 328).
  - if introducing these controls -> do one part of the supply chain at a time, since a bug in the controls can itself cause an outage (p. 328).
  - if there is an emergency -> keep a breakglass path that bypasses policy, logged and audited (pp. 311, 329).
- skip when: The authors note these mitigations may not make sense for small organisations with low insider risk (p. 314).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 14 "Deploying Code", p. 329 (also pp. 311, 314, 317, 325, 328)
- evidence: "Therefore, we strongly recommend making provenance unambiguous."

## Added 2026-11-27 (R-016): ch. 15 "Investigating Systems" — conclusion, pp. 350–354, 357, 359 read in full (debugging technique pp. 334–349 skimmed); ch. 16 "Disaster Planning" — conclusion, pp. 366, 368, 372–373, 377 read in full; ch. 18 "Recovery and Aftermath" — conclusion, pp. 421–426, 429–430, 433 read in full. Ch. 17 (crisis management) is covered by the sre.incident-* cards and was not carded separately.

### bsrs.investigation-logging
- phase: security
- ask: What will be logged so that a problem or a compromise can be investigated months later, and are those logs tamper-resistant, privacy-aware, budgeted for, and secure along with the debugging tools around them?
- drives: Which logs exist, central immutable log storage, retention, privacy controls on logs, the logging budget, emergency credentials, and access to debugging endpoints.
- branches:
  - if designing a new service -> list the data it stores and every path to reach it, and assume any access may later need auditing (p. 351).
  - if logs stay on the machine -> attackers erase their traces once established; write logs to a hardened central log service so they must compromise that too (p. 352).
  - if deciding retention -> a 2018 study put the average time to discover a compromise at about 200 days, and Google's insider investigations have used years of OS logs (p. 353).
  - if logs contain user data -> agree what may be logged with privacy and legal staff, protect logs like other data, pseudonymise where possible, or encrypt with per-day public keys so investigators can read recent slices but not everything (pp. 352–353).
  - if choosing sources -> OS audit logs, host agents, DNS query logs (including sinkholed malicious domains) and proxy logs, kept selectively to control cost (pp. 354, 357).
  - if budgeting -> plan the cost of logging up front; one system held 100 TB of logs that were mostly never used, yet a week of access logs may be too little to investigate an intrusion (p. 357).
  - if the security or auth system itself fails -> keep emergency credentials offline in a safe place, alarmed on use; in one Google outage the auth system failed closed and only emergency credentials let responders fix the network (p. 359).
  - if offering debugging endpoints (user impersonation, raw database access) -> secure them, and don't assume metadata is harmless: access patterns alone can reveal a great deal (p. 359).
  - if a problem looks malicious -> stop debugging and call security specialists; a debugger who deleted strange files alerted an attacker, who then deleted the entire system (p. 350).
- skip when: [inferred] Throwaway prototypes holding no real user data.
- source: Adkins et al., Building Secure and Reliable Systems, ch. 15 "Investigating Systems", p. 357 (also pp. 350–354, 359)
- evidence: "you may not be able to investigate an intrusion at all"

### bsrs.disaster-readiness
- phase: operate
- ask: Before disaster strikes, have you ranked which systems are critical and what is likely to hit them, removed single points of failure in people and tools, and confirmed that backups, logs, alerts and communication channels actually work?
- drives: A risk assessment matrix, response roles and delegates, backup communication channels, playbook storage, and periodic audits of automated systems.
- branches:
  - if starting -> rank systems as mission-essential, mission-important or nonessential, list the resources needed to respond, and score likely scenarios by probability and impact with a standard matrix, which avoids groupthink and reflects local hazards such as typhoons or hurricanes (p. 366).
  - if staffing a response -> include public relations, customer support, legal, privacy and forensics alongside engineers, and run shifts to avoid fatigue (p. 368).
  - if one person must approve emergency fixes or messages -> have them name delegates, across time zones if you are multinational (p. 368).
  - if responders coordinate over the company's email or chat -> an attacker inside those systems can join the response and watch, and an outage of them stalls coordination; plan backup channels (p. 372).
  - if playbooks live on company servers -> keep up-to-date copies somewhere reachable when those servers are down (p. 373).
  - if automation is trusted -> audit it: restore from backups periodically, check event logs are kept, check patches land, test that every alert fires (and still fires if the mail server is down), and check communication tools fail over (p. 377).
- skip when: The book suggests starting small: pick your most important system or data and plan its disasters first (p. 385).
- source: Adkins et al., Building Secure and Reliable Systems, ch. 16 "Disaster Planning", p. 366 (also pp. 368, 372–373, 377, 385)
- evidence: "Conducting a disaster risk analysis is the first step toward determining an organization’s most critical operations"

### bsrs.recover-from-compromise
- phase: security
- ask: When recovering from a security compromise, how will you scope everything affected, avoid tipping off the attacker, avoid restoring the compromise from images or backups, and replace every exposed credential?
- drives: Recovery scope and checklists, timing of ejecting the attacker, out-of-band coordination, clean rebuild infrastructure, quarantine, and credential rotation.
- branches:
  - if starting recovery -> plan first with checklists, informed by the investigation (p. 421).
  - if scoping -> include every system the compromised one fed (a compromised configuration server puts every machine it configured in scope) (p. 422).
  - if the attacker may still be present -> rebuilding only the known systems can tip them off and provoke them to destroy more; responders generally wait for a full picture before ejecting, unless the attacker is actively stealing or destroying (pp. 423–424).
  - if coordinating the response -> attackers may read email, chat, bug trackers and code reviews; coordinate on separate systems (a new messaging system, fresh laptops) (p. 423).
  - if recovery tools may be compromised (a configuration server, a backup-restore tool) -> clean them first, in an isolated network, before rebuilding anything with them (pp. 424–425).
  - if one machine was exploited through a flaw -> check every other machine running the same software, and look for variants of the flaw (p. 425).
  - if restoring from golden images or backups -> they may contain the vulnerable software or the attacker's changes; go back far enough, and quarantine compromised backups for analysis (pp. 426, 433).
  - if a compromised asset must stay online -> isolate it on its own network, mark it unmistakably (labels, a monitored list of MAC addresses), and track it, since forgotten quarantined assets become technical debt (p. 430).
  - if accounts or keys were exposed -> rotate credentials for systems, users, services and applications, including network devices and SaaS accounts (p. 433).
- skip when: [inferred] A single wiped-and-reinstalled machine with no lateral access, such as simple ransomware on one host.
- source: Adkins et al., Building Secure and Reliable Systems, ch. 18 "Recovery and Aftermath", p. 424 (also pp. 421–423, 425–426, 430, 433)
- evidence: "there’s a human on the other side of the attack who is reacting to your incident response"
