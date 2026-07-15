# Flexor v9 — Agent Architecture

## Overview

Flexor v9 implements a coordinated agent ecosystem with 4 specialized autonomous agents that collaborate through a message-based protocol.

## Agents

### 1. Cognitive Coach Agent
- **Purpose**: Daily plans, feedback, motivation
- **Capabilities**: plan_generation, feedback, motivation
- **Memory**: Interaction history, user progress

### 2. Research Agent
- **Purpose**: Experiment analysis, pattern detection, insights
- **Capabilities**: analysis, pattern_detection, insight_generation
- **Memory**: Experiment history, findings

### 3. Quality Agent
- **Purpose**: Output monitoring, regression detection
- **Capabilities**: monitoring, regression_detection, improvement_suggestions
- **Memory**: Issues, regressions

### 4. Personalization Agent
- **Purpose**: Experience optimization
- **Capabilities**: optimization, adaptation
- **Memory**: User preferences, adaptations

## Agent Message Protocol

```json
{
  "sender": "agent_id",
  "receiver": "agent_id",
  "task": "task_description",
  "context": {},
  "priority": "normal|high|urgent",
  "result": {},
  "confidence": 0.8
}
```

## Orchestration

### Agent Manager
- Lifecycle management
- Communication routing
- Task delegation

### Agent Planner
- Objective decomposition
- Agent selection
- Completion evaluation

### Agent Memory
- Long-term memory
- Semantic memory
- Episodic memory

## Communication Flow

```
User Request → Agent Manager → Planner → Select Agent → Execute → Return Result
                    ↓
              Message Queue → Agent Communication → Coordination
```

## Memory Types

### Long-term Memory
- Persistent across sessions
- High importance items

### Semantic Memory
- Concepts and relationships
- Knowledge graph

### Episodic Memory
- Interactions and events
- Emotional valence
