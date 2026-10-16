# System Overview

Developer change
  → CI checks (tests, lint, image and security checks)
  → Container image
  → GitOps configuration (Argo CD)
  → Local kind workload
  → Prometheus metrics
  → Grafana dashboards and actionable alerts

AWS Terraform
  → format, validate, and scan in local/CI checks
  → no routine apply or AWS provisioning

The application and its core runtime are intended to work locally. Git is the source of desired configuration; Argo CD reconciles that configuration with kind. Prometheus collects service signals, while Grafana presents dashboards and alerts.

Terraform describes optional AWS infrastructure. The core workflow checks the code without creating resources. Any future AWS deployment is a separate experiment requiring a cost estimate, cleanup plan, and explicit approval. EKS is optional and outside the critical path.

This is the planned design; it is not evidence that these components have been implemented or run.
