# DORA cards (web source)

Source, fetched 2026-11-28, saved in the skill's sources/ folder:
- doc dora-2024: DORA, "Accelerate State of DevOps Report 2024" (v. 2024.3), https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf (printed page = pdf page). Survey of over 39,000 professionals across ten years of reports, plus interviews; estimates are associations from survey data with 89% uncertainty intervals, not controlled experiments. The 2025 report is distributed through a Google Cloud form and was not used.

### dora.ai-adoption-delivery
- phase: working
- ask: As the team adopts AI coding tools, what keeps changes small and testing strong, so that faster code writing does not turn into worse delivery?
- drives: Batch-size and review rules for AI-assisted changes; test coverage expectations; which delivery measures are watched during adoption.
- branches:
  - expect individual and process gains -> a 25% increase in AI adoption went with an estimated 2.1% rise in productivity and 2.6% in flow (p. 32), and 7.5% better documentation quality, 3.4% code quality and 3.1% faster code review (p. 37).
  - expect delivery to suffer unless the basics hold -> the same 25% increase went with an estimated 1.5% drop in delivery throughput and 7.2% in delivery stability (p. 39); the authors read this as AI not improving delivery without small batch sizes and robust testing (p. 40).
  - watch time spent on valuable work -> it fell an estimated 2.6% with more AI adoption, a result the authors call curious (pp. 5, 32).
  - in every case -> treat adoption as an experiment: measure a baseline, change one thing, measure again (p. 7). See accelerate.branch-lifetime, accelerate.who-writes-tests, accelerate.always-deployable.
- skip when: [inferred] The team does not use AI tools to write production code.
- source: DORA, "Accelerate State of DevOps Report 2024", chapter "Exploring the downstream impact of AI", p. 40 (also pp. 5, 7, 32, 37, 39) [doc dora-2024]
- evidence: "improving the development process does not automatically improve software delivery"

### dora.internal-platform
- phase: working
- ask: If an internal developer platform is built, is it run as a product for developers, do teams stay able to work without waiting on the platform team, and are they forced to use it for everything?
- drives: Whether to build a platform; how it is staffed and measured; whether use is mandatory; what it does about testing quality.
- branches:
  - expected gains -> platform users reported 8% higher individual productivity and 10% higher team performance, and delivery and operations performance was 6% higher (p. 49).
  - expected costs -> throughput fell 8% and change stability 14% with a platform, which the authors call surprising (pp. 49, 54).
  - if use of the platform is mandatory for the whole app lifecycle -> throughput was 6% lower still (p. 53).
  - why stability may fall -> bad changes getting through because teams do not use the platform's test capability, or unstable, burnt-out teams building platforms in the first place; the authors offer these as possibilities, not findings (pp. 53–54).
  - success factors -> treat developers as the platform's users, keep developer independence, and run it with a product mindset (p. 49). Compare accelerate.team-tool-choice and microservices.language-count.
- skip when: [inferred] A single team, where a platform team would be a team of one.
- source: DORA, "Accelerate State of DevOps Report 2024", chapter "Platform engineering", p. 49 (also pp. 53–54) [doc dora-2024]
- evidence: "Without a user-centered approach, the platform will be more a hindrance rather than an aid."

### dora.cloud-flexibility
- phase: scale-and-stakes
- ask: If the system is moving to the cloud, will the application be changed to use what the cloud offers (self-service provisioning, elasticity, paying for what is used), or moved as it is?
- drives: Whether to migrate at all; how much of the application is redesigned; the order of migration.
- branches:
  - if the move is lift-and-shift without using cloud flexibility -> DORA's data suggests this may be more harmful than staying in the data center (pp. 6, 75).
  - if the organization will transform how it designs, builds, deploys and runs applications -> successful teams were more likely to use flexible infrastructure (p. 75).
  - start small -> large changes are easier beginning with a few services and an iterative approach (p. 75).
- skip when: [inferred] A greenfield system already designed for the cloud.
- source: DORA, "Accelerate State of DevOps Report 2024", chapter "Leading transformations", p. 75 (also p. 6) [doc dora-2024]
- evidence: "Organizations may be better off staying in the data center if they are not willing to radically transform"
