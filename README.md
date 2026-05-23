#  Datadog + Kubernetes + Flask Monitoring Mini Project

End-to-end Observability & Monitoring mini project built using **Python Flask, Docker, Kubernetes, Helm, and Datadog** on **macOS**.

This project demonstrates how to deploy an application, instrument monitoring, generate application traffic, and observe metrics, logs, traces, latency, and failures.

---

# Project Objective

The goal of this project is to implement a real-world monitoring setup covering:

- Infrastructure Monitoring
- Kubernetes Monitoring
- Application Performance Monitoring (APM)
- Logs Collection
- Metrics Collection
- Traffic Simulation
- Error & Latency Monitoring

---

#  Tech Stack

| Tool | Purpose |
|------|------|
| Python Flask | Sample Application |
| Docker | Containerization |
| Kubernetes | Container Orchestration |
| Helm | Package Management |
| Datadog | Monitoring & Observability |
| macOS + Docker Desktop | Local Environment |

---

#  Architecture

```text
Flask Application
       ↓
Docker Container
       ↓
Kubernetes Deployment
       ↓
Datadog Agent (Helm Install)
       ↓
Datadog Platform

 ├── Infrastructure Metrics
 ├── Kubernetes Monitoring
 ├── Logs
 ├── APM Traces
 └── Dashboards & Alerts
```

---

#  Project Structure

```text
flask-monitor-demo/
│── app.py
│── Dockerfile
│── deployment.yaml
│── service.yaml
│── requirements.txt
│── README.md
```

---

#  Flask Application

The Flask application contains endpoints to simulate real application behaviour.

### Endpoints

| Endpoint | Purpose |
|------|------|
| `/` | Healthy endpoint |
| `/slow` | Slow API simulation |
| `/error` | Failure / 500 error simulation |

Example:

```python
@app.route("/")
def home():
    return "Application Running"

@app.route("/slow")
def slow():
    time.sleep(5)
    return "Slow API"

@app.route("/error")
def error():
    raise Exception("Simulated failure")
```

---

#  Docker Setup

### Build Docker Image

```bash
docker build -t flask-dd-demo .
```

### Verify Image

```bash
docker images
```

---

#  Kubernetes Deployment

### Deploy Application

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### Verify Deployment

```bash
kubectl get deployments
kubectl get pods
kubectl get svc
```

### Port Forward

```bash
kubectl port-forward service/flask-service 5050:80
```

---

#  Datadog Installation using Helm

Create namespace:

```bash
kubectl create namespace datadog
```

Install Datadog:

```bash
helm install datadog-agent datadog/datadog \
--set datadog.apiKey=YOUR_API_KEY \
--set datadog.site="datadoghq.com" \
-n datadog
```

Verify:

```bash
kubectl get pods -n datadog
```

---

#  Generate Monitoring Traffic

Traffic generation used for producing monitoring data.

Run:

```bash
while true
do
curl http://localhost:5050
curl http://localhost:5050/slow
curl http://localhost:5050/error
sleep 2
done
```

This simulates:

 Normal Traffic

 Slow Requests / Latency

 Application Failures

---

#  Monitoring Areas Covered

### Infrastructure Monitoring

- CPU Usage
- Memory Usage
- Container Health
- Node Monitoring

### Kubernetes Monitoring

- Pods
- Deployments
- Services
- Namespaces
- Cluster Overview

### APM Monitoring

- Request Traces
- Response Latency
- Error Rate
- Service Visibility

### Logs Monitoring

- Application Logs
- Error Logs
- Container Logs

---

#  Learning Outcomes

Through this project, I gained hands-on experience with:

- Docker Containerization
- Kubernetes Deployment & Services
- Helm Package Installation
- Datadog Agent Configuration
- Monitoring Architecture
- APM Concepts
- Log Collection
- Metrics Collection
- Observability Pipeline Concepts
- Troubleshooting Kubernetes Monitoring Issues

---

#  Challenges & Troubleshooting

Worked through several practical issues including:

- Datadog Agent readiness failures
- Kubernetes monitoring configuration
- Local Docker Desktop Kubernetes setup
- Flask dependency issues
- Port conflicts on macOS
- Helm installation troubleshooting
- Monitoring data visibility issues

---

#  Future Improvements

- Add Dashboards
- Configure Alerts & Monitors
- Integrate CI/CD Pipeline
- Deploy on AKS / Cloud Kubernetes
- Add Terraform / Infrastructure as Code

---

# ‍ Author

**Arpita Nandi**

Learning | DevOps | SRE | Observability | Monitoring

---

#If you found this useful

Feel free to star the repository.
