# Flexor Technical Architecture — Cognitive Operating System

## System Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    Presentation Layer                        │
│  Web App │ Desktop App │ IDE Plugins │ Browser Extensions   │
├─────────────────────────────────────────────────────────────┤
│                    Integration Layer                         │
│  Telemetry Collector │ AI Client Proxy │ Sync Engine        │
├─────────────────────────────────────────────────────────────┤
│                    Intelligence Layer                        │
│  Cognitive Profile │ Knowledge Graph │ Timeline Generator   │
├─────────────────────────────────────────────────────────────┤
│                    AI Layer                                  │
│  LLM Abstraction │ Evaluation Engine │ Coach Engine         │
├─────────────────────────────────────────────────────────────┤
│                    Privacy Layer                             │
│  Consent Manager │ Data Exporter │ Data Deleter             │
├─────────────────────────────────────────────────────────────┤
│                    Data Layer                                │
│  PostgreSQL │ Redis │ Local SQLite │ Telemetry Buffer       │
└─────────────────────────────────────────────────────────────┘
```

## Data Model

### Core Entities
- **User** — Account and preferences
- **Challenge** — Cognitive challenges
- **Attempt** — User attempts with scores
- **CognitiveProfile** — 14-dimension profile
- **KnowledgeGraph** — Skills, connections, learning

### Telemetry Entities
- **TelemetryEvent** — Raw events from sources
- **ActivitySession** — Aggregated sessions
- **ProductivitySignal** — Derived signals

### Privacy Entities
- **Consent** — User consent settings
- **AuditLog** — Activity audit trail

## Integration Points

### Desktop App
- System tray
- Background telemetry
- Offline-first sync
- Local storage

### IDE Plugins
- VS Code extension
- JetBrains plugin
- Visual Studio extension
- Activity detection

### Browser Extensions
- Chrome extension
- Edge extension
- Activity tracking

### AI Clients
- ChatGPT integration
- Claude integration
- Copilot integration
- Usage tracking

## Privacy Architecture

```
User Device → Local Processing → Consent Check → Cloud Sync
     ↓              ↓                  ↓              ↓
Raw Data      Analysis         Approval Only    Anonymized
```

### Principles
1. Local-first processing
2. Explicit consent for each data type
3. Granular permissions
4. Data ownership
5. Right to deletion

## Scalability

### Horizontal
- Stateless API servers
- Distributed workers
- CDN for static assets

### Vertical
- Database sharding
- GPU for local LLM
- Memory for knowledge graph

### Geographic
- Multi-region deployment
- Edge computing
- Local data residency
