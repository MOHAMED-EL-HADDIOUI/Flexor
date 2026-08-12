<p align="center">
  <img src="frontend/public/logo.svg" alt="Flexor Logo" width="96" height="96" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/🧠-Flexor_3.0-blue?style=for-the-badge&labelColor=111827&color=3b82f6" alt="Flexor Logo" />
</p>

# Flexor 3.0 — Enterprise AI Operating System

![Version](https://img.shields.io/badge/version-3.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![Next.js](https://img.shields.io/badge/next.js-15-black)
![Tests](https://img.shields.io/badge/tests-33%2F34-brightgreen)

> **A gym for your brain** — Train and measure independent thinking via short "mental reps", counterbalancing AI over-reliance in knowledge workers.

---

## Links

| | |
|---|---|
| **GitHub** | [github.com/MOHAMED-EL-HADDIOUI/Flexor](https://github.com/MOHAMED-EL-HADDIOUI/Flexor.git) |
| **LinkedIn** | [Mohamed El Haddioui](https://www.linkedin.com/in/mohamed-el-haddioui-ba8ba8170/) |

---

## What is Flexor?

Flexor started as a cognitive fitness platform and evolved into a complete **Enterprise AI Operating System** spanning autonomous software engineering, platform operations, industry intelligence, and business automation.

### Key Capabilities

- **Cognitive Fitness** — Mental reps across 12 categories with AI evaluation
- **AI Coach** — Socratic-method coaching with long-term memory
- **Enterprise OS** — Digital twins, business processes, command center
- **Industry Intelligence** — 10 industries with domain knowledge, compliance, vertical agents
- **Autonomous SWE** — Architecture, code generation, testing, DevSecOps, code review
- **Platform Engineering** — IDP, cloud ops, GitOps, SRE, observability, FinOps, SecOps
- **Business Operations** — Revenue, customer success, finance, HR, supply chain, executive AI

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Next.js 15, React 19, TypeScript, Tailwind CSS, shadcn/ui, Recharts, Framer Motion |
| **Backend** | Python 3.11+, FastAPI, SQLAlchemy, Alembic, Pydantic v2 |
| **Database** | PostgreSQL 16, Redis 7 |
| **Auth** | NextAuth.js (OAuth) + JWT |
| **AI** | 7 providers (OpenAI, Anthropic, Google, Mistral, DeepSeek, Ollama, vLLM) |
| **Background** | Celery + Redis |
| **Deployment** | Docker Compose, Kubernetes |

---

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 16
- Redis 7

### Installation

```bash
# Clone
git clone https://github.com/MOHAMED-EL-HADDIOUI/Flexor.git
cd Flexor

# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
python -m uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev
```

### Docker

```bash
docker compose up -d
# Backend: http://localhost:8000
# Frontend: http://localhost:3000
```

### Kubernetes

```bash
kubectl apply -f k8s/
```

---

## Project Structure

```
Flexor/
├── backend/                 # FastAPI backend
│   ├── app/                 # 199 Python packages
│   ├── alembic/             # 14 database migrations
│   ├── tests/               # 34 test files
│   └── requirements.txt
├── frontend/                # Next.js frontend
│   ├── src/app/             # 102 pages
│   ├── src/components/      # Reusable components
│   └── package.json
├── docs/                    # Documentation
├── deployment/              # Deployment configs
├── .github/                 # GitHub Actions
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── ROADMAP.md
```

---

## Architecture Versions

| Version | Release | Focus |
|---------|---------|-------|
| v1.0 | Enterprise GA | Core platform |
| v1.1 | User Intelligence | Productivity, AI coach, knowledge |
| v1.2 | Team Collaboration | Projects, docs, calendar, integrations |
| v1.3 | Enterprise Intelligence | Analytics, forecasting, governance |
| v1.4 | AI Automation | Workflows, agents, orchestration |
| v1.5 | Developer Platform | Plugins, APIs, SDK, marketplace |
| v1.6 | Enterprise Data | Ingestion, ETL, catalog, vectors |
| v1.7 | LLMOps | Prompts, models, evaluation, guardrails |
| v1.8 | Agent Runtime | Execution, planning, jobs, approval |
| v1.9 | Distributed AI | Clusters, fleet, self-healing, compliance |
| v2.0 | Enterprise OS | Digital twin, BPM, knowledge brain, decisions |
| v2.1 | Industry Intelligence | 10 industries, compliance, vertical agents |
| v2.2 | Autonomous SWE | Architecture, code gen, testing, DevSecOps |
| v2.3 | Platform Engineering | IDP, cloud, GitOps, SRE, observability, FinOps |
| v2.4 | Business Operations | Revenue, CS, finance, HR, supply chain, exec AI |

---

## Metrics

| Metric | Value |
|--------|-------|
| Backend Modules | 199 |
| Frontend Pages | 102 |
| Database Tables | ~145 |
| Database Migrations | 14 |
| AI Providers | 7 |
| Industries Supported | 10 |
| Compliance Frameworks | 12+ |
| Backend Tests | 33/34 passing |

---

## AI Providers

Flexor supports 7 AI providers with automatic fallback:

1. **OpenAI** (GPT-4, GPT-3.5)
2. **Anthropic** (Claude)
3. **Google** (Gemini)
4. **Mistral**
5. **DeepSeek**
6. **Ollama** (local)
7. **vLLM** (self-hosted)

---

## License

MIT License — see [LICENSE](LICENSE)

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md)
