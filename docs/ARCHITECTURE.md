# Flexor Architecture

## System Overview

Flexor is a **cognitive fitness platform** that evolved into a full **Enterprise AI Operating System** across 14+ versions (v1.0 → v2.4).

### Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15, React 19, TypeScript, Tailwind CSS, shadcn/ui, Recharts, Framer Motion, Zustand, React Query |
| Backend | Python 3.11+, FastAPI, SQLAlchemy, Alembic, Pydantic v2 |
| Database | PostgreSQL 16, Redis 7 |
| Auth | NextAuth.js (OAuth) + backend JWT (access 15min, refresh 7d) |
| AI | Multi-provider abstraction (OpenAI, Anthropic, Google, Mistral, DeepSeek, Ollama, vLLM) + algorithmic fallback |
| Background | Celery + Redis |
| Deployment | Docker Compose, Kubernetes |

## Module Architecture

```
backend/app/
├── api/v1/              # FastAPI route aggregation
├── models/              # SQLAlchemy ORM models
├── schemas/             # Pydantic request/response schemas
├── services/            # Business logic services
├── ai/                  # AI engine package
├── industries/          # Industry framework
├── domain_knowledge/    # Domain ontologies
├── vertical_agents/     # Industry-specific AI agents
├── compliance_packs/    # Compliance frameworks
├── industry_twins/      # Sector digital twins
├── industry_analytics/  # Domain analytics
├── industry_marketplace/# Industry solutions
├── software_architecture/ # Architecture designer
├── software_engineering/ # Dev team AI
├── code_generation/     # Code generation
├── testing_ai/          # Test generation
├── devsecops/           # CI/CD pipeline generation
├── code_review/         # Code review engine
├── engineering_metrics/ # DORA metrics
├── pair_programming/    # Pair programming assistant
├── platform_engineering/# IDP
├── cloud_operations/    # Multi-cloud management
├── infrastructure_ai/   # IaC generation
├── gitops/              # GitOps controller
├── sre/                 # SRE engine
├── observability_ai/    # Observability intelligence
├── finops/              # Cost optimization
├── secops/              # Security operations
├── business_os/         # Business operating system
├── revenue_intelligence/# Revenue AI
├── customer_success/    # Customer success platform
├── finance_operations/  # Finance intelligence
├── human_capital/       # Workforce intelligence
├── supply_chain/        # Supply chain intelligence
├── executive_ai/        # Executive copilot
└── process_intelligence/# Process mining
```

## Request Flow

```
Client → Next.js → FastAPI → Service Layer → AI Provider / Database → Response
```

## AI Pipeline

```
Request → Provider Selection → Prompt Construction → LLM Call → Response Parsing → Guardrails → Output
```

## Database Architecture

- 14 migrations (001-014)
- 145+ tables
- Core: users, challenges, attempts, achievements, stats
- Intelligence: cognitive_profiles, dimensions, decay, predictions, memories
- Enterprise: organizations, teams, workflows, automations
- Data: datasets, pipelines, lineage, quality

## Deployment Architecture

```
Docker Compose: PostgreSQL + Redis + Backend (port 8000) + Frontend (port 3000)
Kubernetes: Deployment + Service + ConfigMap + Secret + Ingress
```
