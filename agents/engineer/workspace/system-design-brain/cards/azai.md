# Enterprise AI platform cards from Azure Architecture Center (web sources)

Sources, fetched 2026-11-28, saved in the skill's sources/ folder; cited by page and section; written for Azure (Microsoft Foundry), restated here without product names where the decision is general:
- doc azure-ai-gateway: "Access Foundry Models and other language models through a gateway" (updated 2026-04-30), https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/generative-ai-gateway
- doc azure-ai-gateway-multi: "Use a gateway in front of multiple model deployments or instances" (updated 2026-05-20), https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/generative-ai-gateway-multiple-models
- doc azure-ai-baseline-chat: "Baseline Microsoft Foundry chat reference architecture" (updated 2026-06-17), https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat

### azai.gateway-costs-and-risks
- phase: boundaries
- ask: If a gateway sits in front of the model deployments, is it designed as a critical component (it can take everything down and it sees every prompt and response), and does it earn its cost compared with configuring clients directly?
- drives: Gateway availability and failure-mode analysis; its security hardening and compliance scope; safe deployment of its routing configuration; whether to use a gateway at all.
- branches:
  - availability -> the gateway can become a single point of failure through its platform, its deployments, or a misconfigured route; include it in the workload's failure-mode analysis and safe-deployment practice ("Considerations", "Reliability"; "Operational Excellence").
  - security -> it widens the attack surface, becomes the new entry point once the model endpoints are private, and sees raw prompts and responses, so compliance scope extends to it ("Considerations", "Security").
  - cost -> runtime and operations costs grow with each feature; weigh them against the value, and offset by charging usage back to consumers ("Considerations", "Cost Optimization").
  - if controlling clients' configuration is as easy as routing at the gateway -> the gateway may not be worth it; and separate model instances may give stronger separation of identity, network and billing than routing logic (azure-ai-gateway-multi, "Reasons to avoid a gateway for multiple model deployments").
  - compare genai.model-gateway, which makes the case for one.
- skip when: [inferred] One application, one model deployment.
- source: Azure Architecture Center, "Access Foundry Models and other language models through a gateway" (2026), section "Considerations", "Reliability" (also "Security", "Cost Optimization", "Operational Excellence"; azure-ai-gateway-multi) [doc azure-ai-gateway]
- evidence: "The gateway solution can introduce a single point of failure."

### azai.chargeback-and-quota
- phase: operate
- ask: Who pays for model usage, how is it attributed to teams or customers, and how is shared model quota divided so one client cannot exhaust it?
- drives: Per-client usage attribution; chargeback or showback; quota allocation and throttling per client; reserved vs pay-as-you-go capacity.
- branches:
  - if cost is read from the provider's telemetry alone -> it cannot be attributed to the departments or customers who caused it; chargeback needs per-client attribution, which a gateway can add ("Cost optimization challenges").
  - quota -> clients that hit the provider's limit get throttled directly; make sure legitimate usage has quota and misbehaving clients cannot take more than their share ("Operational excellence challenges"; see saas.noisy-neighbour, bl.quota-experience).
  - reserved capacity -> combine reserved throughput for the steady load with standard capacity to absorb bursts; priority processing lowers latency but adds no quota and does not replace several back ends for availability or tenant isolation (azure-ai-gateway-multi, "Provisioned capacity and priority processing").
  - unused reserved capacity is paid for anyway; track its utilization ("Cost optimization challenges").
- skip when: [inferred] One team, one budget, usage well inside quota.
- source: Azure Architecture Center, "Access Foundry Models and other language models through a gateway" (2026), section "Cost optimization challenges" (also "Operational excellence challenges"; azure-ai-gateway-multi) [doc azure-ai-gateway]
- evidence: "you need to attribute that usage telemetry with various clients across different departments or even customers for multitenant scenarios"

### azai.conversation-ownership
- phase: security
- ask: When a user's request names a conversation (or thread, or session) ID, does the server check that this user owns it before reading or writing it?
- drives: Ownership checks on every conversation request; which identity calls the agent or model service; whether client-supplied IDs are trusted.
- branches:
  - if the agent service authorizes at project level and the application calls it with its own identity -> the service will read or write any conversation whose ID it is given; passing a client-supplied ID straight through lets one user read or inject messages into another user's conversation, a broken object-level authorization flaw ("Conversation isolation").
  - fix -> on every request, verify that the authenticated user owns the referenced conversation before forwarding it ("Conversation isolation"). Compare saas.isolation-not-auth (the same rule at tenant level) and llm.tool-permissions (authorization outside the model).
- skip when: [inferred] Single-user tools, or services that bind conversations to the user's own identity.
- source: Azure Architecture Center, "Baseline Microsoft Foundry chat reference architecture" (2026), section "Conversation isolation" [doc azure-ai-baseline-chat]
- evidence: "Don't trust conversation identifiers from the client."

### azai.chat-state-and-recovery
- phase: data
- ask: Where does conversation history live (in a managed agent service, in your database, or carried by the client), and how is it recovered if it is lost?
- drives: Chat history storage; disaster recovery for sessions and attachments; data retention; session affinity across back ends.
- branches:
  - chat is stateful -> active and paused sessions, uploaded documents and orchestration state all need a recovery plan ("Disaster recovery").
  - if a managed agent service holds the state -> check what it offers; the one in this architecture has no replication, backup or point-in-time restore, so recovery means reconstruction, and an incident can permanently remove agents and conversations ("Disaster recovery"; see bsrs.restore-from-loss).
  - if rules forbid storing conversation content server-side, or you need control over what goes into the context window -> let the client carry the history and generate each response statelessly ("Client-managed chat history").
  - if chat requests pass through a gateway to several back ends -> keep a conversation on the same back end while it is active (session affinity) (azure-ai-gateway-multi, "Chat-based workloads and stateful interactions").
- skip when: [inferred] Single-turn requests with no memory.
- source: Azure Architecture Center, "Baseline Microsoft Foundry chat reference architecture" (2026), section "Disaster recovery" (also "Client-managed chat history"; azure-ai-gateway-multi) [doc azure-ai-baseline-chat]
- evidence: "Chat architectures contain stateful components, so you must plan for DR."

### azai.agents-as-code
- phase: operate
- ask: Are agent definitions (system prompts, tools, connections, model choice, parameters) kept in source control and released through the pipeline, or edited by hand in a portal?
- drives: Where prompts and agent configuration live; how they are tested and released; whether agents are fixed at release or created at runtime.
- branches:
  - treat each agent as an independently deployable unit with a life cycle like a microservice; store its definition in source control, avoid untracked portal edits, and deploy through CI/CD ("Agent versioning and life cycle").
  - if agent behaviour or data sources must vary per user or session -> create agents dynamically at runtime; otherwise prefer agents defined at deployment and changed only by release ("Predefined agent or dynamically created agent").
  - see sre.config-ownership-history and sre.config-safe-change for configuration as code, and applied.pin-models for model versions; this answers thread T-008 (prompts and model settings as configuration).
- skip when: [inferred] A prototype with one developer.
- source: Azure Architecture Center, "Baseline Microsoft Foundry chat reference architecture" (2026), section "Agent versioning and life cycle" (also "Predefined agent or dynamically created agent") [doc azure-ai-baseline-chat]
- evidence: "Always store agent definitions, connections, system prompts, and configuration parameters in source control."

### azai.agent-permission-boundaries
- phase: boundaries
- ask: Will one agent hold every tool and data source, or will separate agents each hold the tools and data for one domain and one permission level?
- drives: How many agents; which tools and data each may reach; where permission boundaries fall.
- branches:
  - default -> a single agent with the tools it needs handles most interactions ("Single-agent or multiagent orchestration"; see llm.simplest-that-works).
  - if requests span domains, or data needs different permission levels (an HR agent with employee data, a customer-service agent with product information only) -> separate agents give permission boundaries at agent level ("Single-agent or multiagent orchestration"; see llm.tool-permissions).
- skip when: [inferred] One domain and one permission level.
- source: Azure Architecture Center, "Baseline Microsoft Foundry chat reference architecture" (2026), section "Single-agent or multiagent orchestration" [doc azure-ai-baseline-chat]
- evidence: "Multiagent architectures support granular security boundaries at the agent level."

### azai.private-model-traffic
- phase: security
- ask: Does model traffic (prompts, retrieved documents, responses) travel only over private network paths with filtered egress, and does each component authenticate with its own identity rather than shared API keys?
- drives: Private endpoints for model and data services; one ingress point; egress filtering; a separate identity per component and region; least-privilege access to individual model deployments; content-filter policy as code.
- branches:
  - network -> one secured entry point for user traffic, filtered ingress and egress, private connections to every platform service, and separate subnets per component group ("Networking").
  - identity -> separate identities per resource and function, and per region; assign an identity only where a component must authenticate ("Identity and access management").
  - if the model platform authorizes at resource or project level, not per model deployment -> least privilege per deployment needs a gateway or separate instances (azure-ai-gateway, "Security challenges").
  - content filtering -> bind a filter policy to every model deployment and keep it in version control with the rest of the infrastructure ("Content safety").
  - compare bsrs.smallest-trusted-core and genai.pii-before-external-api.
- skip when: [inferred] Prototypes with no confidential data.
- source: Azure Architecture Center, "Baseline Microsoft Foundry chat reference architecture" (2026), section "Identity and access management" (also "Networking", "Content safety"; azure-ai-gateway "Security challenges") [doc azure-ai-baseline-chat]
- evidence: "Isolate identities by resource and function."
