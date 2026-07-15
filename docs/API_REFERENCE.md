# Flexor 1.0 — API Reference

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

All protected endpoints require a Bearer token:

```
Authorization: Bearer <access_token>
```

## Endpoints

### Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /auth/register | Register new user |
| POST | /auth/login | Login |
| POST | /auth/refresh | Refresh token |
| GET | /auth/me | Get current user |

### Challenges

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /challenges | List challenges |
| GET | /challenges/daily | Get daily challenges |
| GET | /challenges/{id} | Get challenge detail |
| POST | /challenges/{id}/start | Start challenge |
| POST | /challenges/attempts/{id}/submit | Submit answer |
| GET | /challenges/attempts/{id} | Get attempt details |

### Intelligence

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /intelligence/profile | Get cognitive profile |
| GET | /intelligence/dimensions | Get dimension summary |
| GET | /intelligence/next-challenge | Get adaptive recommendation |
| GET | /intelligence/fitness | Get fitness score |
| GET | /intelligence/predictions | Get predictions |
| GET | /intelligence/learning-paths | Get learning paths |

### Coach

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /coach/message | Send message |
| POST | /coach/conversations | Create conversation |
| GET | /coach/conversations | List conversations |
| POST | /coach/conversations/{id}/message | Send to conversation |

### Dashboard

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /dashboard/overview | Dashboard overview |
| GET | /dashboard/radar | Radar chart data |
| GET | /dashboard/trends | Trend data |
| GET | /dashboard/heatmap | Activity heatmap |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| GET | /health/ready | Readiness check |
| GET | /api/v1/metrics | API metrics |

## WebSocket

Connect to `ws://localhost:8000/ws/{client_id}` for real-time events.

## Rate Limiting

- 100 requests per minute per IP
- Headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`

## Error Responses

```json
{
  "detail": "Error message",
  "status_code": 400
}
```
