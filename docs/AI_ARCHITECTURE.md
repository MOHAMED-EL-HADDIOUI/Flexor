# Flexor AI Architecture

## Overview

Flexor's AI Intelligence Infrastructure provides adaptive cognitive training through modular, interconnected engines. The system learns from users, adapts challenges, generates insights, and continuously improves recommendations.

## Module Structure

```
backend/app/ai/
├── cognitive_profile/    # 14-dimension cognitive profiling
├── challenge_engine/     # Adaptive challenge selection
├── scoring_engine/       # Multi-factor fitness scoring
├── evaluation_engine/    # AI-powered answer evaluation
├── coach_engine/         # Conversational AI coaching
├── memory_engine/        # Long-term user memory
├── prediction_engine/    # Performance forecasting
├── recommendation_engine/# Personalized learning paths
└── analytics_engine/     # Reports, decay detection, retention
```

## Data Flow

1. **User completes challenge** → Evaluation engine scores answer
2. **Score recorded** → Cognitive profile updated (14 dimensions)
3. **Profile analyzed** → Decay detection, fitness calculation
4. **Next challenge recommended** → Adaptive engine selects based on profile
5. **Coach provides guidance** → Uses profile context + memory
6. **Predictions generated** → Score, streak risk, burnout risk
7. **Reports created** → Weekly/monthly insights

## Cognitive Dimensions (14)

| Dimension | Description |
|-----------|-------------|
| logical_reasoning | Problem-solving, deduction |
| critical_thinking | Analysis, evaluation |
| memory | Recall, working memory |
| coding | Programming, debugging |
| writing | Clarity, structure |
| communication | Expression, explanation |
| decision_making | Choice, trade-offs |
| creativity | Innovation, originality |
| systems_thinking | Architecture, scalability |
| learning_speed | Acquisition rate |
| focus | Attention, concentration |
| consistency | Regularity, streaks |
| confidence | Independence, assurance |
| mathematics | Numerical reasoning |

## AI Providers

The evaluation engine supports multiple AI providers with automatic fallback:

1. **NVIDIA NIM** (default) - OpenAI-compatible API
2. **OpenAI** - GPT-4o-mini
3. **Gemini** - Google's models
4. **Local** - Algorithmic fallback (no API key required)

## Key Algorithms

### Cognitive Profile Update
- Exponential Moving Average (EMA) with learning rate 0.15
- Confidence intervals shrink with more data
- Trend detection: improving/stable/declining

### Adaptive Challenge Selection
- Weakness priority (60%)
- Difficulty appropriateness (20%)
- Novelty bonus (10%)
- Spacing effect (10%)

### Skill Decay Detection
- Ebbinghaus forgetting curve: retention = e^(-0.05 * days)
- Priority 1-5 based on retention thresholds
- Review recommended when retention < 70%

### Cognitive Fitness Score
9 weighted factors:
- Completion rate (15%)
- Accuracy (20%)
- Consistency (15%)
- Difficulty (10%)
- Improvement (10%)
- Retention (10%)
- Time efficiency (10%)
- Diversity (5%)
- Confidence (5%)

## Database Tables

| Table | Purpose |
|-------|---------|
| cognitive_profiles | User profile metadata |
| cognitive_dimension_scores | 14 dimension scores per user |
| skill_decay | Decay tracking per dimension |
| learning_paths | Personalized learning programs |
| predictions | Stored predictions |
| user_memories | Long-term user memory |
| conversations | Coach conversation threads |
| conversation_messages | Coach message history |

## API Endpoints

### Intelligence API (`/api/v1/intelligence`)
- `GET /profile` - Full cognitive profile
- `GET /dimensions` - Dimension summary
- `GET /next-challenge` - Adaptive recommendation
- `GET /fitness?period=` - Fitness score
- `GET /fitness/history?days=` - Fitness history
- `GET /decay` - Skill decay analysis
- `GET /decay/alerts` - Actionable alerts
- `GET /decay/forecast?days=` - Retention forecast
- `GET /predictions` - All predictions
- `GET /predictions/growth/{dim}` - Per-dimension growth
- `GET /learning-paths` - User's paths
- `GET /learning-paths/recommended` - Recommendations
- `POST /learning-paths/{key}` - Create path
- `GET /reports/weekly` - Weekly report
- `GET /reports/monthly` - Monthly report

### Coach API (`/api/v1/coach`)
- `POST /message` - Send message (stateless)
- `POST /conversations` - Create conversation
- `GET /conversations` - List conversations
- `GET /conversations/{id}/messages` - Get history
- `POST /conversations/{id}/message` - Send with context

## Future ML Roadmap

1. **Phase 1**: Statistical models (current - EMA, weighted scoring)
2. **Phase 2**: Time series forecasting (ARIMA, Prophet)
3. **Phase 3**: Collaborative filtering (user similarity)
4. **Phase 4**: Deep learning (LSTM for sequence prediction)
5. **Phase 5**: Reinforcement learning (challenge selection optimization)
