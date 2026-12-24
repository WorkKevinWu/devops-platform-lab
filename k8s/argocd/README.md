Local Argo CD Setup & Connection (kind)

A repeatable local GitOps runbook for spinning up the desktop kind cluster, installing Argo CD, loading local container images, and deploying devops-platform.

Quick Reference


Component	Value
kind Cluster Name
	desktop
Kubernetes Context
	kind-desktop
Target Repository
	https://github.com
Target Branch / Path
	feature → k8s/base
Application Namespace
	devops-platform
Local Image & Tag
	devops-platform-api:week5
Argo CD Local UI
	https://localhost:8080
API Health Endpoint
	http://localhost:8000/health/ready


Prerequisites

• Docker daemon running locally
• kind, kubectl, and make installed and available in your PATH
• (Private repo only) A GitHub Fine-Grained Personal Access Token (PAT) with Contents (Read-only) access to WorkKevinWu/devops-platform-lab

Step 1: Create or Verify the kind Cluster

Create the desktop cluster using your custom configuration file (or verify that it is already active):
bash
# Create the cluster (skip if already running)
kind create cluster --name desktop --config k8s/kind-config.yaml

# Verify cluster connectivity and context
kubectl cluster-info --context kind-desktop
Use code with caution.

Step 2: Build & Load the Local Docker Image

Because k8s/base/app.yaml uses devops-platform-api:week5 with imagePullPolicy: IfNotPresent, build the image locally and load it directly into the kind control-plane node before syncing Argo CD:
bash
# Using the Makefile helper:
make kind-load

# Or run manually:
docker build -t devops-platform-api:week5 .
kind load docker-image devops-platform-api:week5 --name desktop
Use code with caution.

Step 3: Install Argo CD

Create the argocd namespace, apply the official stable manifest, and wait for the API server to become ready:
bash
# Create namespace and install Argo CD
kubectl create namespace argocd
kubectl apply -n argocd -f https://githubusercontent.com

# Wait until argocd-server is ready
kubectl wait --for=condition=available --timeout=180s deployment/argocd-server -n argocd
Use code with caution.

Step 4: Access the Argo CD UI & CLI

1. Retrieve the initial admin password:bash
kubectl -n argocd get secret argocd-initial-admin-secret \
  -o jsonpath="{.data.password}" | base64 -d; echo
Use code with caution.
2. Start a local port-forward (keep this terminal open):bash
kubectl port-forward svc/argocd-server -n argocd 8080:443
Use code with caution.
3. Log in via Browser or CLI:
	• UI URL: https://localhost:8080 (accept the self-signed TLS certificate warning)
	• Username: admin
	• Password: Output from Step 4.1
Optional: Log in via Argo CD CLI
bash
argocd login localhost:8080 --username admin --password <INITIAL_PASSWORD> --insecure
Use code with caution.

Step 5: Connect the GitHub Repository (Private Repos Only)

[!NOTE]
If WorkKevinWu/devops-platform-lab is public, skip directly to Step 6.
If the repository is private, declaratively register your repository credentials as a labeled Kubernetes Secret (replace <GITHUB_PAT>):
bash
kubectl create secret generic github-repo-creds \
  -n argocd \
  --from-literal=type=git \
  --from-literal=url=https://github.com \
  --from-literal=username=WorkKevinWu \
  --from-literal=password=<GITHUB_PAT>

kubectl label secret github-repo-creds -n argocd argocd.argoproj.io/secret-type=repository
Use code with caution.

Step 6: Deploy & Verify devops-platform

Apply the Argo CD Application manifest:
bash
kubectl apply -f k8s/argocd/application.yaml
Use code with caution.
[!IMPORTANT]
Because spec.syncPolicy is not set in k8s/argocd/application.yaml, trigger the initial sync manually in the Argo CD UI (Sync → Synchronize) or via CLI (argocd app sync devops-platform).
Verify the Argo CD sync state, running pods, and application readiness probe:
bash
# Check Argo CD Application health and sync status
kubectl get applications -n argocd

# Check deployed resources in the target namespace
kubectl get all -n devops-platform

# Forward port 8000 and test the health endpoint
kubectl port-forward svc/devops-platform-api -n devops-platform 8000:8000
curl http://localhost:8000/health/ready
Use code with caution.

Troubleshooting Local Image & Sync Issues


ErrImagePull or ImagePullBackOff after syncing

• Cause: Argo CD synced k8s/base/app.yaml before devops-platform-api:week5 was loaded into the desktop kind node, or the local tag does not match the manifest.
• Fix:
	1. Confirm image: devops-platform-api:week5 and imagePullPolicy: IfNotPresent are set in k8s/base/app.yaml (never use :latest, which defaults to imagePullPolicy: Always).
	2. Run make kind-load and verify the image exists inside the node:bash
docker exec -it desktop-control-plane crictl images | grep devops-platform-api
Use code with caution.

Code changes don't appear after rebuilding with the same tag (week5)

• Cause: If you rebuild devops-platform-api:week5 locally without changing the tag in Git, Argo CD still sees the manifest as Synced and will not recreate the running pod.
• Fix: Run make kind-deploy (or kubectl rollout restart deployment/devops-platform-api -n devops-platform) after loading the updated image so Kubernetes pulls the newly loaded image into a fresh pod.

Cleanup

To remove the application and uninstall Argo CD while keeping the desktop kind cluster intact:
bash
kubectl delete -f k8s/argocd/application.yaml
kubectl delete namespace argocd
Use code with caution.