# R-048 · What infrastructure books say, from memory

Written 2026-12-04 by Claude from memory, before opening them.

Brikman, Terraform: Up & Running (2nd ed. 2019 or 3rd ed. 2022)
- TF1 Keep Terraform state in a shared remote backend (S3 with DynamoDB locking, Terraform Cloud) with locking and versioning; never commit state to version control, because it contains secrets in plain text.
- TF2 Isolate state per environment (staging, production) and per component, via file layout rather than workspaces, to limit the blast radius of a mistake.
- TF3 Renaming a resource or module makes Terraform destroy and recreate it unless you move the state (terraform state mv, or moved blocks in newer versions); always read the plan.
- TF4 create_before_destroy for zero-downtime deployment, with tricks for auto scaling groups; some changes still cause downtime.
- TF5 Modules with versioned releases; small, composable, testable modules; Terratest for automated tests.
- TF6 Count and for_each have pitfalls (count indexes shift when an item is removed).
- TF7 Secrets: do not put them in code; use a secret store; state files still contain them.

Poulton, Docker Deep Dive (2020)
- DK1 Images are layered and immutable; each instruction adds a layer; files deleted in a later layer still exist in earlier ones.
- DK2 Multi-stage builds keep build tools out of the final image; smaller images.
- DK3 Containers should be stateless and ephemeral; volumes for persistent data.

Ramirez, Load Balancing with HAProxy (2016)
- HA1 Active health checks remove failed servers; inter, rise and fall parameters.
- HA2 Timeouts (connect, client, server) must be set; defaults are unsafe.
- HA3 Sticky sessions via cookies; least connections versus round robin.
