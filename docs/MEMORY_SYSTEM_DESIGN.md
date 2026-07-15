# Flexor v9 — Memory System Design

## Overview

Flexor v9 implements a human-inspired memory system with working, episodic, and semantic memory layers.

## Memory Architecture

```
┌─────────────────────────────────────┐
│         Working Memory              │
│    (Short-term context buffer)      │
├─────────────────────────────────────┤
│         Episodic Memory             │
│    (Interactions, achievements)     │
├─────────────────────────────────────┤
│         Semantic Memory             │
│    (Concepts, relationships)        │
├─────────────────────────────────────┤
│         Memory Retriever            │
│    (Vector search, hybrid)          │
└─────────────────────────────────────┘
```

## Working Memory

- **Purpose**: Short-term context buffer
- **Capacity**: 50 items
- **Eviction**: Importance-based
- **Categories**: any

## Episodic Memory

- **Purpose**: Store interactions, achievements, failures, learning moments
- **Types**: interaction, achievement, failure, learning_moment
- **Properties**: emotional_valence (-1 to 1), importance (0 to 1)
- **Retrieval**: By recency, importance, or type

## Semantic Memory

- **Purpose**: Store concepts, skills, knowledge relationships
- **Properties**: name, category, definition, relationships
- **Retrieval**: By category, query, or relationships

## Memory Retriever

- **Vector Search**: Cosine similarity on embeddings
- **Hybrid Retrieval**: Combine vector + keyword search
- **Relevance Scoring**: Importance × access_count × recency

## Integration

### With Cognitive Kernel
- Working memory provides current context
- Episodic memory informs decisions
- Semantic memory provides knowledge

### With AI Tutor
- Episodic memory tracks learning moments
- Semantic memory provides concept relationships
- Working memory maintains current topic

### With Personalization
- All memory types inform personalization
- Patterns emerge from episodic memory
- Preferences stored in semantic memory
