# Enterprise Cloud-Native GitOps Delivery Platform

![Kubernetes](https://img.shields.io/badge/kubernetes-%23326ce5.svg?style=flat&logo=kubernetes&logoColor=white)
![Helm](https://img.shields.io/badge/helm-%230F1689.svg?style=flat&logo=helm&logoColor=white)
![ArgoCD](https://img.shields.io/badge/ArgoCD-GitOps-orange.svg?style=flat&logo=argo&logoColor=white)
![Docker](https://img.shields.io/badge/docker-hardened-2496ED.svg)
![Python Flask](https://img.shields.io/badge/python-3.10-blue.svg)

An enterprise-grade, declarative **GitOps Continuous Delivery Platform** that automates containerized microservice deployments, zero-downtime rolling upgrades, and automated self-healing using **ArgoCD**, **Helm**, and **Kubernetes**.

---

## 🏗️ GitOps Architecture

```mermaid
graph TD
    A[👨‍💻 Developer Push / PR] -->|Git Commit| B[GitHub Repository - Single Source of Truth]

    subgraph Kubernetes Cluster
        C[🐙 ArgoCD Controller] -->|Watches Repo 24/7| B
        C -->|Detects Drift or New Commit| D[Declarative Reconciliation Engine]
        D -->|Renders & Applies| E[📦 Helm Engine / Manifests]

        subgraph Production Workloads
            E --> F[K8s Service LoadBalancer]
            F --> G[Pod 1: Web Portal v2.0.0]
            F --> H[Pod 2: Web Portal v2.0.0]
            F --> I[Pod 3: Web Portal v2.0.0]
        end
    end

    J[⚠️ Manual Sabotage / Outage] -.->|kubectl delete| G
    C -.->|Auto-Detects Drift & Self-Heals| G
```

## 🌟 Key Capabilities Implemented

* **Declarative GitOps Engine (ArgoCD):** Eliminates manual `kubectl` and `helm` executions. Git is established as the single, immutable source of truth.
* **Automated Self-Healing:** The cluster continuously detects configuration drift. If unauthorized changes or pod deletions occur, ArgoCD reconciles the cluster back to the Git state within seconds.
* **Parameterized Packaging (Helm):** Eliminates duplicate YAML manifests by abstracting environment variables, replica counts, and resource limits into configurable `values.yaml` profiles.
* **Zero-Downtime Rolling Upgrades:** Configured Kubernetes Liveness and Readiness probes to guarantee that traffic routes only to healthy pods during version promotions.
* **Security Hardened Containers:** Dockerized with an unprivileged system user (`appuser`, UID `10001`), minimizing the container attack surface.

## 🚀 Quickstart & Local Reproduction

### 1. Prerequisites

* Docker Engine
* `kubectl` CLI
* `helm` v3 CLI
* `kind` (Kubernetes in Docker)

### 2. Cluster Creation & Image Loading

```bash
kind create cluster --name gitops-cluster --config kind-config.yaml
docker build -t gitops-portal:1.0.0 .
kind load docker-image gitops-portal:1.0.0 --name gitops-cluster
```

### 3. Deploy via ArgoCD

```bash
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/v2.10.2/manifests/install.yaml
kubectl apply -f argocd/application.yaml
```

## 📄 Microservice API Specification

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Web UI Dashboard (shows live Pod Hostname, Version, and Environment) |
| `GET` | `/health` | Kubernetes Liveness & Readiness Probe Endpoint |
