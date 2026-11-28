# Multi-tenant SaaS cards (web sources)

Sources, fetched 2026-11-27, saved copies in the skill's sources/ folder:
- doc aws-isolation: AWS whitepaper "SaaS Tenant Isolation Strategies" (published August 2020), https://docs.aws.amazon.com/pdfs/whitepapers/latest/saas-tenant-isolation-strategies/saas-tenant-isolation-strategies.pdf (printed page = pdf page - 5)
- doc aws-fundamentals: AWS whitepaper "SaaS Architecture Fundamentals" (published August 2022), https://docs.aws.amazon.com/pdfs/whitepapers/latest/saas-architecture-fundamentals/saas-architecture-fundamentals.pdf (printed page = pdf page - 4)
- doc azure-tenancy-models, azure-tenant-lifecycle, azure-updates, azure-noisy-neighbor: Azure Architecture Center pages under https://learn.microsoft.com/en-us/azure/architecture/ (guide/multitenant/considerations/tenancy-models, .../tenant-lifecycle, .../updates, antipatterns/noisy-neighbor/noisy-neighbor), updated June 2025. No page numbers; cited by section heading.

### saas.silo-pool-bridge
- phase: boundaries
- ask: For each part of the system (the application servers, each data store, each service), will tenants share it (pool), will each tenant get its own (silo), or will it differ part by part (bridge)?
- drives: Infrastructure cost per tenant; how heavy onboarding is; how far one tenant's failure or load spreads; which regulated customers you can sell to; whether some tenants can buy dedicated resources.
- branches:
  - if some customers are regulated, refuse to share with noisy neighbours, or you need simple per-tenant cost -> silo gives all three and confines a failure to one tenant. The price: idle capacity and lost economies of scale, slower rollout of changes, onboarding that provisions new infrastructure, and monitoring spread across many environments. AWS: 20 siloed tenants may be manageable, a thousand would hurt (aws-isolation pp. 6–7).
  - if cost, agility and one operational view matter most -> pool: capacity follows total load, and everything is deployed and managed once. The price: noisy neighbours, harder per-tenant cost tracking, an outage that hits every tenant, and pushback from compliance-bound customers (aws-isolation pp. 9–10).
  - if the system is split into services or layers -> decide per resource or layer; a shared web tier over per-tenant application and storage tiers is one bridge (aws-isolation pp. 10–12).
  - if a few customers will pay for dedicated resources -> offer silo as a premium or privately priced option, often unpublished to limit takers, and require it to run the same version as the pooled environment, so it is a clone serving one tenant (aws-isolation pp. 12–13).
  - if shared and dedicated deployments are mixed -> the codebase must support both, you need a way to move a tenant from one to the other, and you must know which tenant lives where (Azure, "Vertically partitioned deployments").
- skip when: [inferred] A product with one customer, or an internal tool.
- story: AWS's picture of one SaaS product: a product service shares compute and storage, an order service shares compute but gives each tenant its own storage, and a catalog service is deployed per tenant over shared storage (aws-fundamentals p. 16).
- source: AWS, "SaaS Tenant Isolation Strategies" whitepaper (August 2020), section "Bridge model pros and cons", p. 12 (also pp. 6–13; aws-fundamentals p. 16; Azure "Tenancy models for a multitenant solution") [doc aws-isolation]
- evidence: "you should be thinking about the tradeoffs of silo and pool models for each resource or layer of your architecture"

### saas.isolation-not-auth
- phase: security
- ask: Once a user has logged in and passed role checks, what stops the code from reading or changing another tenant's records, and does that depend on every developer remembering a tenant filter?
- drives: Where tenant context comes from (the login token); a shared isolation mechanism outside feature code (library, request interceptor, database policy); per-store enforcement such as row-level security; isolation tests.
- branches:
  - if isolation rests on login and roles -> it does not exist yet. An authenticated, authorized user can still reach another tenant's data; roles decide which functions a user may use, not whose data (aws-isolation pp. 2, 33; aws-fundamentals p. 30).
  - if each developer adds the tenant filter by hand -> expect one to be missed; move scoping into a shared mechanism outside developers' view, such as libraries that hand out tenant-scoped access or interceptors that inject it before feature code runs (aws-isolation pp. 2, 34–35; compare bsrs.shared-enforcement-framework).
  - if tenants share a PostgreSQL store -> turn on row-level security with a policy matching tenant_id to the current tenant, set per request; every other store needs its own mechanism (aws-isolation p. 31).
  - if the tenant is looked up from the user in a separate step -> bind the tenant into the identity token at login; AWS warns separate user-to-tenant mappings undermine security and become bottlenecks. The same context then drives tenant-aware logs, metrics and metering (aws-fundamentals p. 29).
  - if no off-the-shelf tool covers your isolation need -> build one rather than lower the requirement (aws-isolation p. 2).
  - in every case -> test that one tenant's data cannot leak to another (Azure "Tenancy models", "Test your isolation model").
- skip when: [inferred] Each tenant runs in its own fully separate deployment, where the network or account boundary is the isolation.
- story: AWS treats any cross-tenant access, even inadvertent, as a potentially unrecoverable event for a SaaS business (aws-isolation pp. 1, 37).
- source: AWS, "SaaS Tenant Isolation Strategies" whitepaper (August 2020), section "The isolation mindset", p. 2 (also pp. 31, 33–35, 37; aws-fundamentals pp. 29–30) [doc aws-isolation]
- evidence: "Authentication and authorization are not equal to isolation"

### saas.noisy-neighbour
- phase: operate
- ask: When one tenant, or many tenants peaking together, uses more than its share of a shared resource, what stops everyone else's service from degrading, and can you see which tenant is using what?
- drives: Per-tenant usage telemetry; per-tenant quotas and throttling; limits on expensive operations; rebalancing tenants across deployments; capacity tenants can buy.
- branches:
  - if usage is not recorded per tenant -> you cannot tell a noisy neighbour from general overload; put the tenant ID on telemetry (requests, database cost units), keep a baseline and alert on spikes (Azure, "Actions that service providers can take", "How to detect the problem").
  - if one tenant can start unbounded work (huge queries, exports, bulk imports) -> cap records returned and query time, or make the work asynchronous and run it off-peak (Azure, "Actions that service providers can take").
  - if many small tenants share one usage pattern -> their combined peak can exceed capacity although none is large; spread tenants with complementary patterns across deployments (Azure, "Context and problem").
  - if some tenants need guarantees -> sell reserved or dedicated capacity, or move them to a silo (Azure; see saas.silo-pool-bridge).
  - in every case -> treat it as resource governance (quotas, throttling, priority for time-sensitive work) and tell tenants the limits so their clients handle refusals (Azure, "Considerations"). See also releaseit.protect-critical-callers and sdi.rate-limit-algorithm.
- skip when: [inferred] Every tenant runs on dedicated resources.
- story: The page's simplest case: tenants A and B peak at the same time, A takes all the capacity, and B's requests fail (Azure, "Context and problem").
- source: Azure Architecture Center, "Noisy Neighbor antipattern" (updated June 2025), section "Considerations" (also aws-isolation p. 10) [doc azure-noisy-neighbor]
- evidence: "treat these problems as resource governance problems and to apply usage quotas, throttling, and governance controls"

### saas.control-plane
- phase: boundaries
- ask: Which services run the business of having tenants (onboarding, the tenant record and its state, linking users to tenants, metering and billing, per-tenant metrics, an admin console for your own staff), and are they designed as a plane of their own, apart from the product features?
- drives: A control plane separate from the application plane; onboarding automation; the tenant context every request carries; metering events kept apart from operational metrics.
- branches:
  - if these services are treated as an afterthought -> AWS calls them foundational to every SaaS model, whatever the deployment or isolation scheme (aws-fundamentals p. 12).
  - the control plane itself is not multi-tenant -> it serves all tenants globally and carries no tenant isolation; provisioning per-tenant resources at onboarding sits with the application plane (aws-fundamentals p. 13).
  - onboarding orchestrates the rest -> it creates the tenant, its users, its isolation policies and any per-tenant resources, and should be automated whether it is self-service or run by staff (aws-fundamentals p. 14).
  - if billing data and operational metrics share one pipeline -> separate them: metering events feed bills, metrics feed analysis for operations, product and architecture (aws-fundamentals pp. 32–33).
  - if an installed product is being moved to SaaS -> put these shared services in place first, even while each tenant still runs its own full stack, and modernize the application afterwards (aws-fundamentals pp. 27–28).
- skip when: [inferred] A single-customer system.
- story: AWS's migration table sets engineers' first questions (how do we isolate tenant data, avoid noisy neighbours, scale with tenant load?) against the business's (which segments, which tiers, what pricing?), and argues the second set shapes the answers to the first (aws-fundamentals pp. 25–26).
- source: AWS, "SaaS Architecture Fundamentals" whitepaper (August 2022), section "Control plane vs. application plane", p. 12 (also pp. 13–14, 25–28, 32–33) [doc aws-fundamentals]
- evidence: "This control plane is foundational to any multi-tenant SaaS model."

### saas.one-version-for-all
- phase: operate
- ask: Will every tenant run the same version of the product, and what happens when a large customer asks to delay an update, keep a custom build, or choose its own maintenance window?
- drives: One deployment process for all tenants or many; tenant-by-tenant rollout; limits on opting out; how many versions support must handle; whether per-tenant customization is allowed.
- branches:
  - default -> one version for all tenants, deployed by one shared process; AWS calls this a fundamental distinguishing attribute of SaaS (aws-fundamentals p. 10). Even fully siloed tenants get the same release, which rules out one-off customization (aws-fundamentals p. 17), and premium dedicated environments run the pooled environment's version (aws-isolation p. 13).
  - if tenants control update timing entirely -> they may never update; allow a temporary, not permanent, opt-out with a deadline, and keep the right to push security fixes with little or no notice (Azure "Considerations for updating", "Find a balance").
  - if tenants may trigger their own updates -> Azure warns this is complex to build and needs significant development and testing effort to keep working (Azure, "Find a balance").
  - if updates roll out tenant by tenant -> support must be able to see what each tenant runs, what changed, when, and what it ran before (Azure, "Communicate with your customer support team"); see sre.canary-before-full-rollout.
  - if several versions live in production -> a hotfix may have to be applied to each, and old versions may need their own infrastructure (Azure, "Your requirements").
- skip when: [inferred] Software that each customer installs and runs.
- source: AWS, "SaaS Architecture Fundamentals" whitepaper (August 2022), section "The extreme case", p. 17 (also p. 10; aws-isolation p. 13; Azure "Considerations for updating a multitenant solution") [doc aws-fundamentals]
- evidence: "For this to work, you cannot allow one-off customization for individual tenants."

### saas.tenant-lifecycle
- phase: domain
- ask: What states does a tenant pass through (trial, provisioning, active, plan change, payment problem, suspended, cancelled, offboarded), and is the commercial subscription tracked separately from the technical tenant?
- drives: A tenant state machine; how billing events drive provisioning; retention and deletion after cancellation; trial-to-paid migration; moving tenants between infrastructure.
- branches:
  - if subscription and tenant share one status -> they are updated by different systems at different times; keep both and map them (pending activation and provisioning, payment problem and restricted, suspended and deactivated, retention expired and offboarded), and decide what a failure between commercial activation and provisioning means (Azure "Tenant life cycle", "Coordinate subscription and tenant states", "Onboard new tenants").
  - transitions run as distributed workflows -> make them tolerate duplicate, delayed and out-of-order events, keep an audit trail, and reconcile tenant, entitlement and subscription state periodically (Azure, "Coordinate subscription and tenant states").
  - if a subscription is suspended or cancelled -> do not delete data at once unless contract or law requires it; a deactivated state preserves data for reactivation, export, disputes and the retention period (Azure, same section).
  - when offboarding -> delete workload data when retention ends, but keep the billing, metering, entitlement and audit records needed for financial and legal purposes, and close the tenant's integrations and support access (Azure, "Offboard tenants").
  - if trials are offered -> decide whether they get full security and service levels, shared or separate infrastructure, how trial data becomes paid data, and how to stop abuse (Azure, "Trial tenants").
  - if a tenant must move (an upgrade to a dedicated tier, a region change after an acquisition, rebalancing) -> plan how data moves, how requests are redirected, and whether there is downtime (Azure, "Move tenants between infrastructure").
- skip when: [inferred] A handful of customers managed by hand.
- source: Azure Architecture Center, "Tenant life cycle considerations in multitenant solutions" (updated June 2025), section "Coordinate subscription and tenant states" [doc azure-tenant-lifecycle]
- evidence: "distinguish the state of a customer's subscription from the state of the technical tenant"

### saas.what-is-a-tenant
- phase: domain
- ask: What exactly is one tenant (a customer company, one of its divisions or regions, a family, a single person), and will one customer need several tenants, or tenants need to merge and split?
- drives: The key everything is partitioned by; how users map to tenants; data-residency handling; whether moving data between tenants is supported.
- branches:
  - if customers are businesses -> map tenants to customer organizations, but check whether divisions or countries need separate tenants because their requirements differ, and whether a customer wants separate development and production tenants (Azure "Tenancy models", "Define a tenant").
  - if customers are consumers -> decide whether each person is a tenant or whether groups (families, clubs) share one (Azure, "Define a tenant").
  - if customers can be acquired, merge or divest -> decide who owns the data, and whether you will support merging and splitting tenants' data, identities and resources (Azure "Tenant life cycle", "Merge and split tenants").
  - a tenant is not a user -> one tenant usually has many users (aws-fundamentals p. 14).
- skip when: [inferred] A single-customer system.
- story: Azure's consumer example: in a family photo app, when someone leaves the family, do their photos go with them or stay? It depends on whether the photos belong to the contributor or the family (Azure, "Merge and split tenants").
- source: Azure Architecture Center, "Tenancy models for a multitenant solution" (updated June 2025), section "Define a tenant" [doc azure-tenancy-models]
- evidence: "You might need to map a single customer to multiple tenants if there are different requirements for these subgroups."
