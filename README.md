# GCA — Global Cybersecurity Agency (Autonomous AI Offensive Security & Bug Hunting Platform)

GCA is a production-ready, AI-powered cybersecurity and continuous autonomous bug-hunting SaaS platform designed for enterprise attack surface management, automated reconnaissance, vulnerability triage, and CVSS-scored executive reporting.

## Architecture & Core Modules
- **Autonomous Recon Engine (`recon_agent.py`)**: Multi-source subdomain enumeration, active HTTP probing, technology fingerprinting, and port/service discovery.
- **AI Vulnerability Triage & Exploit Analysis (`vuln_triage_agent.py`)**: Automated vulnerability classification, false-positive filtering, CVSS v3.1 scoring, and remediation code generation.
- **Continuous Bug Hunt Orchestrator (`orchestrator.py`)**: Asynchronous scan pipeline with scope enforcement (authorized targets only) and real-time finding deduplication.
- **Enterprise SaaS REST API (`main.py`)**: FastAPI backend with JWT authentication, API key management, target scope governance, and PDF/JSON report exports.
- **Command Center Dashboard (`frontend/index.html`)**: Real-time dark-mode SOC & Bug Bounty Operations UI with live scan telemetry, severity metrics, and one-click report export.

## Quick Start (Local & Docker)
```bash
git clone https://github.com/mit2411/GCA-AI-Cybersecurity.git
cd GCA-AI-Cybersecurity
docker-compose up --build
```
Access the Command Center at `http://localhost:8000`.

## Legal & Ethical Compliance
GCA enforces strict **Authorized Scope Verification**. All scans require verified domain ownership or explicit Bug Bounty program scope authorization (HackerOne, Intigriti, Bugcrowd).
