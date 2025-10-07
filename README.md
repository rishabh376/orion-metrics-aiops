# Orion Metrics: An AI-Powered, Autonomous Cloud-Native Platform

 <!-- Replace with a real diagram -->

**Orion Metrics** is a production-ready, event-driven analytics platform built on a modern DevSecOps foundation. It serves as a comprehensive blueprint for deploying, managing, and operating microservices on Kubernetes with a high degree of automation and AI-powered intelligence.

This project is designed to be fully autonomous, from AI-assisted code reviews in pull requests to an AIOps agent that performs self-healing in production. It is built with a **$0 investment** philosophy, leveraging open-source technologies and the free tiers of cloud services.

## ✨ Core Features

- **Infrastructure as Code (IaC):** Fully modular and reusable infrastructure defined with **Terraform**, provisioning a VNet, Azure Key Vault, ACR, and an AKS cluster.
- **Microservices Architecture:** Three distinct Python services (`event-ingestor`, `metrics-exporter`, `aiops-operator`), each containerized with **Docker**.
- **Kubernetes Orchestration:** All services are deployed and managed on **Azure Kubernetes Service (AKS)** using **Helm** charts for repeatable deployments.
- **End-to-End CI/CD:** Automated build, vulnerability scanning (Trivy), and deployment pipelines managed by **Azure DevOps**.
- **Full-Stack Observability:** Real-time metrics collection with **Prometheus**, visualization with **Grafana**, and log aggregation with **Loki**.
- **Agentic AI Code Guardian:** A **GitHub Action** that uses an LLM to automatically review code in pull requests, catching bugs before they are merged.
- **Autonomous AIOps Operator:** An AI agent running inside Kubernetes that monitors the system, performs root cause analysis on anomalies, and executes self-healing actions like restarting faulty pods.

## 🚀 Tech Stack

- **Cloud:** Microsoft Azure
- **IaC:** Terraform
- **CI/CD:** Azure DevOps, GitHub Actions
- **Containerization:** Docker
- **Orchestration:** Azure Kubernetes Service (AKS), Helm
- **Application:** Python (Flask)
- **Observability:** Prometheus, Grafana, Loki
- **AI/LLM:** LangChain, Groq (for Llama 3 access)

## ⚙️ Getting Started

### Prerequisites

1.  Azure Account & Azure CLI
2.  Terraform CLI
3.  kubectl & Helm
4.  GitHub & Azure DevOps Accounts
5.  Groq Cloud API Key (for AI features)

### 1. Provision the Infrastructure

All infrastructure is managed by Terraform.

```bash
# Generate an SSH key pair for AKS node access
cd infrastructure
ssh-keygen -t rsa -b 4096 -f ./id_rsa

# Create a terraform.tfvars file with your configuration
# (see infrastructure/variables.tf for options)
# Example:
# prefix = "orion-dev"
# ssh_public_key_path = "./id_rsa.pub"
# aks_node_pools = { ... }

# Initialize and apply
terraform init
terraform apply