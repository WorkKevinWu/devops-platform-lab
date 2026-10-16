# ADR 0004: AWS validation only in the core project

- Status: Accepted

## Decision
The core project may format, validate, lint, and scan AWS Terraform code, but routine work does not apply it or provision AWS resources.

## Reason
The portfolio should demonstrate infrastructure-as-code practices while keeping spending controlled.

## Consequences
Any deployment, including EKS, is optional and separate. Before one, estimate costs against the $10/month limit, define cleanup, and obtain explicit approval. Validation results do not prove deployed infrastructure works or is free.
