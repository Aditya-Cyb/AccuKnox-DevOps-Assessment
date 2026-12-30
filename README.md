
# Wisecow – AccuKnox DevOps Assessment

## 1. Project Overview

This project demonstrates the containerization, Kubernetes deployment,
automated CI pipeline, and secure HTTPS exposure of the Wisecow application
as part of the AccuKnox DevOps Assessment.

Wisecow is a lightweight web application that generates random fortune
messages and displays them using ASCII cow illustrations.

The application is containerized using Docker, deployed on a local KIND
Kubernetes cluster, exposed through Traefik Ingress with TLS encryption,
and integrated with GitHub Actions for automated image building, testing,
and publishing.

## 2. Assessment Requirements

| Requirement | Status |
|---|---|
| Dockerfile creation | Completed |
| Kubernetes deployment manifests | Completed |
| Kubernetes Service configuration | Completed |
| Automated GitHub Actions pipeline | Completed |
| Docker image publishing to GHCR | Completed |
| Secure TLS communication (Challenge Goal) | Completed |
| Private GitHub repository | Completed |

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
| GitHub Actions | Continuous integration |
| GHCR | Container image registry |
| Bash | Application scripting |
| curl | Application and HTTPS testing |

## 4. System Architecture

### Kubernetes Architecture

```mermaid
flowchart TD
    A[Client / Browser] -->|HTTPS 8443| B[Traefik Ingress]
    C[Kubernetes TLS Secret] -.-> B
    B -->|HTTP| D[Wisecow ClusterIP Service - Port 80]
    D -->|Port 4499| E[Wisecow Pod 1]
    D -->|Port 4499| F[Wisecow Pod 2]
```

### CI Pipeline Architecture

```mermaid
flowchart LR
    A[GitHub Repository] --> B[GitHub Actions]
    B --> C[Docker Build]
    C --> D[Container Smoke Test]
    D --> E[Image Tagging]
    E --> F[GitHub Container Registry]
```

The CI pipeline publishes tested container images independently of the
local Kubernetes deployment.

## 5. Project Directory Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── ci.yml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── .dockerignore
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
└── wisecow.sh
```

TLS certificates and private keys are generated locally and excluded
from version control.

## 6. Prerequisites

Ensure the following tools are installed:

- Git
- Docker
- kubectl
- KIND
- Helm
- OpenSSL
- curl

Docker must be running before creating the KIND cluster.

## 7. Clone the Repository

```bash
git clone https://github.com/Aditya-Cyb/AccuKnox-DevOps-Assessment.git
cd AccuKnox-DevOps-Assessment
```

The repository is private. Authorized GitHub access is required.

## 8. Docker Setup

### Build the Docker Image

```bash
docker build -t wisecow:v1 .
```

### Verify the Image

```bash
docker images wisecow
```

### Run the Application

```bash
docker run -d \
  --name wisecow-container \
  -p 4499:4499 \
  wisecow:v1
```

### Verify the Container

```bash
docker ps
docker logs wisecow-container
```

### Access the Application

Open the following URL:

http://localhost:4499

Alternatively, test using curl:

```bash
curl --http1.0 --max-time 15 http://localhost:4499/
```

### Stop and Remove the Test Container

```bash
docker stop wisecow-container
docker rm wisecow-container
```

## 9. Kubernetes Deployment Using KIND

### Create a KIND Cluster

```bash
kind create cluster --name wisecow-cluster
```

### Verify the Cluster

```bash
kubectl config current-context
kubectl get nodes
```

### Load the Docker Image into KIND

```bash
kind load docker-image wisecow:v1 \
  --name wisecow-cluster
```

### Deploy the Application

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

### Verify the Deployment

```bash
kubectl rollout status deployment/wisecow-deployment
kubectl get deployments
kubectl get pods -o wide
kubectl get svc
```

### Verify Service Endpoints

```bash
kubectl get endpointslices \
  -l kubernetes.io/service-name=wisecow-service
```

### Deployment Configuration

| Parameter | Value |
|---|---|
| Deployment name | wisecow-deployment |
| Replicas | 2 |
| Container image | wisecow:v1 |
| Image pull policy | IfNotPresent |
| Container port | 4499 |
| CPU request | 50m |
| Memory request | 64Mi |
| CPU limit | 200m |
| Memory limit | 128Mi |

### Service Configuration

| Parameter | Value |
|---|---|
| Service name | wisecow-service |
| Service type | ClusterIP |
| Service port | 80 |
| Target port | 4499 |
| Protocol | TCP |

## 10. Test Kubernetes Service

Create a temporary test pod:

```bash
kubectl run wisecow-test \
  --image=curlimages/curl:8.12.1 \
  --restart=Never \
  --command -- sleep 600
```

Wait for the test pod:

```bash
kubectl wait --for=condition=Ready \
  pod/wisecow-test --timeout=120s
```

Test internal service connectivity:

```bash
kubectl exec wisecow-test -- \
  curl -i --max-time 15 http://wisecow-service:80/
```

Perform repeated HTTP requests:

```bash
for i in {1..10}; do
  echo "Request $i"
  kubectl exec wisecow-test -- \
    curl -sS --max-time 10 \
    -o /dev/null \
    -w "HTTP Status: %{http_code}\n" \
    http://wisecow-service:80/
  echo "Exit Code: $?"
  sleep 2
done
```

Remove the temporary test pod:

```bash
kubectl delete pod wisecow-test
```

## 11. Install Traefik Ingress Controller

Add the Traefik Helm repository:

```bash
helm repo add traefik https://traefik.github.io/charts
helm repo update
```

Install Traefik using the tested chart version:

```bash
helm upgrade --install traefik traefik/traefik \
  --version 43.4.0 \
  --namespace traefik \
  --create-namespace \
  --set service.spec.type=ClusterIP \
  --wait \
  --timeout 5m
```

Verify the installation:

```bash
helm list -n traefik
kubectl get pods -n traefik
kubectl get svc -n traefik
kubectl get ingressclass
```

## 12. TLS Configuration – Challenge Goal

TLS encryption is implemented using Traefik Ingress and a locally
generated self-signed certificate.

### Generate TLS Certificate and Private Key

```bash
mkdir -p tls
```

For Windows Git Bash:

```bash
MSYS_NO_PATHCONV=1 openssl req \
  -x509 \
  -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout tls/tls.key \
  -out tls/tls.crt \
  -subj "/CN=wisecow.local" \
  -addext "subjectAltName=DNS:wisecow.local"
```

On Linux, the MSYS_NO_PATHCONV environment variable is unnecessary.

### Verify the Certificate

```bash
openssl x509 -in tls/tls.crt \
  -noout -subject -issuer -dates \
  -ext subjectAltName
```

### Create Kubernetes TLS Secret

```bash
kubectl create secret tls wisecow-tls \
  --cert=tls/tls.crt \
  --key=tls/tls.key \
  --namespace=default \
  --request-timeout=60s
```

Verify the secret:

```bash
kubectl get secret wisecow-tls -n default
```

### Apply the Ingress Manifest

```bash
kubectl apply -f k8s/ingress.yaml
```

Verify the Ingress:

```bash
kubectl get ingress
kubectl describe ingress wisecow-ingress
```

### Configure Local DNS Resolution

Add the following entry to the local hosts file:

```text
127.0.0.1 wisecow.local
```

Windows hosts file location:

```text
C:\Windows\System32\drivers\etc\hosts
```

Linux hosts file location:

```text
/etc/hosts
```

Administrator privileges are required to modify the hosts file.

For Windows Git Bash, flush the DNS cache:

```bash
MSYS_NO_PATHCONV=1 ipconfig.exe /flushdns
```

### Expose the HTTPS Endpoint

```bash
kubectl port-forward -n traefik \
  svc/traefik 8443:443
```

Keep this terminal running.

Open the application in a browser:

https://wisecow.local:8443/

A browser certificate warning may appear because the certificate is
self-signed and is not trusted by the operating system by default.

### Verify HTTPS with Certificate Validation

Open another terminal in the project directory:

```bash
curl -v \
  --cacert tls/tls.crt \
  --max-time 30 \
  https://wisecow.local:8443/
```

Expected response:

```text
HTTP/1.1 200 OK
```

The certificate is explicitly trusted by curl using the --cacert option.
Certificate verification is not bypassed.

## 13. GitHub Actions CI Pipeline

Workflow location:

```text
.github/workflows/ci.yml
```

### Workflow Triggers

- Push to the main branch
- Pull requests targeting the main branch
- Manual workflow execution

### Pipeline Stages

1. Checkout source code.
2. Configure Docker Buildx.
3. Generate the container image name.
4. Build the Docker image.
5. Start the application container.
6. Perform an HTTP smoke test.
7. Validate the application response.
8. Display container logs.
9. Remove the test container.
10. Authenticate with GHCR.
11. Tag and publish the Docker image.

Image publishing is restricted to non-pull-request workflow runs
on the main branch.

The workflow uses the GitHub-provided GITHUB_TOKEN for registry
authentication.

### Updated GitHub Actions

- actions/checkout@v6
- docker/setup-buildx-action@v4
- docker/login-action@v4

These versions were successfully tested after updating the workflow
to address the Node.js deprecation warning.

## 14. GitHub Container Registry

Container image:

```text
ghcr.io/aditya-cyb/accuknox-devops-assessment
```

Images are published using two tags:

- latest
- Full Git commit SHA

The container package is private.

### Pull the Published Image

Authorized users can authenticate using a GitHub personal access token
(classic) with the read:packages permission and appropriate package access.

```bash
docker login ghcr.io -u YOUR_GITHUB_USERNAME
```

Enter the access token when prompted for the password.

```bash
docker pull ghcr.io/aditya-cyb/accuknox-devops-assessment:latest
```

### Use the Published Image with KIND

The Kubernetes manifest uses a locally loaded image. To deploy the
published GHCR image without storing registry credentials in Kubernetes,
retag and load the authenticated image into KIND:

```bash
docker tag \
  ghcr.io/aditya-cyb/accuknox-devops-assessment:latest \
  wisecow:ghcr

kind load docker-image wisecow:ghcr \
  --name wisecow-cluster

kubectl set image deployment/wisecow-deployment \
  wisecow=wisecow:ghcr

kubectl rollout status deployment/wisecow-deployment
```

This is an optional manual deployment procedure. The CI pipeline does
not automatically deploy images to the local Kubernetes cluster.

## 15. Testing and Validation

| Test | Observed Result |
|---|---|
| Docker image build | Successful |
| Standalone container execution | Successful |
| Browser application access | Successful |
| KIND cluster status | Ready |
| Kubernetes Deployment | 2/2 replicas available |
| Kubernetes Pod status | Running |
| Kubernetes Service endpoints | Both pods registered |
| Internal HTTP requests | 10/10 successful |
| TLS certificate hostname validation | Successful |
| HTTPS requests | 10/10 successful |
| GitHub Actions pipeline | Successful |
| Updated CI pipeline execution | 53 seconds |
| GHCR image publishing | Successful |

### HTTPS Reliability Test

```bash
for i in {1..10}; do
  echo "Request $i"
  curl -sS --cacert tls/tls.crt \
    --max-time 15 \
    -o /dev/null \
    -w "HTTP Status: %{http_code}\nResponse Time: %{time_total}s\n" \
    https://wisecow.local:8443/
  echo "Exit Code: $?"
  sleep 2
done
```

Observed results:

- Total requests: 10
- Successful requests: 10
- Failed requests: 0
- HTTP status: 200
- Success rate: 100%
- Response time range: approximately 0.258 to 0.504 seconds

These results represent a sequential local functional test, not a
production load test or availability guarantee.

## 16. Troubleshooting

### Intermittent HTTP Connection Resets

During direct Kubernetes port-forward testing, intermittent connection
resets were observed.

Both application pods were tested independently, and repeated internal
Kubernetes Service requests returned successful HTTP responses.

The original application uses a lightweight netcat-based HTTP server,
which has limitations when handling multiple connections.

The Traefik HTTPS endpoint successfully handled all ten sequential
validation requests.

### Helm Service Configuration Error

The tested Traefik chart requires:

```text
service.spec.type=ClusterIP
```

Using service.type directly caused a Helm schema validation error.

### Kubernetes API Timeout

Check cluster and API server readiness:

```bash
kubectl get nodes --request-timeout=30s
kubectl get --raw='/readyz?verbose' --request-timeout=30s
```

Check whether a resource was created before retrying a timed-out request.

## 17. Security Considerations

- The GitHub repository is private.
- The GHCR container package is private.
- TLS encrypts communication between the client and Traefik.
- TLS private keys and certificates are excluded from Git.
- TLS files are excluded from the Docker build context.
- Kubernetes Secrets are used to provide TLS credentials.
- Kubernetes CPU and memory resource limits are configured.
- Registry authentication uses GitHub-provided credentials in CI.
- Pull request workflows do not publish container images.

### Current Limitations

- Self-signed certificates are intended for local testing.
- TLS terminates at Traefik; backend communication uses HTTP.
- The local KIND cluster contains a single control-plane node.
- Two application replicas provide pod-level redundancy, not
  node-level high availability.
- The original netcat-based application has limited concurrency support.
- The container currently runs with its default root user.
- Production deployment would require additional security hardening,
  monitoring, health checks, and a trusted certificate authority.

## 18. Cleanup

Stop any running port-forward sessions using Ctrl+C.

Remove the application resources:

```bash
kubectl delete -f k8s/ingress.yaml
kubectl delete -f k8s/service.yaml
kubectl delete -f k8s/deployment.yaml
kubectl delete secret wisecow-tls -n default
```

Uninstall Traefik:

```bash
helm uninstall traefik -n traefik
```

Delete the local KIND cluster when no longer required:

```bash
kind delete cluster --name wisecow-cluster
```

Remove the local wisecow.local entry from the hosts file if it is no
longer needed.

## 19. Conclusion

The Wisecow application was successfully containerized, deployed on
Kubernetes, exposed through a Kubernetes Service, and integrated with
an automated GitHub Actions pipeline.

The TLS challenge goal was implemented using Traefik Ingress and
validated through certificate-verified HTTPS requests.

This project demonstrates practical implementation of containerization,
container orchestration, continuous integration, image publishing,
secure application exposure, and infrastructure troubleshooting.

## 20. Author

**Aditya Dutta**

GitHub: [Aditya-Cyb](https://github.com/Aditya-Cyb)

Project: AccuKnox DevOps Assessment

## 21. Acknowledgements and License

Original Wisecow application:

https://github.com/nyrahul/wisecow

The original Apache License 2.0 is retained in the LICENSE file.

---

## Implementation Screenshots

### 1. Docker Containerization

#### Docker Image Build
![Docker Image Build](screenshots/01-docker-image-build.png)

#### Running Docker Container
![Docker Container](screenshots/02-docker-container-running.png)

#### Local Application Verification
![Local Application](screenshots/03-local-application.png)

### 2. Kubernetes Deployment using KIND

#### KIND Cluster Verification
![KIND Cluster](screenshots/04-kind-cluster-ready.png)

#### Kubernetes Deployment and Pods
![Kubernetes Deployment](screenshots/05-kubernetes-deployment.png)

#### Kubernetes Service
![Kubernetes Service](screenshots/06-kubernetes-service.png)

#### Service Stability Testing
![Service Stability Test](screenshots/07-service-stability-test.png)

#### Final Kubernetes Resources
![Kubernetes Resources](screenshots/08-kubernetes-final-resources.png)

### 3. Traefik Ingress and TLS Security

#### Traefik Installation
![Traefik Installation](screenshots/09-traefik-installation.png)

#### TLS Certificate Generation
![TLS Certificate](screenshots/10-tls-certificate-generation.png)

#### Local Hostname Verification
![Hostname Verification](screenshots/11-hostname-verification.png)

#### HTTPS Application Access
![HTTPS Application](screenshots/12-https-application.png)

> The browser displays a certificate warning because a self-signed certificate is used in the local development environment.

#### TLS Certificate Validation
![TLS Verification](screenshots/13-tls-verification.png)

TLS certificate and hostname validation were successfully verified using curl with the --cacert option.

### 4. GitHub Repository Configuration

#### Private GitHub Repository
![Private Repository](screenshots/14-private-repository.png)

#### Git Remote Configuration
![Git Remote](screenshots/15-git-remote-configuration.png)

### 5. GitHub Actions and Container Registry

#### Successful CI Pipeline
![GitHub Actions](screenshots/16-github-actions-success.png)

#### Application Smoke Test
![Smoke Test](screenshots/17-ci-smoke-test.png)

#### GitHub Container Registry
![GHCR Package](screenshots/18-ghcr-package.png)

---
