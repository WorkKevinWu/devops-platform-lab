#!/usr/bin/env bash
set -euo pipefail

CLUSTER_NAME="${KIND_CLUSTER_NAME:-desktop}"
CONTEXT="kind-${CLUSTER_NAME}"

if kind get clusters | grep -qx "$CLUSTER_NAME"; then
  echo "Reusing kind cluster: $CLUSTER_NAME"
else
  echo "Creating kind cluster: $CLUSTER_NAME"
  kind create cluster --name "$CLUSTER_NAME" --wait 60s
fi

kubectl cluster-info --context "$CONTEXT"
kubectl get nodes --context "$CONTEXT"
