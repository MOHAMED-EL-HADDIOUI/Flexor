"""Autonomous intelligence network tables

Revision ID: 008_autonomous_intelligence_network
Revises: 007_cognitive_operating_system
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "008_autonomous_intelligence_network"
down_revision: Union[str, None] = "007_cognitive_operating_system"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Cognitive twins
    op.create_table(
        "cognitive_twins",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("personality", sa.JSON),
        sa.Column("cognitive_profile", sa.JSON),
        sa.Column("learning_style", sa.String(50)),
        sa.Column("motivation_type", sa.String(50)),
        sa.Column("adaptation_rate", sa.Float, default=0.1),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Twin evolution events
    op.create_table(
        "twin_evolution_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("twin_id", sa.String(36), sa.ForeignKey("cognitive_twins.id")),
        sa.Column("event_type", sa.String(100)),
        sa.Column("changes", sa.JSON),
        sa.Column("personality_snapshot", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Agent registry
    op.create_table(
        "agent_registry",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("reputation_score", sa.Float, default=0.5),
        sa.Column("tasks_completed", sa.Integer, default=0),
        sa.Column("success_rate", sa.Float, default=1.0),
        sa.Column("status", sa.String(20)),
        sa.Column("registered_at", sa.DateTime(timezone=True)),
    )

    # Agent scores
    op.create_table(
        "agent_scores",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36), sa.ForeignKey("agent_registry.id")),
        sa.Column("metric", sa.String(100)),
        sa.Column("value", sa.Float),
        sa.Column("timestamp", sa.DateTime(timezone=True)),
    )

    # Knowledge entities
    op.create_table(
        "knowledge_entities",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("source", sa.String(50)),
        sa.Column("content", sa.JSON),
        sa.Column("confidence", sa.Float, default=0.8),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Knowledge relations
    op.create_table(
        "knowledge_relations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("source_id", sa.String(36), sa.ForeignKey("knowledge_entities.id")),
        sa.Column("target_id", sa.String(36), sa.ForeignKey("knowledge_entities.id")),
        sa.Column("relationship_type", sa.String(50)),
        sa.Column("weight", sa.Float, default=1.0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Product insights
    op.create_table(
        "product_insights",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("insight_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("severity", sa.String(20)),
        sa.Column("user_id", sa.String(36), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Simulations
    op.create_table(
        "simulations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), nullable=True),
        sa.Column("strategy", sa.JSON),
        sa.Column("predicted_outcome", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Research discoveries
    op.create_table(
        "research_discoveries",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("discovery_type", sa.String(100)),
        sa.Column("finding", sa.Text),
        sa.Column("evidence", sa.Text),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Alignment events
    op.create_table(
        "alignment_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("event_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("severity", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Autonomous actions
    op.create_table(
        "autonomous_actions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("action_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("permitted", sa.Boolean),
        sa.Column("risk_level", sa.String(20)),
        sa.Column("issues", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_cognitive_twins_user", "cognitive_twins", ["user_id"])
    op.create_index("ix_twin_evolution_twin", "twin_evolution_events", ["twin_id"])
    op.create_index("ix_agent_registry_status", "agent_registry", ["status"])
    op.create_index("ix_knowledge_entities_source", "knowledge_entities", ["source"])
    op.create_index("ix_knowledge_relations_source", "knowledge_relations", ["source_id"])
    op.create_index("ix_simulations_user", "simulations", ["user_id"])
    op.create_index("ix_alignment_events_agent", "alignment_events", ["agent_id"])


def downgrade() -> None:
    op.drop_table("autonomous_actions")
    op.drop_table("alignment_events")
    op.drop_table("research_discoveries")
    op.drop_table("simulations")
    op.drop_table("product_insights")
    op.drop_table("knowledge_relations")
    op.drop_table("knowledge_entities")
    op.drop_table("agent_scores")
    op.drop_table("agent_registry")
    op.drop_table("twin_evolution_events")
    op.drop_table("cognitive_twins")
