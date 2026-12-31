# Wisecow – AccuKnox DevOps Assessment


## Assessment Overview

This repository contains both completed problem statements
for the AccuKnox DevOps Trainee Practical Assessment.

| Problem Statement | Implementation | Status |
|---|---|---|
| Problem 1 | Wisecow Containerization, Kubernetes, CI/CD and TLS | Completed |
| Problem 2 | System Health Monitoring and Application Health Checker | Completed |

### Problem Statement 1 — Wisecow Application

- Docker containerization
- Kubernetes deployment using KIND
- GitHub Actions CI/CD pipeline
- GitHub Container Registry (GHCR)
- Continuous deployment validated using a self-hosted runner
- Traefik Ingress and TLS implementation

Detailed implementation is documented below.

### Problem Statement 2 — Scripting and Automation

- Python-based System Health Monitoring Script
- Python-based Application Health Checker
- Configurable thresholds and alerts
- HTTP status code evaluation
- Docker-based Linux testing
- Persistent logging and error handling
- Functional testing with screenshots

[View Problem Statement 2 — Complete Documentation](./problem-2-scripting/README.md)

---


## 1. Project Overview

This project demonstrates the containerization, Kubernetes deployment,
automated CI/CD pipeline, and secure HTTPS exposure of the Wisecow
application as part of the AccuKnox DevOps Trainee Practical Assessment.

Wisecow is a lightweight web application that generates random fortune
messages and displays them using ASCII cow illustrations.

The application is containerized using Docker, deployed on a local
KIND Kubernetes cluster, exposed through Traefik Ingress with TLS,
and integrated with GitHub Actions for automated Continuous Integration
and Continuous Deployment.

Docker images are published to GitHub Container Registry (GHCR).
A Windows self-hosted GitHub Actions runner was used to automatically
deploy updated application images to the local Kubernetes cluster.

Both Continuous Deployment and TLS challenge goals were successfully
demonstrated.

---

## 2. Assessment Requirements

| Requirement | Status |
|---|---|
| Dockerfile creation | Completed |
| Application containerization | Completed |
| Kubernetes deployment manifests | Completed |
| Kubernetes Service configuration | Completed |
| Automated GitHub Actions pipeline | Completed |
| Docker image publishing to GHCR | Completed |
| Continuous Deployment (Challenge Goal) | Completed and demonstrated |
| Secure TLS communication (Challenge Goal) | Completed |
| Private repository during implementation | Completed |
| Architecture documentation | Completed |
| Implementation screenshots | Completed |
| Public repository submission | Pending final security review |

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Docker | Application containerization |
| Ubuntu 24.04 | Container base image |
| Kubernetes | Container orchestration |
| KIND | Local Kubernetes cluster |
| kubectl | Kubernetes resource management |
| Helm | Traefik installation |
| Traefik | Ingress controller and TLS termination |
| OpenSSL | TLS certificate generation |
| GitHub Actions | Continuous Integration and Deployment |
| GHCR | Docker image registry |
| Self-hosted Runner | Automated local Kubernetes deployment |
| PowerShell | Windows deployment automation |
| Bash | Application execution and verification |
| Git | Version control |
| GitHub | Source code management |
| curl | Application and HTTPS testing |
| containerd | Container runtime and image management |

---

## 4. System Architecture

### 4.1 Kubernetes Architecture

```mermaid
flowchart TD
    A[User Browser] -->|HTTPS Port 443| B[Local Port Forwarding]
    B --> C[Traefik Ingress Controller]
    D[Kubernetes TLS Secret] --> C
    C --> E[Wisecow Ingress]
    E --> F[Wisecow ClusterIP Service]
    F --> G[Wisecow Pod 1]
    F --> H[Wisecow Pod 2]
    I[Wisecow Deployment] --> G
    I --> H
```

The application is deployed with two replicas inside the KIND
Kubernetes cluster.

The Kubernetes Service distributes application traffic between
the available Wisecow pods.

Traefik acts as the Ingress controller and handles HTTPS
communication using a Kubernetes TLS Secret.

TLS termination occurs at Traefik, while backend communication
between Traefik and the application uses HTTP.

### 4.2 CI/CD Pipeline Architecture

```mermaid
flowchart TD
    A[Developer Push to Main Branch] --> B[GitHub Repository]
    B --> C[GitHub Actions Workflow]
    C --> D[GitHub Hosted Ubuntu Runner]
    D --> E[Build Docker Image]
    E --> F[Start Test Container]
    F --> G[Application Smoke Test]
    G --> H{Test Successful?}
    H -->|No| I[Pipeline Failure]
    H -->|Yes| J[Publish Image to GHCR]
    J --> K[Windows Self Hosted Runner]
    K --> L[Pull Commit Specific Image]
    L --> M[Export Linux AMD64 Image Archive]
    M --> N[Load Image into KIND]
    N --> O[Update Kubernetes Deployment]
    O --> P[Verify Rolling Update]
    P --> Q[Updated Wisecow Application]
```

The CI job executes on a GitHub-hosted Ubuntu runner.

The CD job executes on a Windows self-hosted runner that has
access to Docker Desktop and the local KIND Kubernetes cluster.

The deployment job runs only after successful completion
of the CI job and is restricted to private repository runs
on the main branch.

### 4.3 HTTPS Request Flow

```mermaid
flowchart LR
    A[Client] -->|HTTPS| B[Traefik]
    C[TLS Certificate and Key] --> B
    B -->|HTTP| D[Wisecow Service]
    D --> E[Wisecow Pods]
```

---

## 5. Project Directory Structure

```text
AccuKnox-DevOps-Assessment/
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- k8s/
|   |-- deployment.yaml
|   |-- service.yaml
|   |-- ingress.yaml
|
|-- screenshots/
|   |-- 01-docker-image-build.png
|   |-- 02-docker-container-running.png
|   |-- 03-local-application.png
|   |-- 04-kind-cluster-ready.png
|   |-- 05-kubernetes-deployment.png
|   |-- 06-kubernetes-service.png
|   |-- 07-service-stability-test.png
|   |-- 08-kubernetes-final-resources.png
|   |-- 09-traefik-installation.png
|   |-- 10-tls-certificate-generation.png
|   |-- 11-hostname-verification.png
|   |-- 12-https-application.png
|   |-- 13-tls-verification.png
|   |-- 14-private-repository.png
|   |-- 15-git-remote-configuration.png
|   |-- 16-github-actions-success.png
|   |-- 17-ci-smoke-test.png
|   |-- 18-ghcr-package.png
|   |-- 19-self-hosted-runner.png
|   |-- 20-cicd-pipeline-success.png
|   |-- 21-cd-deployment-success.png
|   |-- 22-kubernetes-rollout-verification.png
|   |-- 23-post-deployment-https.png
|   |-- 24-http-status-verification.png
|
|-- .dockerignore
|-- .gitignore
|-- Dockerfile
|-- LICENSE
|-- README.md
|-- wisecow.sh
```

TLS credentials are generated locally and are intentionally
excluded from version control.

---

## 6. Prerequisites

The following tools are required to reproduce the implementation:

- Git
- Docker Desktop or Docker Engine
- KIND
- kubectl
- Helm
- OpenSSL
- curl
- GitHub account
- PowerShell for Windows self-hosted runner configuration

Verify the installed tools:

```bash
git --version
docker version
kind version
kubectl version --client
helm version
openssl version
curl --version
```

Docker must be running before creating the KIND cluster.

Use a kubectl version compatible with the Kubernetes server version.
The recommended kubectl version skew is within one minor version
of the Kubernetes API server.

---

## 7. Clone the Repository

```bash
git clone https://github.com/Aditya-Cyb/AccuKnox-DevOps-Assessment.git
```

```bash
cd AccuKnox-DevOps-Assessment
```

Verify the repository contents:

```bash
ls -la
```

If the repository is private, appropriate GitHub access
is required to clone it.

---

## 8. Docker Containerization

The Wisecow application is packaged into a Docker image
using the Dockerfile available in the repository.

The container includes the application script and its
required runtime dependencies.

The application listens on container port 4499.

### 8.1 Build the Docker Image

```bash
docker build -t wisecow:v1 .
```

### 8.2 Verify the Docker Image

```bash
docker images
```

Inspect the image:

```bash
docker image inspect wisecow:v1
```

### 8.3 Run the Application Container

```bash
docker run -d \
  --name wisecow-container \
  -p 4499:4499 \
  wisecow:v1
```

### 8.4 Verify the Running Container

```bash
docker ps
```

View application logs:

```bash
docker logs wisecow-container
```

### 8.5 Access the Application

Open the following address in a browser:

```text
http://localhost:4499
```

Alternatively, test the application using curl:

```bash
curl --http1.0 http://localhost:4499/
```

The application displays a randomly generated fortune
message using an ASCII cow illustration.

### 8.6 Stop and Remove the Test Container

```bash
docker stop wisecow-container
```

```bash
docker rm wisecow-container
```

The Docker image remains available locally for
Kubernetes deployment.

---

## 9. Kubernetes Deployment Using KIND

KIND (Kubernetes in Docker) is used to create a local
Kubernetes cluster.

KIND runs Kubernetes nodes as Docker containers and
provides a lightweight local testing environment.

### 9.1 Create the KIND Cluster

```bash
kind create cluster --name wisecow-cluster
```

### 9.2 Verify the Cluster

```bash
kind get clusters
```

```bash
kubectl config current-context
```

Expected context:

```text
kind-wisecow-cluster
```

Verify the Kubernetes node:

```bash
kubectl get nodes
```

The Kubernetes control-plane node should be in Ready state.

### 9.3 Load the Docker Image into KIND

```bash
kind load docker-image wisecow:v1 \
  --name wisecow-cluster
```

This imports the locally built Docker image into the
container runtime of the KIND Kubernetes node.

### 9.4 Deploy the Application

Apply the Kubernetes Deployment manifest:

```bash
kubectl apply -f k8s/deployment.yaml
```

Apply the Kubernetes Service manifest:

```bash
kubectl apply -f k8s/service.yaml
```

### 9.5 Verify the Deployment

```bash
kubectl get deployments
```

```bash
kubectl get pods -o wide
```

```bash
kubectl get services
```

```bash
kubectl get all -l app=wisecow
```

Verify deployment rollout:

```bash
kubectl rollout status deployment/wisecow-deployment
```

### 9.6 Verify Service Endpoints

```bash
kubectl get endpoints wisecow-service
```

Alternatively:

```bash
kubectl get endpointslices \
  -l kubernetes.io/service-name=wisecow-service
```

The Service should have endpoints corresponding to
the available application pods.

### 9.7 Deployment Configuration

The Kubernetes Deployment is configured with:

| Parameter | Value |
|---|---|
| Deployment name | wisecow-deployment |
| Application label | app=wisecow |
| Container name | wisecow |
| Initial image | wisecow:v1 |
| Replicas | 2 |
| Container port | 4499 |
| Image pull policy | IfNotPresent |
| CPU request | 50m |
| Memory request | 64Mi |
| CPU limit | 200m |
| Memory limit | 128Mi |

Deployment manifest:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: wisecow-deployment
  labels:
    app: wisecow

spec:
  replicas: 2

  selector:
    matchLabels:
      app: wisecow

  template:
    metadata:
      labels:
        app: wisecow

    spec:
      containers:
        - name: wisecow
          image: wisecow:v1
          imagePullPolicy: IfNotPresent

          ports:
            - containerPort: 4499

          resources:
            requests:
              cpu: "50m"
              memory: "64Mi"
            limits:
              cpu: "200m"
              memory: "128Mi"
```

The initial manifest uses a locally available Docker image.

During Continuous Deployment, the running Deployment is
updated to use a commit-specific GHCR image.

### 9.8 Service Configuration

| Parameter | Value |
|---|---|
| Service name | wisecow-service |
| Service type | ClusterIP |
| Service port | 80 |
| Target port | 4499 |
| Application selector | app=wisecow |

The ClusterIP Service provides a stable internal endpoint
for accessing the Wisecow application.

---

## 10. Kubernetes Service Testing

### 10.1 Port Forward the Application Service

```bash
kubectl port-forward svc/wisecow-service 8080:80
```

Keep the port-forwarding terminal running.

Open the application:

```text
http://localhost:8080
```

### 10.2 Test the Service Using curl

```bash
curl --http1.0 http://localhost:8080/
```

Verify the HTTP response status:

```bash
curl --http1.0 -sS \
  -o /dev/null \
  -w "HTTP Status: %{http_code}\n" \
  http://localhost:8080/
```

Expected response:

```text
HTTP Status: 200
```

### 10.3 Service Stability Testing

Perform multiple sequential application requests:

```bash
for i in {1..10}; do
  echo "Request $i"

  curl --http1.0 -sS \
    --max-time 15 \
    -o /dev/null \
    -w "HTTP Status: %{http_code}\n" \
    http://localhost:8080/

  sleep 2
done
```

This test checks repeated application accessibility
through the Kubernetes Service.

The application was verified using sequential requests.

This test is a functional stability check and is not
a production-grade load or performance benchmark.

---

## 11. Traefik Ingress Controller

Traefik is used as the Kubernetes Ingress controller
to route incoming application traffic and provide
TLS termination.

### 11.1 Add the Traefik Helm Repository

```bash
helm repo add traefik https://traefik.github.io/charts
```

```bash
helm repo update
```

### 11.2 Install Traefik

```bash
helm upgrade --install traefik traefik/traefik \
  --namespace traefik \
  --create-namespace \
  --set service.type=ClusterIP
```

The Helm command installs Traefik using the ClusterIP
Service type.

### 11.3 Verify Traefik Installation

```bash
kubectl get pods -n traefik
```

```bash
kubectl get svc -n traefik
```

```bash
kubectl get ingressclass
```

```bash
helm list -n traefik
```

The Traefik pod should be Running.

The Traefik Service exposes HTTP and HTTPS ports
inside the Kubernetes cluster.

---

## 12. TLS Configuration – Challenge Goal

The TLS challenge goal was implemented using
Traefik Ingress and a locally generated self-signed
TLS certificate.

The configured application hostname is:

```text
wisecow.local
```

### 12.1 Create a Local TLS Directory

```bash
mkdir -p tls
```

### 12.2 Generate the TLS Certificate and Private Key

```bash
openssl req -x509 \
  -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout tls/tls.key \
  -out tls/tls.crt \
  -subj "/CN=wisecow.local" \
  -addext "subjectAltName=DNS:wisecow.local"
```

This generates:

```text
tls/tls.crt
tls/tls.key
```

The certificate is intended for local development
and assessment demonstration.

The private key must not be committed to GitHub.

### 12.3 Verify the TLS Certificate

```bash
openssl x509 \
  -in tls/tls.crt \
  -noout \
  -subject \
  -issuer \
  -dates
```

Verify the Subject Alternative Name:

```bash
openssl x509 \
  -in tls/tls.crt \
  -noout \
  -ext subjectAltName
```

### 12.4 Create the Kubernetes TLS Secret

```bash
kubectl create secret tls wisecow-tls \
  --cert=tls/tls.crt \
  --key=tls/tls.key
```

Verify the Secret:

```bash
kubectl get secret wisecow-tls
```

Expected Secret type:

```text
kubernetes.io/tls
```

### 12.5 Apply the Ingress Manifest

```bash
kubectl apply -f k8s/ingress.yaml
```

Verify the Ingress resource:

```bash
kubectl get ingress
```

```bash
kubectl describe ingress wisecow-ingress
```

Ingress configuration:

| Parameter | Value |
|---|---|
| Ingress name | wisecow-ingress |
| Ingress class | traefik |
| Hostname | wisecow.local |
| TLS Secret | wisecow-tls |
| Backend Service | wisecow-service |
| Backend Service port | 80 |

### 12.6 Configure Local Hostname Resolution

On Windows, open the following file using
administrator privileges:

```text
C:\Windows\System32\drivers\etc\hosts
```

Add the following entry:

```text
127.0.0.1 wisecow.local
```

Save the file.

Verify hostname resolution:

```bash
ping -n 1 wisecow.local
```

The hostname should resolve to 127.0.0.1.

### 12.7 Expose the HTTPS Endpoint

The Traefik Service uses the ClusterIP service type.

Port forwarding is required to access the HTTPS endpoint
from the local Windows host.

```bash
kubectl port-forward -n traefik svc/traefik 443:443
```

Keep this terminal running.

Open the application:

```text
https://wisecow.local/
```

A browser certificate warning may appear because the
certificate is self-signed and is not trusted by the
default browser certificate store.

### 12.8 Verify HTTPS with Certificate Validation

```bash
curl --cacert tls/tls.crt \
  --http1.0 \
  --max-time 30 \
  https://wisecow.local/
```

Verify the HTTP status:

```bash
curl --cacert tls/tls.crt \
  --http1.0 \
  -sS \
  -o /dev/null \
  -w "HTTP Status: %{http_code}\n" \
  https://wisecow.local/
```

Expected response:

```text
HTTP Status: 200
```

Using the locally generated certificate as a trusted CA
allows curl to validate the certificate without using
the insecure option.

---

## 13. GitHub Actions CI/CD Pipeline

GitHub Actions is used to automate application building,
testing, Docker image publishing, and Kubernetes deployment.

The workflow configuration is available at:

```text
.github/workflows/ci.yml
```

Workflow name:

```text
Wisecow CI/CD Pipeline
```

### 13.1 Workflow Triggers

The workflow is triggered by:

- Push events on the main branch.
- Pull requests targeting the main branch.
- Manual workflow dispatch.

Docker image publishing is restricted to non-pull-request
events on the main branch.

Continuous Deployment is additionally restricted to
private repository runs.

### 13.2 Pipeline Jobs

| Job | Runner | Purpose |
|---|---|---|
| build-test-publish | ubuntu-latest | Build, test and publish Docker image |
| deploy-to-kubernetes | Windows self-hosted | Deploy updated image to KIND |

The deployment job depends on the successful completion
of the build-test-publish job.

### 13.3 Continuous Integration Stages

```mermaid
flowchart LR
    A[Checkout] --> B[Docker Build]
    B --> C[Start Container]
    C --> D[Smoke Test]
    D --> E[Container Cleanup]
    E --> F[GHCR Login]
    F --> G[Image Publishing]
```

The CI job performs the following operations:

1. Checkout the application source code.
2. Configure Docker Buildx.
3. Generate the GHCR image name.
4. Build the application Docker image.
5. Start a temporary test container.
6. Perform application smoke testing.
7. Display container logs.
8. Remove the temporary test container.
9. Authenticate with GitHub Container Registry.
10. Tag and publish the Docker image.

### 13.4 Application Smoke Test

The application is tested inside a temporary Docker container.

```bash
curl --fail --silent --show-error \
  --http1.0 \
  --retry 5 \
  --retry-all-errors \
  --retry-delay 2 \
  --max-time 15 \
  http://localhost:4499/ \
  -o response.html
```

The response is checked for the expected HTML content:

```bash
grep -q '<pre>' response.html
```

The CI job fails if the smoke test does not complete
successfully.

### 13.5 GitHub Actions Components

| Action | Purpose |
|---|---|
| actions/checkout@v6 | Checkout repository source code |
| docker/setup-buildx-action@v4 | Configure Docker Buildx |
| docker/login-action@v4 | Authenticate with GHCR |

### 13.6 Workflow Permissions

The CI job uses:

```yaml
permissions:
  contents: read
  packages: write
```

The CD job uses:

```yaml
permissions:
  contents: read
  packages: read
```

Separate job-level permissions follow the principle
of least privilege.

---

## 14. GitHub Container Registry

GitHub Container Registry is used to store and distribute
the Docker images generated by the CI pipeline.

Registry:

```text
ghcr.io
```

Application image:

```text
ghcr.io/aditya-cyb/accuknox-devops-assessment
```

### 14.1 Docker Image Tags

The CI pipeline publishes images using two tags:

```text
latest
<full-commit-sha>
```

Example:

```text
ghcr.io/aditya-cyb/accuknox-devops-assessment:latest
```

Commit-specific tags associate the published image with
the corresponding Git commit.

The CD job uses the commit-specific tag rather than
the latest tag.

### 14.2 Registry Authentication

GitHub Actions authenticates with GHCR using the
automatically generated GITHUB_TOKEN.

```yaml
- name: Login to GitHub Container Registry
  uses: docker/login-action@v4
  with:
    registry: ghcr.io
    username: ${{ github.actor }}
    password: ${{ secrets.GITHUB_TOKEN }}
```

No manually generated personal access token is required
for the configured GitHub Actions workflow.

The package must allow the repository's workflow
to access the published container images.

### 14.3 Pull the Published Image

For a public package:

```bash
docker pull \
  ghcr.io/aditya-cyb/accuknox-devops-assessment:latest
```

For a private package, appropriate registry authentication
and package read permissions are required.

### 14.4 Verify the Published Image

```bash
docker images
```

Inspect the image architecture:

```bash
docker image inspect \
  ghcr.io/aditya-cyb/accuknox-devops-assessment:latest \
  --format '{{.Os}}/{{.Architecture}}'
```

The deployment environment uses Linux AMD64 images.

---

## 15. Continuous Deployment – Challenge Goal

Continuous Deployment was successfully implemented
using GitHub Actions and a Windows self-hosted runner.

The runner connects the GitHub Actions workflow to
the local Docker Desktop and KIND Kubernetes environment.

After successful image building, testing, and publishing,
the CD job automatically deploys the updated image
to the Kubernetes cluster.

### 15.1 Continuous Deployment Architecture

```mermaid
flowchart TD
    A[Successful CI Job] --> B[GHCR Commit Specific Image]
    B --> C[Windows Self Hosted Runner]
    C --> D[Verify Docker and Kubernetes]
    D --> E[Authenticate with GHCR]
    E --> F[Pull Linux AMD64 Image]
    F --> G[Export Docker Image Archive]
    G --> H[Import Image into KIND]
    H --> I[Verify Image in Kubernetes Node]
    I --> J[Update Deployment Image]
    J --> K[Verify Rolling Update]
    K --> L[Display Kubernetes Resources]
    L --> M[Remove Temporary Archive]
    M --> N[Deployment Successful]
```

### 15.2 Self-Hosted Runner Configuration

| Parameter | Value |
|---|---|
| Runner name | wisecow-cd-runner |
| Operating system | Windows |
| Architecture | X64 |
| Runner type | Self-hosted |
| Custom label | wisecow-cd |
| Execution shell | PowerShell |
| Runner directory | C:\actions-runner |
| KIND cluster | wisecow-cluster |
| Kubernetes context | kind-wisecow-cluster |
| Namespace | default |

The runner was configured while the repository was private.

### 15.3 Configure the Self-Hosted Runner

Navigate to:

```text
GitHub Repository
Settings
Actions
Runners
New self-hosted runner
```

Select:

```text
Operating System: Windows
Architecture: x64
```

Download and extract the runner using the commands
provided by GitHub.

Register the runner using the repository-specific
configuration command and temporary registration token
provided by GitHub.

Configure the runner with:

```text
Runner name: wisecow-cd-runner
Additional label: wisecow-cd
Work folder: _work
Run as service: No
```

Registration tokens must not be included in the repository,
documentation, or screenshots.

### 15.4 Start the Self-Hosted Runner

Open PowerShell:

```powershell
cd C:\actions-runner
```

Allow locally generated PowerShell scripts for the
current PowerShell process:

```powershell
Set-ExecutionPolicy -Scope Process `
  -ExecutionPolicy RemoteSigned -Force
```

Start the runner:

```powershell
.\run.cmd
```

Expected runner status:

```text
Connected to GitHub
Listening for Jobs
```

The runner should appear as Idle in GitHub when
connected and waiting for a workflow job.

### 15.5 Verify the Local Deployment Environment

```powershell
docker version
```

```powershell
kind version
```

```powershell
kubectl version --client
```

```powershell
kubectl config current-context
```

```powershell
kubectl get nodes
```

Verify command availability:

```powershell
Get-Command docker, kind, kubectl |
  Select-Object Name, Source
```

Docker Desktop and the KIND cluster must remain running
while the deployment job executes.

### 15.6 Deployment Job Configuration

The CD job uses the following runner labels:

```yaml
runs-on: [self-hosted, Windows, X64, wisecow-cd]
```

The deployment depends on the CI job:

```yaml
needs: build-test-publish
```

The deployment condition is:

```yaml
if: github.event_name != 'pull_request' && github.ref == 'refs/heads/main' && github.event.repository.private == true
```

This prevents the deployment job from running for
pull requests or public repository runs.

The workflow also uses deployment concurrency control:

```yaml
concurrency:
  group: wisecow-kubernetes-deployment
  cancel-in-progress: false
```

This prevents multiple deployment jobs in the same
concurrency group from running simultaneously.

### 15.7 Generate the Deployment Image Reference

The CD job generates the image reference using the
repository name and Git commit SHA.

```powershell
$image = "ghcr.io/$($env:GITHUB_REPOSITORY.ToLowerInvariant()):$env:GITHUB_SHA"

"IMAGE_REF=$image" |
  Out-File -FilePath $env:GITHUB_ENV -Encoding utf8 -Append
```

This ensures that the CD job deploys the image
associated with the current workflow commit.

### 15.8 Pull the Platform-Specific Docker Image

```powershell
docker pull --platform linux/amd64 $env:IMAGE_REF
```

The application image and KIND node both use
the AMD64 architecture.

### 15.9 Export the Docker Image Archive

Docker Desktop uses a containerd-based image store.

During the initial CD implementation, the direct
KIND image loading operation failed because of
a missing content digest.

The issue was resolved by exporting a platform-specific
Docker image archive.

```powershell
docker save --platform linux/amd64 `
  -o "$env:IMAGE_ARCHIVE" $env:IMAGE_REF
```

The archive is stored temporarily in the runner's
temporary directory.

### 15.10 Import the Image into KIND

```powershell
kind load image-archive "$env:IMAGE_ARCHIVE" `
  --name wisecow-cluster
```

Verify the imported image:

```powershell
docker exec wisecow-cluster-control-plane `
  crictl inspecti $env:IMAGE_REF
```

This confirms that the commit-specific image is
available inside the Kubernetes node.

### 15.11 Update the Kubernetes Deployment

```powershell
kubectl --context kind-wisecow-cluster `
  -n default set image `
  deployment/wisecow-deployment `
  "wisecow=$env:IMAGE_REF"
```

The command updates the container image used by
the existing Kubernetes Deployment.

Kubernetes creates updated pods using the new image
and replaces the previous application pods through
a rolling update.

### 15.12 Verify the Deployment Rollout

```powershell
kubectl --context kind-wisecow-cluster `
  -n default rollout status `
  deployment/wisecow-deployment `
  --timeout=300s
```

The deployment job fails if the rollout does not
complete successfully within the configured timeout.

### 15.13 Display Kubernetes Resources

```powershell
kubectl --context kind-wisecow-cluster `
  -n default get deployment,pods,svc `
  -l app=wisecow -o wide
```

```powershell
kubectl --context kind-wisecow-cluster `
  -n default get ingress
```

### 15.14 Clean Up the Temporary Image Archive

```powershell
if ($env:IMAGE_ARCHIVE -and
    (Test-Path -LiteralPath $env:IMAGE_ARCHIVE)) {

    Remove-Item -LiteralPath $env:IMAGE_ARCHIVE -Force

    Write-Host "Temporary image archive removed successfully!"
}
```

The cleanup step executes even if a previous
deployment step fails.

### 15.15 Continuous Deployment Results

| Deployment Stage | Result |
|---|---|
| Self-hosted runner connectivity | Successful |
| Deployment image generation | Successful |
| Local environment verification | Successful |
| GHCR authentication | Successful |
| Docker image pull | Successful |
| Platform-specific image export | Successful |
| KIND image import | Successful |
| Image verification inside KIND | Successful |
| Kubernetes deployment update | Successful |
| Rolling update verification | Successful |
| Temporary archive cleanup | Successful |

The successful CD job completed in approximately
2 minutes and 52 seconds.

Both application replicas were available after
the automated deployment.

---

## 16. Post-Deployment Testing and Validation

### 16.1 Verify the Git Commit

```bash
git rev-parse HEAD
```

### 16.2 Verify the Deployed Image

```bash
kubectl --context kind-wisecow-cluster \
  get deployment wisecow-deployment \
  -o jsonpath='{.spec.template.spec.containers[0].image}'
```

The deployed image tag matched the corresponding
Git commit SHA during the successful CD demonstration.

### 16.3 Verify Kubernetes Resources

```bash
kubectl get all -l app=wisecow
```

Observed deployment state:

```text
Replicas: 2/2 Ready
Available: 2
Updated: 2
Pod Status: Running
```

### 16.4 Verify the Deployment Rollout

```bash
kubectl rollout status deployment/wisecow-deployment
```

Observed output:

```text
deployment "wisecow-deployment" successfully rolled out
```

### 16.5 Verify Ingress and TLS Resources

```bash
kubectl get ingress
```

```bash
kubectl get secret wisecow-tls
```

The existing Ingress and TLS Secret remained
available after the automated application update.

### 16.6 Restore Local HTTPS Connectivity

Start the Traefik port-forwarding session:

```bash
kubectl port-forward -n traefik svc/traefik 443:443
```

Open the application:

```text
https://wisecow.local/
```

The updated application was successfully accessed
through the HTTPS endpoint.

### 16.7 Verify HTTP Response Status

```bash
curl -k --http1.0 -sS \
  -o /dev/null \
  -w "HTTP Status: %{http_code}\n" \
  https://wisecow.local/
```

Observed output:

```text
HTTP Status: 200
```

The -k option bypasses certificate trust verification.

This test confirms successful HTTPS application
connectivity and response after deployment, but
does not independently validate certificate trust.

For certificate-validated testing, use:

```bash
curl --cacert tls/tls.crt \
  --http1.0 \
  --max-time 30 \
  https://wisecow.local/
```

### 16.8 HTTPS Reliability Test

```bash
for i in {1..10}; do
  echo "HTTPS Request $i"

  curl --cacert tls/tls.crt \
    --http1.0 \
    -sS \
    --max-time 15 \
    -o /dev/null \
    -w "HTTP Status: %{http_code}\n" \
    https://wisecow.local/

  sleep 2
done
```

This command can be used to perform repeated
certificate-validated HTTPS requests.

### 16.9 Final Verification Summary

| Component | Result |
|---|---|
| Docker image build | Successful |
| Local container execution | Successful |
| KIND cluster | Ready |
| Kubernetes Deployment | Available |
| Application replicas | 2/2 Ready |
| Kubernetes Service | Accessible |
| Traefik Ingress | Running |
| TLS configuration | Implemented |
| GitHub Actions CI | Successful |
| GHCR image publishing | Successful |
| Automated CD | Successful |
| Kubernetes rolling update | Successful |
| Post-deployment HTTPS access | Successful |
| HTTP response | 200 OK |

---

## 17. Troubleshooting

Several technical issues were encountered during
implementation and resolved through systematic
troubleshooting.

### 17.1 Intermittent HTTP Connection Resets

Problem:

The application occasionally experienced connection
resets during HTTP testing.

The Wisecow application uses a lightweight
shell-based HTTP serving mechanism.

Troubleshooting involved checking container logs,
Kubernetes pods, Service connectivity, and
application responses.

The application was tested using HTTP/1.0 and
sequential requests.

```bash
curl --http1.0 \
  --retry 5 \
  --retry-all-errors \
  --retry-delay 2 \
  --max-time 15 \
  http://localhost:4499/
```

The CI smoke test incorporates retry handling
to improve test reliability.

### 17.2 Helm Service Configuration Error

Problem:

An incorrect Traefik Service configuration caused
issues during Helm-based installation.

The Traefik configuration was reviewed and the
Service was configured as ClusterIP.

```bash
helm upgrade --install traefik traefik/traefik \
  --namespace traefik \
  --create-namespace \
  --set service.type=ClusterIP
```

Verify the Service:

```bash
kubectl get svc -n traefik
```

### 17.3 Kubernetes API Connectivity Issue

Problem:

Kubernetes commands experienced connectivity
or API timeout issues.

Troubleshooting commands:

```bash
docker ps
```

```bash
kind get clusters
```

```bash
kubectl config current-context
```

```bash
kubectl get nodes
```

These commands help verify Docker availability,
KIND cluster state, Kubernetes context, and
API server connectivity.

### 17.4 PowerShell Execution Policy Error

Problem:

```text
PSSecurityException
Running scripts is disabled on this system.
```

The Windows PowerShell execution policy prevented
GitHub Actions-generated scripts from executing.

Solution:

Stop the self-hosted runner and configure the
execution policy for the current PowerShell process.

```powershell
Set-ExecutionPolicy -Scope Process `
  -ExecutionPolicy RemoteSigned -Force
```

Verify the execution policy:

```powershell
Get-ExecutionPolicy
```

Restart the runner:

```powershell
.\run.cmd
```

The process-scoped configuration avoids permanently
changing the system-wide execution policy.

### 17.5 GHCR Authentication Failure

Problem:

```text
Error response from daemon: denied: denied
```

The original PowerShell-based Docker login step failed.

Solution:

Replace the manual login command with the official
Docker login GitHub Action.

```yaml
- name: Login to GitHub Container Registry
  uses: docker/login-action@v4
  with:
    registry: ghcr.io
    username: ${{ github.actor }}
    password: ${{ secrets.GITHUB_TOKEN }}
```

Authentication completed successfully after this change.

The exact underlying cause of the original manual
authentication failure was not independently established.

### 17.6 KIND Image Import Failure

Problem:

```text
ctr: content digest sha256:... not found
```

The direct KIND image loading operation failed
during containerd image import.

The Docker image architecture was verified:

```bash
docker image inspect "$IMAGE_REF" \
  --format '{{.Os}}/{{.Architecture}}'
```

The Docker image store was inspected:

```bash
docker info --format '{{json .DriverStatus}}'
```

The KIND node architecture was verified:

```bash
kubectl --context kind-wisecow-cluster get nodes \
  -o custom-columns=NAME:.metadata.name,ARCH:.status.nodeInfo.architecture
```

Solution:

Export a platform-specific image archive:

```bash
docker save --platform linux/amd64 \
  -o wisecow-cd.tar "$IMAGE_REF"
```

Import the archive into KIND:

```bash
kind load image-archive wisecow-cd.tar \
  --name wisecow-cluster
```

Verify the imported image:

```bash
docker exec wisecow-cluster-control-plane \
  crictl images
```

Remove the temporary archive:

```bash
rm -f wisecow-cd.tar
```

This workaround was incorporated into the CD workflow
and successfully resolved the image loading failure.

### 17.7 HTTPS Connection Refused

Problem:

```text
curl: (7) Failed to connect to wisecow.local port 443
```

The Kubernetes application pods, Traefik controller,
Ingress resource, and TLS Secret were available.

The hostname correctly resolved to 127.0.0.1.

However, no local listener was available on port 443.

Solution:

Restart the Traefik port-forwarding session:

```bash
kubectl port-forward -n traefik svc/traefik 443:443
```

The application subsequently returned HTTP status 200.

### 17.8 Browser Certificate Warning

Problem:

The browser displays a certificate trust warning
when accessing the HTTPS endpoint.

Reason:

The application uses a locally generated self-signed
TLS certificate rather than a certificate issued
by a publicly trusted Certificate Authority.

Certificate validation can be performed using:

```bash
curl --cacert tls/tls.crt \
  --http1.0 \
  https://wisecow.local/
```

For production environments, a trusted TLS certificate
should be used.

---

## 18. Security Considerations

The following security practices were implemented
during the assessment:

- TLS private keys are excluded from Git version control.
- TLS credentials are excluded from the Docker build context.
- GitHub-generated credentials are used for GHCR authentication.
- CI and CD jobs use separate package permissions.
- Pull requests do not publish images or execute deployment.
- The CD job uses commit-specific Docker image tags.
- Temporary image archives are automatically removed.
- The self-hosted runner was used during private repository testing.
- Application resource requests and limits are configured.
- The application is exposed internally using ClusterIP Services.
- TLS termination is performed through Traefik Ingress.

### 18.1 Git Ignore Configuration

The repository excludes local TLS credentials
and the locally generated Traefik configuration dump.

```gitignore
# Local TLS credentials
/tls/
/traefik-default-values.yaml
```

Verify ignored files:

```bash
git check-ignore -v \
  tls/tls.key \
  tls/tls.crt \
  traefik-default-values.yaml
```

### 18.2 Docker Ignore Configuration

The Docker build context excludes unnecessary
repository files and local credentials.

```dockerignore
# Git metadata
.git/
.gitignore

# GitHub Actions
.github/

# TLS credentials
tls/
*.key
*.crt
*.pem

# Kubernetes manifests
k8s/

# Traefik configuration dump
traefik-default-values.yaml

# Documentation
README.md
LICENSE
screenshots/

# Temporary files
*.log
*.tmp
response
```

### 18.3 Verify Sensitive Files Are Not Tracked

```bash
git ls-files | grep -Ei \
  '(^tls/|\.key$|\.pem$|\.crt$|\.env($|\.)|traefik-default-values\.yaml$)'
```

No output indicates that files matching these
patterns are not currently tracked.

This check does not replace a complete review
of Git history and repository contents.

### 18.4 Public Repository Submission Precautions

The assessment submission form requires the
GitHub repository to be public.

The repository was kept private during the
implementation and automated deployment demonstration.

A personal-machine self-hosted runner must not
remain connected to an untrusted public repository.

Before changing repository visibility:

1. Capture successful CI/CD implementation evidence.
2. Stop the self-hosted runner.
3. Remove the runner registration from GitHub.
4. Verify that no personal-machine runner remains registered.
5. Review repository files and Git history for credentials.
6. Review screenshots for sensitive information.
7. Change the repository visibility to public.
8. Verify public repository accessibility.

The deployment job is intentionally restricted
to private repository runs.

After changing repository visibility to public,
the CI job remains operational, while the
local CD job is skipped.

The successful private-repository CD implementation
is documented through workflow history and
implementation screenshots.

GHCR package visibility is managed separately
from repository visibility and should be reviewed
before submission.

---

## 19. Current Limitations

This project is a local DevOps assessment
implementation rather than a production deployment.

Current limitations include:

- The Kubernetes cluster runs locally using KIND.
- The Kubernetes cluster uses a single control-plane node.
- Two replicas provide pod-level redundancy but not
  node-level high availability.
- The Wisecow application uses a lightweight shell-based
  HTTP serving mechanism.
- The deployment requires a pre-existing KIND cluster
  and Kubernetes Deployment.
- Continuous Deployment requires an online trusted
  self-hosted runner.
- The CD workflow is intentionally disabled for
  public repository runs.
- Local HTTPS access requires an active Traefik
  port-forwarding session.
- The TLS certificate is self-signed.
- TLS terminates at Traefik.
- Backend communication uses HTTP.
- The Deployment does not currently define dedicated
  readiness and liveness probes.
- The automated rollout verification checks Kubernetes
  deployment availability.
- Post-deployment HTTPS functional testing was
  performed separately.
- Production-grade monitoring, autoscaling, and
  centralized logging are not implemented.

For a production deployment, the architecture could
be extended with managed Kubernetes, trusted TLS
certificates, health probes, monitoring, autoscaling,
network policies, and a dedicated deployment runner.

---

## 20. Cleanup

The following commands can be used to remove
the local assessment resources when they are
no longer required.

Do not perform cleanup before completing
the required demonstrations and evidence collection.

### 20.1 Stop Port Forwarding

Press:

```text
Ctrl + C
```

in the active port-forwarding terminal.

### 20.2 Stop the Self-Hosted Runner

Press:

```text
Ctrl + C
```

in the runner PowerShell terminal.

If prompted to terminate the batch job,
confirm termination.

### 20.3 Remove the Self-Hosted Runner

Navigate to:

```text
GitHub Repository
Settings
Actions
Runners
```

Select the registered runner and follow GitHub's
runner removal instructions.

Use the temporary removal token provided by GitHub
if required.

Verify that the runner is no longer registered.

### 20.4 Remove Kubernetes Application Resources

```bash
kubectl delete -f k8s/ingress.yaml
```

```bash
kubectl delete -f k8s/service.yaml
```

```bash
kubectl delete -f k8s/deployment.yaml
```

Remove the TLS Secret:

```bash
kubectl delete secret wisecow-tls
```

### 20.5 Uninstall Traefik

```bash
helm uninstall traefik -n traefik
```

```bash
kubectl delete namespace traefik
```

### 20.6 Delete the KIND Cluster

```bash
kind delete cluster --name wisecow-cluster
```

### 20.7 Remove the Local Docker Image

```bash
docker rmi wisecow:v1
```

Remove additional assessment-specific images
only if they are no longer required.

### 20.8 Remove Local Hostname Configuration

Remove the following entry from the Windows hosts file
if the application is no longer required:

```text
127.0.0.1 wisecow.local
```

---

## 21. Implementation Screenshots

The following screenshots provide evidence of the
Docker, Kubernetes, TLS, CI, and CD implementation.

### 21.1 Docker Containerization

#### Docker Image Build

![Docker Image Build](screenshots/01-docker-image-build.png)

#### Running Docker Container

![Running Docker Container](screenshots/02-docker-container-running.png)

#### Local Application Verification

![Local Application](screenshots/03-local-application.png)

### 21.2 Kubernetes Deployment Using KIND

#### KIND Cluster Verification

![KIND Cluster Ready](screenshots/04-kind-cluster-ready.png)

#### Kubernetes Deployment and Pods

![Kubernetes Deployment](screenshots/05-kubernetes-deployment.png)

#### Kubernetes Service

![Kubernetes Service](screenshots/06-kubernetes-service.png)

#### Service Stability Test

![Service Stability Test](screenshots/07-service-stability-test.png)

#### Final Kubernetes Resources

![Kubernetes Resources](screenshots/08-kubernetes-final-resources.png)

### 21.3 Traefik Ingress and TLS Security

#### Traefik Installation

![Traefik Installation](screenshots/09-traefik-installation.png)

#### TLS Certificate Generation

![TLS Certificate Generation](screenshots/10-tls-certificate-generation.png)

#### Hostname Verification

![Hostname Verification](screenshots/11-hostname-verification.png)

#### HTTPS Application

![HTTPS Application](screenshots/12-https-application.png)

#### TLS Verification

![TLS Verification](screenshots/13-tls-verification.png)

### 21.4 GitHub Repository Configuration

#### Private Repository During Implementation

![Private Repository](screenshots/14-private-repository.png)

#### Git Remote Configuration

![Git Remote Configuration](screenshots/15-git-remote-configuration.png)

### 21.5 GitHub Actions and Container Registry

#### Successful GitHub Actions CI Pipeline

![GitHub Actions Success](screenshots/16-github-actions-success.png)

#### CI Application Smoke Test

![CI Smoke Test](screenshots/17-ci-smoke-test.png)

#### Published GHCR Package

![GHCR Package](screenshots/18-ghcr-package.png)

### 21.6 Continuous Deployment

#### Windows Self-Hosted Runner

![Self Hosted Runner](screenshots/19-self-hosted-runner.png)

#### Successful CI/CD Pipeline

![CI CD Pipeline Success](screenshots/20-cicd-pipeline-success.png)

#### Successful Continuous Deployment Job

![CD Deployment Success](screenshots/21-cd-deployment-success.png)

#### Kubernetes Rollout Verification

![Kubernetes Rollout Verification](screenshots/22-kubernetes-rollout-verification.png)

#### Post-Deployment HTTPS Application

![Post Deployment HTTPS](screenshots/23-post-deployment-https.png)

#### HTTP Status Verification

![HTTP Status Verification](screenshots/24-http-status-verification.png)

---

## 22. Final Implementation Summary

| Implementation | Status |
|---|---|
| Dockerfile | Completed |
| Docker image creation | Completed |
| Local container testing | Completed |
| KIND Kubernetes cluster | Completed |
| Kubernetes Deployment | Completed |
| Kubernetes Service | Completed |
| Application stability testing | Completed |
| Traefik Ingress | Completed |
| TLS certificate generation | Completed |
| Kubernetes TLS Secret | Completed |
| HTTPS application access | Completed |
| GitHub Actions CI pipeline | Completed |
| Application smoke testing | Completed |
| GHCR image publishing | Completed |
| Self-hosted runner configuration | Completed |
| Automated Continuous Deployment | Completed and demonstrated |
| Kubernetes rolling update | Completed |
| Post-deployment HTTPS verification | Completed |
| Architecture diagrams | Completed |
| Troubleshooting documentation | Completed |
| Implementation screenshots | Completed |
| Public repository submission | Pending final security review |

### Challenge Goals

| Challenge Goal | Result |
|---|---|
| Automated Continuous Deployment | Successfully demonstrated |
| Secure TLS Communication | Successfully demonstrated |

Both challenge goals of Problem Statement 1 were
successfully implemented and demonstrated.

---

## 23. Conclusion

The Wisecow application was successfully containerized
using Docker and deployed on a local KIND Kubernetes
cluster.

The Kubernetes Deployment and Service provide
application orchestration and internal connectivity.

Traefik Ingress was configured to expose the application
through HTTPS using a locally generated TLS certificate.

GitHub Actions was integrated to automate Docker image
building, application smoke testing, and image publishing
to GitHub Container Registry.

Continuous Deployment was implemented using a Windows
self-hosted GitHub Actions runner that automatically
pulls the commit-specific Docker image, imports it
into KIND, updates the Kubernetes Deployment, and
verifies the rolling update.

The successful automated deployment was verified
through Kubernetes resource inspection, commit-specific
image verification, application accessibility, and
an HTTP 200 response through the HTTPS endpoint.

The project demonstrates practical implementation
of modern DevOps practices, including:

- Containerization
- Container orchestration
- Continuous Integration
- Continuous Deployment
- Container registry management
- Kubernetes networking
- TLS configuration
- Infrastructure automation
- Security considerations
- Systematic troubleshooting
- Technical documentation

The implementation satisfies the technical objectives
of Problem Statement 1, including both challenge goals,
with final public repository submission subject to
the documented security review.

---

## 24. Author

**Aditya Dutta**

GitHub: [Aditya-Cyb](https://github.com/Aditya-Cyb)

Project: AccuKnox DevOps Trainee Practical Assessment

---

## 25. Acknowledgements and License

Original Wisecow application:

https://github.com/nyrahul/wisecow

The original Apache License 2.0 is retained
in the LICENSE file.

This repository contains the DevOps implementation,
Kubernetes configuration, CI/CD automation, TLS
configuration, and technical documentation prepared
for the AccuKnox DevOps Trainee Practical Assessment.


---

## 26. Continuous Deployment — Security and Availability Note

Continuous deployment was successfully implemented and
validated using a Windows self-hosted GitHub Actions runner
connected to a local KIND Kubernetes cluster.

The self-hosted runner was intentionally unregistered after
successful testing to protect the personal host environment
before making this repository public.

### Current Pipeline Status

| Component | Status |
|---|---|
| Docker Image Build | Enabled |
| Automated Application Testing | Enabled |
| GHCR Image Publishing | Enabled |
| Local Continuous Deployment | Disabled by default |
| CD Implementation and Testing | Successfully validated |
| Self-hosted Runner | Safely unregistered |

Successful continuous deployment evidence is preserved
in the repository screenshots.

### Re-enabling Local Continuous Deployment

1. Use a private GitHub repository.
2. Configure a Windows X64 self-hosted runner.
3. Assign the custom runner label `wisecow-cd`.
4. Configure Docker, KIND and kubectl.
5. Ensure the KIND cluster `wisecow-cluster` is running
   with the required Kubernetes resources.
6. Create the repository Actions variable
   `ENABLE_LOCAL_CD` with the value `true`.
7. Trigger the GitHub Actions workflow.

This configuration preserves the implemented CD workflow
while protecting the personal host environment.
