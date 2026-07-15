# Flexor v8 — Architecture Document

## System Overview

Flexor v8 is an Autonomous Cognitive Intelligence Platform with 10 major subsystems.

## Architecture Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    Presentation Layer                        │
│  Web App (18 pages) │ Desktop │ IDE │ Browser │ Mobile      │
├─────────────────────────────────────────────────────────────┤
│                    API Gateway Layer                         │
│  Auth │ Rate Limit │ Security │ Versioning │ RBAC           │
├─────────────────────────────────────────────────────────────┤
│                    Domain Layer                              │
│  Challenges │ Cognitive │ Coach │ Analytics │ Reports        │
├─────────────────────────────────────────────────────────────┤
│                    Intelligence Layer                        │
│  AI Engines │ Digital Twin │ Recommendations │ Knowledge     │
├─────────────────────────────────────────────────────────────┤
│                    Autonomous Layer                          │
│  Learning Loop │ Optimization │ Agents │ Personalization     │
├─────────────────────────────────────────────────────────────┤
│                    Experimentation Layer                     │
│  A/B Tests │ Feature Flags │ Benchmarks │ Validation        │
├─────────────────────────────────────────────────────────────┤
│                    Safety Layer                              │
│  Validation │ Filtering │ Monitoring │ Incidents             │
├─────────────────────────────────────────────────────────────┤
│                    MLOps Layer                               │
│  Registry │ Versioning │ Deployment │ Monitoring             │
├─────────────────────────────────────────────────────────────┤
│                    Data Layer                                │
│  PostgreSQL (37 tables) │ Redis │ Analytics │ Telemetry      │
└─────────────────────────────────────────────────────────────┘
```

## Database Schema (37 Tables)

### Core (13 tables)
users, oauth_accounts, organizations, teams, team_members, challenges, challenge_attempts, user_achievements, leaderboard_entries, user_stats, notifications, reports, audit_logs

### Intelligence (8 tables)
cognitive_profiles, cognitive_dimension_scores, skill_decay, learning_paths, predictions, conversations, conversation_messages, user_memories

### Telemetry (3 tables)
telemetry_events, activity_sessions, productivity_signals

### Experimentation (4 tables)
experiments, experiment_variants, experiment_assignments, experiment_events

### Autonomous (8 tables)
learning_events, recommendation_models, agent_sessions, agent_actions, knowledge_nodes, knowledge_edges, model_versions, safety_events

### System (1 table)
api_keys

## API Endpoints (50+)

### Core API (/api/v1)
- Auth, Challenges, Dashboard, Achievements, Leaderboard, Notifications, Organizations, Admin, Reports, Coach, Intelligence

### Cognitive API (/api/cognitive)
- Profile, Digital Twin, Progression, Predictions

### Recommendation API (/api/recommendations)
- Rankings, Contextual Bandits, Explanations

### Agent API (/api/agents)
- Coach, Research, Quality, Personalization agents

### Knowledge API (/api/knowledge)
- Graph, Skills, Learning Paths, Gaps

### Enterprise API (/api/enterprise)
- Organizations, Teams, Roles, Analytics

### Safety API (/api/safety)
- Validation, Incidents, Filtering

### MLOps API (/api/mlops)
- Registry, Versions, Deployment

### Research API (/api/research)
- Experiments, Reports, Datasets

## AI Capabilities

### 9 AI Engines
1. Cognitive Profile (14 dimensions)
2. Challenge Engine (adaptive selection)
3. Scoring Engine (9-factor fitness)
4. Evaluation Engine (AI-powered)
5. Coach Engine (Socratic method)
6. Memory Engine (long-term memory)
7. Prediction Engine (score/risk forecasting)
8. Recommendation Engine (learning paths)
9. Analytics Engine (reports/decay)

### 4 LLM Providers
- NVIDIA NIM, OpenAI, Ollama, Local fallback

### 4 Autonomous Agents
- Cognitive Coach, Research, Quality, Personalization

### Knowledge Graph
- Skill graph with prerequisites and dependencies

## Testing

### Backend Tests: 34
- Auth (6), Challenges (3), Dashboard (4), Evaluation (5), Scoring (2), AI (14)

### Target: 80+
- Add: Agent tests, Recommendation tests, Knowledge tests, Enterprise tests, Safety tests, MLOps tests

## Deployment

### Docker Compose (6 services)
- PostgreSQL 16, Redis 7, Backend, Celery Worker, Celery Beat, Frontend

### Scaling
- Horizontal: Multiple API instances, distributed workers
- Vertical: Database connection pooling, Redis caching
- Geographic: Multi-region ready

## Security

- JWT authentication
- API key support
- Rate limiting
- Security headers
- RBAC (5 roles)
- Privacy framework (7 consent types)
- Data export/deletion

## Observability

- Structured JSON logging
- Prometheus metrics
- Health/readiness/liveness endpoints
- AI observatory (interaction tracking)
- Safety incident tracking
