# E-024 gold: queries from answers written before the new cards existed

Query = the baseline line named, markdown stripped, text in parentheses and
backticks removed. Gold = cards tied to that point in glean-delta.md (E-021)
or chatgpt-delta.md (E-023); ir.* and gpu.continuous-batching /
gpu.memory-reservation judged on 2026-11-28 before rtest3.py was run.
Points tied to no specific baseline line ("—" in the deltas) are excluded.

G4 e020-glean-baseline.md:27: awsai.derived-data
G5 e020-glean-baseline.md:28: awsai.chunk-and-embed
G8 e020-glean-baseline.md:31: genai.model-gateway, azai.gateway-costs-and-risks, azai.chargeback-and-quota
G9 e020-glean-baseline.md:32: awsai.combined-access
G10 e020-glean-baseline.md:33: applied.hitl-and-risk, azai.agent-permission-boundaries, awsai.guardrail-scope
GQ1 e020-glean-baseline.md:39: applied.api-or-self-host, genai.pii-before-external-api
GN1 e020-glean-baseline.md:44: applied.eval-from-day-one, applied.look-at-the-data, ir.model-relevance-labels
GN2 e020-glean-baseline.md:45: ir.test-collection, ir.which-metric
GN3 e020-glean-baseline.md:46: applied.hallucination-guardrails
C2a chatgpt-baseline.md:6: gpu.capacity-over-the-day
C2b chatgpt-baseline.md:7: gpu.count-tokens-not-requests, gpu.cap-reply-length
C2c chatgpt-baseline.md:8: gpu.overload-admission
C3 chatgpt-baseline.md:12: gpu.two-latency-targets
CN chatgpt-baseline.md:25: gpu.conversation-state-reuse, gpu.prompt-caching, gpu.continuous-batching, gpu.memory-reservation

U1 (user, unscored): is our brain intelligent enough to design something around GPU bottle necks?
U2 (user, unscored): how to design AI Applications that are based on GPU usage and interleaving those concepts
