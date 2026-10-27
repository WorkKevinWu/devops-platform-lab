# Project Backlog — Weeks 1–3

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

- [ ] Add Terraform and AWS provider version constraints; define formatting conventions and commit the provider lock file.
- [ ] Create reusable networking and IAM modules with documented inputs and outputs.
- [ ] Add `dev` and `prod` environment roots that call the modules, with required inputs and safe defaults.
- [ ] Keep Terraform local-state by default; document its tradeoffs and conditions for considering remote state in ADR 0002.
- [ ] Add automated Terraform formatting, validation, lint, and static security checks for both environment roots.
- [ ] Ensure routine local and CI workflows do not run `terraform apply`, require AWS credentials, or provision AWS resources.
- [ ] Record actual commands and results under `docs/evidence/week-03/`.

**Week 3 gate:** Both environment roots use the shared modules; formatting, validation, lint, and static security checks have recorded results; the lock file is committed; local state and its tradeoffs are documented; no AWS resources were created.

## Out of the critical path

- EKS and any AWS deployment. Consider these later as separately planned, cost-checked, explicitly approved experiments.
