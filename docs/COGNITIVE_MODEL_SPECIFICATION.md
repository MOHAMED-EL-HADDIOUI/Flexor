# Flexor v8 — Cognitive Model Specification

## Overview

Flexor v8 introduces a Cognitive Digital Twin — a personalized cognitive model for every user that tracks abilities, predicts performance, and adapts training in real-time.

## Cognitive Dimensions (14)

| Dimension | Description | Update Method |
|-----------|-------------|---------------|
| logical_reasoning | Problem-solving, deduction | Challenge attempts |
| critical_thinking | Analysis, evaluation | Challenge attempts |
| memory | Recall, working memory | Challenge attempts |
| coding | Programming, debugging | Challenge attempts |
| writing | Clarity, structure | Challenge attempts |
| communication | Expression, explanation | Challenge attempts |
| decision_making | Choice, trade-offs | Challenge attempts |
| creativity | Innovation, originality | Challenge attempts |
| systems_thinking | Architecture, scalability | Challenge attempts |
| learning_speed | Acquisition rate | Performance analysis |
| focus | Attention, concentration | Telemetry analysis |
| consistency | Regularity, streaks | Activity tracking |
| confidence | Independence, assurance | AI usage tracking |
| mathematics | Numerical reasoning | Challenge attempts |

## Cognitive State Model

```python
@dataclass
class CognitiveState:
    attention: float = 50.0      # 0-100
    memory: float = 50.0         # 0-100
    reasoning: float = 50.0      # 0-100
    learning_speed: float = 1.0  # 0.1-3.0
    difficulty_adaptation: float = 0.5  # 0-1
    fatigue: float = 0.0         # 0-1
    improvement_trajectory: float = 0.0  # -10 to +10
```

## Update Rules

### Score Update (EMA)
```
new_score = old_score * 0.85 + attempt_score * 0.15
```

### Learning Speed
```
if score > 80: learning_speed += 0.05
if score < 40: learning_speed -= 0.05
learning_speed = clamp(0.1, 3.0, learning_speed)
```

### Difficulty Adaptation
```
efficiency = time_limit / max(time_taken, 1)
difficulty_adaptation = difficulty_adaptation * 0.9 + efficiency * 0.1
```

## Predictions

### Performance Prediction
```
predicted_score = overall_average + trajectory * 7
confidence = clamp(0.3, 0.9, 1 - fatigue)
```

### Decay Prediction
```
retention = e^(-0.05 * days_since_practice)
predicted_score = current_score * retention
```

### Plateau Detection
```
if abs(recent_avg - older_avg) < 2:
    plateau = True
```

## Personalization

### User Preferences
- Preferred difficulty (easy/medium/hard/expert)
- Preferred category (coding/writing/etc.)
- Preferred length (short/medium/long)
- Learning cadence (daily/frequent/weekly/occasional)
- Coaching style (socratic/direct/gentle)

### Adaptation Rules
- If score < 30: suggest easier challenges
- If score > 85: suggest harder challenges
- If declining trend: suggest review
- If plateau: suggest variety
