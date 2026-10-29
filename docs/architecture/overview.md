# System Overview

## Purpose

This project is planned as a local-first delivery and operations workflow for a small FastAPI service. A developer change should be checked, packaged, deployed to a local Kubernetes cluster, and observed. Git is the record of intended changes. The workflow does not need AWS to run.

## Planned application path

Developer changes application or deployment files
        |
        v
CI checks the change
(tests, lint, image build, security checks)
        |
        v
Build a versioned container image
        |
        v
Update reviewed deployment configuration in Git
(configuration points to the image version)
        |
        v
Argo CD reads that configuration and reconciles the local kind cluster
        |
        v
The service runs as a workload in kind
        |
        +------> Prometheus scrapes service metrics
                         |
                         v
                  Grafana dashboards and alerts
```

### What each stage means

1. **Make a change.** A developer edits the service or its deployment configuration and records the change in Git. Git history lets someone review what was intended and when.
2. **Check the change.** CI is intended to run automated checks before a change is accepted: application tests, linting, a container image build, and security checks. A failed check should be fixed before proceeding.
3. **Package the service.** The image contains the application and its runtime dependencies. It should be tagged with a version that can be referenced by deployment configuration, so the running version can be identified and rolled back.
4. **Declare the desired deployment.** Kubernetes configuration is stored in Git and refers to the image version and the service settings. This Git configuration describes the desired state; it is not itself the running service.
5. **Reconcile with kind.** Argo CD watches the selected Git configuration and compares it with the local kind cluster. When they differ, Argo CD applies the declared configuration so the cluster moves toward that desired state. This is the GitOps step.
6. **Run and observe.** The service runs in kind. Prometheus is intended to collect its metrics, and Grafana is intended to display dashboards and alert on conditions that need attention. Observations can lead to another code or configuration change, restarting the cycle.

The flow separates **building** an image from **deploying** it: CI produces and checks the image; the Git-tracked deployment configuration selects the image version; Argo CD applies that desired state to kind. The exact image registry and CI/Git hosting setup are implementation details to decide as the project is built.

## Optional AWS Terraform path

```text
Terraform code for optional AWS infrastructure
        |
        v
Format, validate, lint, and scan locally or in CI
        |
        v
Stop: routine workflow does not run terraform apply
```

Terraform checks can catch problems in infrastructure code, but they do not create resources and do not prove that AWS infrastructure works. Any actual AWS deployment, including EKS, is a separate optional experiment. Before it, the project requires a cost estimate within the stated budget, a cleanup plan, and explicit approval. AWS is not required for the core portfolio workflow.

## Scope and implementation status

This document describes the **planned design**, not a claim that every stage is implemented or has been exercised. The Terraform validation path is implemented: GitHub Actions checks formatting, validates, lints, and scans both the `dev` and `prod` roots without AWS credentials or `terraform apply`; the passing run is recorded in [`docs/evidence/week-03/terraform-ci.md`](../evidence/week-03/terraform-ci.md). The application delivery path—application CI, image publishing, GitOps, kind, Prometheus, and Grafana—remains planned work to build and record with evidence. Update this section as components are implemented and verified.
