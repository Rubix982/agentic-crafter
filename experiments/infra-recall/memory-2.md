# R-050 · Kubernetes and CI pipeline security, from memory

Written 2026-12-04 by Claude from memory, before opening the sources.

Burns, Beda & Hightower, Kubernetes: Up and Running (2nd ed., 2019)
- KU1 Liveness probes restart a container that is unhealthy; readiness probes remove a pod from service endpoints until it can serve; they are different and conflating them causes restart loops or traffic to unready pods.
- KU2 Resource requests are what the scheduler guarantees; limits are the maximum; a container over its memory limit is killed (OOMKilled); CPU over the limit is throttled.
- KU3 Pods are ephemeral; use Deployments and ReplicaSets; labels and selectors connect Services to pods.
- KU4 Rolling updates with maxSurge and maxUnavailable; readiness gates the rollout.

GitHub Docs, "Security hardening for GitHub Actions"
- GH1 Pin third-party actions to a full-length commit SHA; tags can be moved.
- GH2 Set GITHUB_TOKEN permissions to the least required.
- GH3 Untrusted input (issue titles, branch names, PR bodies) used in run scripts allows script injection; pass it through an environment variable.
- GH4 pull_request_target and workflow_run can run with secrets on code from forks; avoid checking out untrusted code in them.
- GH5 Use OpenID Connect to get short-lived cloud credentials instead of long-lived secrets.
- GH6 Self-hosted runners should not be used with public repositories.
