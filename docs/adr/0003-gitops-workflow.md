# ADR 0003: GitOps as the desired-state workflow

- Status: Accepted

## Decision
Keep deployment configuration in Git and use Argo CD to reconcile the local cluster to reviewed configuration.

## Reason
Git history makes intended changes reviewable and provides a clear source of desired state.

## Consequences
Changes should be reviewed in Git before reconciliation. Rollback and drift recovery procedures must be documented and exercised later.
