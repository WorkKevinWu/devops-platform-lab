# ADR 0001: Local-first platform with kind

- Status: Accepted

## Decision
Use local development as the default and kind as the core Kubernetes runtime.

## Reason
The core project should be usable without AWS resources or ongoing cloud charges.

## Consequences
The main workflow can be practiced locally. Differences between kind and managed Kubernetes must be documented; local success does not prove AWS behavior.
