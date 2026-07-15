# Flexor 1.0 — Deployment Guide

## Prerequisites

- Docker 20.10+
- Docker Compose 2.0+
- PostgreSQL 16
- Redis 7
- Python 3.12
- Node.js 20

## Quick Start (Docker Compose)

```bash
# Clone repository
git clone https://github.com/flexor/flexor.git
cd flexor

# Configure environment
cp .env.example .env
# Edit .env with your settings

# Start production stack
docker compose -f docker-compose.prod.yml up -d

# Verify
curl http://localhost:8000/health
curl http://localhost:3000
```

## Manual Setup

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run build
npm start
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection | postgresql+asyncpg://flexor:flexor@localhost:5432/flexor |
| REDIS_URL | Redis connection | redis://localhost:6379/0 |
| JWT_SECRET_KEY | JWT signing key | (required) |
| NVIDIA_API_KEY | NVIDIA NIM API key | (optional) |
| OPENAI_API_KEY | OpenAI API key | (optional) |

## Kubernetes Deployment

```bash
# Apply manifests
kubectl apply -f deployment/kubernetes/backend.yaml
kubectl apply -f deployment/kubernetes/frontend.yaml

# Verify
kubectl get pods
kubectl get services
```

## Monitoring

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3001 (admin/admin)
- Loki: http://localhost:3100

## Troubleshooting

### Backend won't start
1. Check DATABASE_URL is correct
2. Run `alembic upgrade head`
3. Check Redis is running

### Frontend won't build
1. Delete `node_modules` and `package-lock.json`
2. Run `npm install`
3. Run `npm run build`

### Tests failing
1. Check test database exists
2. Run `alembic upgrade head` on test DB
3. Check environment variables
