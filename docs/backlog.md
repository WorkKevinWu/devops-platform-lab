# Project Backlog — Weeks 1–5

## Week 1: Define the project

- [x] Confirm the project folder and inspect its starting state.
- [x] Agree on the goal, target role, time budget, local-first approach, and AWS boundary.
- [x] Sketch the planned system flow.
- [x] Record initial architecture decisions.
- [x] Save and push the Week 1 planning docs.

**Week 1 gate:** The brief, architecture sketch, ADRs, backlog, and evidence convention agree. Unknowns remain labeled as unknown; no AWS resources are provisioned.

## Week 2: Build a small local application

- [x] Create a small FastAPI service with /health/live and /health/ready endpoints.
- [x] Add tests for health responses, request IDs, and JSON request logging.
- [x] Add structured request logs.
- [x] Add a basic metrics endpoint.
- [x] Add a pinned-base, non-root Docker image definition and repeatable Make targets for test, lint, build, and run.

**Week 2 gate:** The service runs locally from documented commands; health endpoints behave as defined; tests pass; logs and metrics are available; the image builds and runs as a non-root user. Record actual output as evidence.

## Week 3: Build reusable, validation-only Terraform scaffolding

- [x] Add Terraform and AWS provider version constraints; define formatting conventions and commit the provider lock file.
- [x] Create reusable networking and IAM modules with documented inputs and outputs.
- [x] Add `dev` and `prod` environment roots that call the modules, with required inputs and safe defaults.
- [x] Keep Terraform local-state by default; document its tradeoffs and conditions for considering remote state in ADR 0002.
- [x] Add automated Terraform formatting, validation, lint, and static security checks for both environment roots.
- [x] Ensure routine local and CI workflows do not run `terraform apply`, require AWS credentials, or provision AWS resources.
- [x] Record actual commands and results under `docs/evidence/week-03/`.

**Week 3 gate:** Both environment roots use the shared modules; formatting, validation, lint, and static security checks have recorded results; the lock file is committed; local state and its tradeoffs are documented; no AWS resources were created.

## Week 4: Harden and review Terraform definitions

- [x] Review the existing networking and IAM modules and environment roots; document the minimum required ingress, egress, permissions, and trust boundaries, and remove or narrow anything broader than necessary. See [`docs/evidence/week-04/network-iam-review.md`](evidence/week-04/network-iam-review.md).
- [x] Review public exposure, logging, encryption, and privilege boundaries across the Terraform definitions; record assumptions, findings, and any justified exceptions. See [`docs/evidence/week-04/exposure-logging-encryption-review.md`](evidence/week-04/exposure-logging-encryption-review.md).
- [x] Add Checkov security scanning to the existing local/CI validation workflow, resolve actionable findings, and document exceptions with their rationale. See [`docs/evidence/week-04/checkov-security.md`](evidence/week-04/checkov-security.md).
- [x] Add a Terraform cost-estimation check where supported; record its scope, assumptions, and results, and flag costs that need verification before any optional deployment. Scope, assumptions, Infracost results, and the `us-west-2` Flow Logs usage-price calculation are recorded in [`docs/evidence/week-04/cost-estimate-scope.md`](evidence/week-04/cost-estimate-scope.md) and [`docs/evidence/week-04/cost-estimate-results.md`](evidence/week-04/cost-estimate-results.md). The log-volume scenarios are assumptions; verify actual expected traffic and current prices before any optional deployment.
- [ ] Add policy checks that fail on agreed dangerous defaults, including unrestricted public ingress, unintended public access, missing encryption or required logging, and overly broad IAM permissions.
- [ ] Expand the Terraform state documentation to explain remote-state prerequisites, storage and service cost implications, locking, and backup/recovery; retain local state as the default.
- [ ] Record actual Week 4 commands, scan and policy findings, cost-estimation output (or why unavailable), security review, and state guidance under `docs/evidence/week-04/`.

**Week 4 gate:** Network and IAM boundaries have been reviewed and documented; Checkov and policy checks run in validation with findings addressed or justified; cost estimation is recorded where available; remote-state prerequisites, costs, locking, and recovery are explained while local state remains the default. No AWS resources are provisioned as part of routine Week 4 work.

## Week 5: Deploy the app to local Kubernetes with kind

- [x] Create a local kind cluster and verify its nodes are `Ready`. The existing `desktop` cluster has three ready nodes.
- [x] Make cluster creation repeatable with [`scripts/kind-up.sh`](../scripts/kind-up.sh). It reuses the existing `desktop` cluster (`kind-desktop`) and creates it if missing; set `KIND_CLUSTER_NAME=week5` to use a dedicated Week 5 cluster.
- [x] Add base Kubernetes manifests for the app: a namespace, Deployment, and Service in [`k8s/base/`](../k8s/base/).
- [x] Configure readiness and liveness probes, CPU/memory requests and limits, non-root execution, and a restrictive security context in the Deployment.
- [x] Apply the manifests to kind and confirm the Deployment rollout succeeds.
- [x] Smoke-test `/health/ready`, `/health/live`, and `/metrics` through a port-forward.
- [x] Add a repeatable deploy and cleanup path, including removing the kind cluster when the exercise is complete.
- [ ] Document what kind validates and what still requires validation on a managed Kubernetes service.
- [ ] Record actual Week 5 commands and results under `docs/evidence/week-05/`; do not mark planned results as measured.

**Week 5 gate:** The app deploys to kind with health probes and container safeguards; smoke tests pass; deployment and cleanup are repeatable; evidence records actual observations; and the kind validation boundary is documented. A successful kind run does not prove managed-cloud behavior.

## Out of the critical path

- EKS and any AWS deployment. Consider these later as separately planned, cost-checked, explicitly approved experiments.
