
# AccuKnox DevOps Trainee Assessment — Problem Statement 2

## Scripting and Automation

**Author:** Aditya Dutta

## 1. Project Overview

This project implements two scripting and automation objectives
from the AccuKnox DevOps Trainee Practical Assessment.

- System Health Monitoring Script
- Application Health Checker

Both scripts are implemented in Python and tested inside a
Linux-based Docker environment.

The solution provides configurable monitoring parameters,
automated health evaluation, error handling, and persistent
logging.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Scripting and automation |
| psutil | System resource monitoring |
| Requests | HTTP health checks |
| Docker | Reproducible Linux testing environment |
| Kubernetes (KIND) | Wisecow application testing |
| Git and GitHub | Version control |
| Mermaid | Architecture visualization |

## 3. Project Structure

```text
problem-2-scripting/
├── system_health_monitor.py
├── application_health_checker.py
├── requirements.txt
├── Dockerfile
├── .gitignore
├── README.md
├── logs/                 # Generated at runtime
└── screenshots/
    ├── 01-system-health-normal.png
    ├── 02-persistent-logging.png
    ├── 03-threshold-alert-testing.png
    ├── 04-system-health-log-report.png
    ├── 05-application-health-up.png
    ├── 06-application-health-down.png
    ├── 07-application-health-http-404.png
    ├── 08-application-health-timeout.png
    └── 09-application-health-log-report.png
```

## 4. Objective 1 — System Health Monitoring Script

### Description

The system health monitoring script collects Linux system
resource metrics and compares them against configurable
thresholds. When a metric exceeds its threshold, the script
generates a warning in the console and log file.

### Features

- CPU utilization monitoring
- Memory utilization monitoring
- Disk space monitoring
- Running process count
- Top five processes by memory usage
- Configurable thresholds
- Timestamp-based logging
- HEALTHY and WARNING status reporting
- Command-line argument validation
- Exception handling

### Default Thresholds

| Metric | Threshold |
|---|---:|
| CPU Usage | 80% |
| Memory Usage | 80% |
| Disk Usage | 85% |
| Running Processes | 200 |

### Architecture

```mermaid
flowchart TD
    A[Linux Environment] --> B[Python System Health Monitor]
    B --> C[psutil Library]
    C --> D[CPU Usage]
    C --> E[Memory Usage]
    C --> F[Disk Usage]
    C --> G[Running Processes]
    D --> H[Threshold Comparison]
    E --> H
    F --> H
    G --> H
    H --> I{Threshold Exceeded?}
    I -->|Yes| J[WARNING Status]
    I -->|No| K[HEALTHY Status]
    J --> L[Console and Log File]
    K --> L
```

### Workflow

1. Initialize logging and monitoring thresholds.
2. Collect system resource metrics using psutil.
3. Compare collected metrics against thresholds.
4. Generate alerts when thresholds are exceeded.
5. Identify the top five processes by memory usage.
6. Generate the overall system health status.
7. Save the monitoring report.

## 5. Objective 2 — Application Health Checker

### Description

The application health checker sends HTTP requests to a
specified application endpoint and determines its availability
based on HTTP response codes and connection results.

The Wisecow application deployed on Kubernetes in Problem
Statement 1 was used to validate successful application
availability.

### Features

- Configurable application URL
- HTTP status code evaluation
- Application UP and DOWN detection
- Response time measurement
- Configurable request timeout
- Connection failure handling
- TLS verification and custom CA certificate support
- Persistent logging
- Automation-friendly exit codes

### Health Evaluation

| Condition | Status |
|---|---|
| HTTP 2xx response | UP |
| HTTP 4xx response | DOWN |
| HTTP 5xx response | DOWN |
| Connection failure | DOWN |
| Request timeout | DOWN |
| TLS verification failure | DOWN |

DOWN indicates a failed endpoint health check and does not
necessarily mean the entire application server is unavailable.

### Architecture

```mermaid
flowchart TD
    A[Application URL] --> B[Python Health Checker]
    B --> C[HTTP GET Request]
    C --> D[Target Application]
    D --> E{Health Evaluation}
    E -->|HTTP 2xx| F[Application UP]
    E -->|HTTP Error| G[Application DOWN]
    E -->|Connection Failure| G
    E -->|Timeout| G
    F --> H[Exit Code 0]
    G --> I[Exit Code 1]
    H --> J[Console and Log File]
    I --> J
```

### Exit Codes

| Exit Code | Description |
|---|---|
| 0 | Application health check successful |
| 1 | Application health check failed |
| 2 | Invalid command-line arguments |

## 6. Prerequisites

- Python 3.12 or a compatible Python version
- Docker installed and running
- Git
- Linux environment for native system monitoring
- Kubernetes and kubectl for optional Wisecow integration

## 7. Installation and Execution

Navigate to the project directory before executing commands.

### Option A — Native Python Execution on Linux

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the system health monitor:

```bash
python system_health_monitor.py
```

Run with custom thresholds:

```bash
python system_health_monitor.py \
  --cpu 70 \
  --memory 75 \
  --disk 80 \
  --processes 150
```

Run the application health checker:

```bash
python application_health_checker.py \
  --url https://example.com \
  --timeout 10
```

### Option B — Docker-Based Execution

Build the Docker image:

```bash
docker build -t system-health-monitor:v2 .
```

Create the runtime logs directory:

```bash
mkdir -p logs
```

Run the system health monitor:

```bash
docker run --rm \
  -v "$(pwd)/logs:/app/logs" \
  system-health-monitor:v2
```

Run the threshold alert test:

```bash
docker run --rm \
  -v "$(pwd)/logs:/app/logs" \
  system-health-monitor:v2 \
  python system_health_monitor.py \
  --cpu 0 \
  --memory 1 \
  --disk 0 \
  --processes 0
```

### Windows Git Bash Execution

For Windows Git Bash, use the following bind mount syntax
to prevent automatic path conversion:

```bash
MSYS_NO_PATHCONV=1 docker run --rm \
  -v "$(pwd -W)/logs:/app/logs" \
  system-health-monitor:v2
```

## 8. Integration with Wisecow on Kubernetes

The Application Health Checker was tested against the
Wisecow application deployed during Problem Statement 1.

### Integration Architecture

```mermaid
flowchart TD
    A[Python Health Checker Container]
    A -->|HTTP GET| B[Windows Host Port 8085]
    B --> C[kubectl Port Forward]
    C --> D[Wisecow Service Port 80]
    D --> E[Selected Wisecow Pod Port 4499]
    E --> F[HTTP Response]
    F --> A
```

Start temporary port forwarding:

```bash
kubectl port-forward --address 0.0.0.0 \
  svc/wisecow-service 8085:80
```

Run the health checker from another Git Bash terminal:

```bash
MSYS_NO_PATHCONV=1 docker run --rm \
  -v "$(pwd -W)/logs:/app/logs" \
  system-health-monitor:v2 \
  python application_health_checker.py \
  --url http://host.docker.internal:8085 \
  --timeout 10
```

The port-forwarding session was used only for controlled
local testing and stopped after verification.

This integration test checks the HTTP service directly.
It does not test the HTTPS ingress or TLS certificate.

## 9. Testing and Validation

### System Health Monitoring Results

| Metric | Normal Test | Alert Test |
|---|---:|---:|
| CPU Usage | 35.6% | 32.2% |
| Memory Usage | 37.6% | 37.8% |
| Disk Usage | 1.6% | 1.6% |
| Running Processes | 1 | 1 |
| System Status | HEALTHY | WARNING |

The alert scenario used intentionally reduced thresholds
to validate alert generation without overloading the system.

### Application Health Checker Results

| Test Scenario | Result | Test Status |
|---|---|---|
| Wisecow HTTP 200 | UP | Passed |
| Connection Failure | DOWN | Passed |
| HTTP 404 Error | DOWN | Passed |
| Request Timeout | DOWN | Passed |
| Persistent Logging | Successful | Passed |

### Observed Response Times

| Test | Response Time |
|---|---:|
| Wisecow HTTP 200 | 7402.10 ms |
| HTTP 404 | 83.18 ms |

These are observed response times from individual test runs,
not application performance benchmarks.

### HTTP Error and Timeout Testing

Temporary HTTP servers were deployed using Docker to
validate HTTP 404 responses and request timeout handling.

A dedicated Docker network provided communication between
the test servers and the application health checker.

The timeout scenario used a server with a configured
five-second response delay and a two-second request timeout.

All temporary test containers and the dedicated Docker
network were removed after testing.

## 10. Testing Evidence

### System Health — Normal Monitoring

![Normal Monitoring](screenshots/01-system-health-normal.png)

### Persistent Logging

![Persistent Logging](screenshots/02-persistent-logging.png)

### Threshold Alert Testing

![Threshold Alerts](screenshots/03-threshold-alert-testing.png)

### System Health Log Report

![System Health Logs](screenshots/04-system-health-log-report.png)

### Application UP Testing

![Application UP](screenshots/05-application-health-up.png)

### Application DOWN Testing

![Application DOWN](screenshots/06-application-health-down.png)

### HTTP 404 Testing

![HTTP 404](screenshots/07-application-health-http-404.png)

### Timeout Testing

![Timeout](screenshots/08-application-health-timeout.png)

### Application Health Log Report

![Application Logs](screenshots/09-application-health-log-report.png)

## 11. Logging and Persistence

Both scripts generate timestamp-based reports.

Runtime log files:

- `logs/system_health.log`
- `logs/application_health.log`

Docker bind mounts preserve these files on the host
machine after temporary containers are removed.

Runtime logs are excluded from version control through
the `.gitignore` configuration.

## 12. Security and Best Practices

- TLS certificate verification is enabled by default.
- Custom CA certificates can be supplied when required.
- Monitoring thresholds and URLs are configurable.
- Network and timeout exceptions are handled.
- Python dependencies are version-pinned.
- Temporary testing resources are cleaned up.
- Runtime logs and sensitive file patterns are excluded
  from version control.
- No application credentials are required by the scripts.

## 13. Limitations and Future Improvements

- The scripts perform individual health checks per execution.
  Continuous monitoring can be implemented using cron or
  another scheduler.
- Docker-based system monitoring reports metrics visible
  to the Linux execution environment, not the complete
  physical Windows host.
- HTTP health checks validate endpoint availability, not
  complete application functionality.
- Future improvements may include email notifications,
  Prometheus integration, Grafana dashboards, and
  automated monitoring schedules.

## 14. Conclusion

Both selected objectives of Problem Statement 2 were
implemented and functionally validated.

The system health monitor successfully collected system
metrics, evaluated thresholds, and generated alerts.

The application health checker successfully identified
healthy endpoints, HTTP errors, connection failures,
and request timeouts.

Docker-based execution, persistent logging, configurable
parameters, and integration with the Wisecow Kubernetes
deployment demonstrate practical DevOps monitoring and
automation capabilities.

---

**Developed by Aditya Dutta**

AccuKnox DevOps Trainee Practical Assessment
