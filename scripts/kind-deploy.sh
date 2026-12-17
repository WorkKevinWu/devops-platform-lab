#!/usr/bin/env bash
set -euo pipefail

CLUSTER_NAME="desktop"
CONTEXT="kind-${CLUSTER_NAME}"
IMAGE="devops-platform-api:week5"

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"

if ! kind get clusters | grep -qx "$CLUSTER_NAME"; then
  echo "Cluster '$CLUSTER_NAME' does not exist. Run ./scripts/kind-up.sh first."
  exit 1
fi

docker build \
  -f "$ROOT_DIR/app/Dockerfile" \
  -t "$IMAGE" \
  "$ROOT_DIR/app"

kind load docker-image "$IMAGE" --name "$CLUSTER_NAME"

kubectl --context "$CONTEXT" apply -f "$ROOT_DIR/k8s/base/namespace.yaml"
kubectl --context "$CONTEXT" apply -f "$ROOT_DIR/k8s/base/app.yaml"

kubectl --context "$CONTEXT" rollout status \
  deployment/devops-platform-api \
  -n devops-platform \
  --timeout=120s
