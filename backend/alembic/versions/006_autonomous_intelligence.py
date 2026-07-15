"""Autonomous intelligence tables

Revision ID: 006_autonomous_intelligence
Revises: 005_experiments
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "006_autonomous_intelligence"
down_revision: Union[str, None] = "005_experiments"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Learning events
    op.create_table(
        "learning_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("event_type", sa.String(100)),
        sa.Column("metric_name", sa.String(100)),
        sa.Column("metric_value", sa.Float),
        sa.Column("context", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Recommendation models
    op.create_table(
        "recommendation_models",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("version", sa.String(50)),
        sa.Column("status", sa.String(20)),
        sa.Column("metrics", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Agent sessions
    op.create_table(
        "agent_sessions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_type", sa.String(50)),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("started_at", sa.DateTime(timezone=True)),
        sa.Column("ended_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("metadata", sa.JSON, nullable=True),
    )

    # Agent actions
    op.create_table(
        "agent_actions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("session_id", sa.String(36), sa.ForeignKey("agent_sessions.id")),
        sa.Column("action_type", sa.String(100)),
        sa.Column("target", sa.String(255)),
        sa.Column("parameters", sa.JSON, nullable=True),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Knowledge nodes
    op.create_table(
        "knowledge_nodes",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("node_type", sa.String(50)),
        sa.Column("label", sa.String(255)),
        sa.Column("properties", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Knowledge edges
    op.create_table(
        "knowledge_edges",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("source_id", sa.String(36), sa.ForeignKey("knowledge_nodes.id")),
        sa.Column("target_id", sa.String(36), sa.ForeignKey("knowledge_nodes.id")),
        sa.Column("relationship", sa.String(50)),
        sa.Column("weight", sa.Float, default=1.0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Model versions
    op.create_table(
        "model_versions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("version", sa.String(50)),
        sa.Column("status", sa.String(20)),
        sa.Column("metrics", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Safety events
    op.create_table(
        "safety_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("severity", sa.String(20)),
        sa.Column("category", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("context", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_learning_events_user", "learning_events", ["user_id"])
    op.create_index("ix_agent_sessions_user", "agent_sessions", ["user_id"])
    op.create_index("ix_agent_actions_session", "agent_actions", ["session_id"])
    op.create_index("ix_knowledge_nodes_type", "knowledge_nodes", ["node_type"])
    op.create_index("ix_knowledge_edges_source", "knowledge_edges", ["source_id"])
    op.create_index("ix_model_versions_name", "model_versions", ["name"])
    op.create_index("ix_safety_events_severity", "safety_events", ["severity"])


def downgrade() -> None:
    op.drop_table("safety_events")
    op.drop_table("model_versions")
    op.drop_table("knowledge_edges")
    op.drop_table("knowledge_nodes")
    op.drop_table("agent_actions")
    op.drop_table("agent_sessions")
    op.drop_table("recommendation_models")
    op.drop_table("learning_events")
