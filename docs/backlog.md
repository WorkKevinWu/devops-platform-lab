# Initial Backlog — Weeks 1–2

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

## Out of the critical path

- EKS and any AWS deployment. Consider these later as separately planned, cost-checked, explicitly approved experiments.
