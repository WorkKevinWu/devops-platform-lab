# ADR 0002: Terraform state defaults to local

- Status: Accepted

## Decision
Use local Terraform state by default. Treat remote state as an optional, separately documented decision.

## Reason
The core project should not require cloud storage or backend setup.

## Consequences
Local state is suitable for this individual learning workflow but needs careful handling and backup. Revisit remote state if collaboration or another concrete need arises, including its cost, access, locking, and recovery requirements.
