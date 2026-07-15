"""Cognitive operating system tables

Revision ID: 007_cognitive_operating_system
Revises: 006_autonomous_intelligence
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "007_cognitive_operating_system"
down_revision: Union[str, None] = "006_autonomous_intelligence"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Agent tasks
    op.create_table(
        "agent_tasks",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("task_type", sa.String(100)),
        sa.Column("status", sa.String(20)),
        sa.Column("parameters", sa.JSON, nullable=True),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Agent messages
    op.create_table(
        "agent_messages",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("sender", sa.String(36)),
        sa.Column("receiver", sa.String(36)),
        sa.Column("task", sa.String(255)),
        sa.Column("context", sa.JSON, nullable=True),
        sa.Column("priority", sa.String(20)),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Agent memory
    op.create_table(
        "agent_memory",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("memory_type", sa.String(50)),
        sa.Column("content", sa.JSON),
        sa.Column("importance", sa.Float, default=0.5),
        sa.Column("access_count", sa.Integer, default=0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("last_accessed", sa.DateTime(timezone=True)),
    )

    # Cognitive contexts
    op.create_table(
        "cognitive_contexts",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("goals", sa.JSON, nullable=True),
        sa.Column("current_activity", sa.String(100)),
        sa.Column("cognitive_state", sa.JSON, nullable=True),
        sa.Column("historical_patterns", sa.JSON, nullable=True),
        sa.Column("session_start", sa.DateTime(timezone=True)),
        sa.Column("updated_at", sa.DateTime(timezone=True)),
    )

    # Memory embeddings
    op.create_table(
        "memory_embeddings",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("memory_id", sa.String(36)),
        sa.Column("embedding", sa.JSON),
        sa.Column("content_hash", sa.String(64)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Multimodal events
    op.create_table(
        "multimodal_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("modality", sa.String(50)),
        sa.Column("event_type", sa.String(100)),
        sa.Column("data", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Predictions (extended)
    op.create_table(
        "cognitive_predictions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("prediction_type", sa.String(100)),
        sa.Column("predicted_value", sa.Float),
        sa.Column("confidence", sa.Float),
        sa.Column("factors", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Governance policies
    op.create_table(
        "governance_policies",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("rules", sa.JSON),
        sa.Column("enabled", sa.Boolean, default=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Compliance events
    op.create_table(
        "compliance_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("policy_id", sa.String(36)),
        sa.Column("action", sa.JSON),
        sa.Column("compliant", sa.Boolean),
        sa.Column("issues", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Experiments generated
    op.create_table(
        "experiments_generated",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("hypothesis", sa.Text),
        sa.Column("design", sa.JSON),
        sa.Column("status", sa.String(20)),
        sa.Column("results", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_agent_tasks_agent", "agent_tasks", ["agent_id"])
    op.create_index("ix_agent_messages_sender", "agent_messages", ["sender"])
    op.create_index("ix_agent_messages_receiver", "agent_messages", ["receiver"])
    op.create_index("ix_agent_memory_agent", "agent_memory", ["agent_id"])
    op.create_index("ix_cognitive_contexts_user", "cognitive_contexts", ["user_id"])
    op.create_index("ix_multimodal_events_user", "multimodal_events", ["user_id"])
    op.create_index("ix_cognitive_predictions_user", "cognitive_predictions", ["user_id"])


def downgrade() -> None:
    op.drop_table("experiments_generated")
    op.drop_table("compliance_events")
    op.drop_table("governance_policies")
    op.drop_table("cognitive_predictions")
    op.drop_table("multimodal_events")
    op.drop_table("memory_embeddings")
    op.drop_table("cognitive_contexts")
    op.drop_table("agent_memory")
    op.drop_table("agent_messages")
    op.drop_table("agent_tasks")
