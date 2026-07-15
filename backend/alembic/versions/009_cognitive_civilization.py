"""Cognitive civilization tables

Revision ID: 009_cognitive_civilization
Revises: 008_autonomous_intelligence_network
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "009_cognitive_civilization"
down_revision: Union[str, None] = "008_autonomous_intelligence_network"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Personal AI profiles
    op.create_table(
        "personal_ai_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("relationship_days", sa.Integer, default=0),
        sa.Column("total_interactions", sa.Integer, default=0),
        sa.Column("goals", sa.JSON, nullable=True),
        sa.Column("preferences", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Life OS states
    op.create_table(
        "life_os_states",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("learning_goals", sa.JSON, nullable=True),
        sa.Column("productivity_metrics", sa.JSON, nullable=True),
        sa.Column("knowledge_base", sa.JSON, nullable=True),
        sa.Column("habits", sa.JSON, nullable=True),
        sa.Column("decisions", sa.JSON, nullable=True),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Collaboration sessions
    op.create_table(
        "collaboration_sessions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("team_id", sa.String(36)),
        sa.Column("participants", sa.JSON),
        sa.Column("tasks", sa.JSON, nullable=True),
        sa.Column("outcome", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Team intelligence
    op.create_table(
        "team_intelligence",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("team_id", sa.String(36), unique=True),
        sa.Column("collective_skills", sa.JSON),
        sa.Column("collaboration_score", sa.Float, default=0.0),
        sa.Column("productivity_metrics", sa.JSON, nullable=True),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Agent marketplace
    op.create_table(
        "agent_marketplace",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("category", sa.String(100)),
        sa.Column("author", sa.String(255)),
        sa.Column("version", sa.String(50)),
        sa.Column("quality_score", sa.Float, default=0.0),
        sa.Column("usage_count", sa.Integer, default=0),
        sa.Column("listed_at", sa.DateTime(timezone=True)),
    )

    # Agent capabilities
    op.create_table(
        "agent_capabilities",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("capability_name", sa.String(255)),
        sa.Column("capability_type", sa.String(50)),
        sa.Column("quality_score", sa.Float, default=0.0),
        sa.Column("reliability_score", sa.Float, default=0.0),
        sa.Column("cost_per_use", sa.Float, default=0.0),
        sa.Column("registered_at", sa.DateTime(timezone=True)),
    )

    # Knowledge assets
    op.create_table(
        "knowledge_assets",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("title", sa.String(255)),
        sa.Column("contributor_id", sa.String(36)),
        sa.Column("category", sa.String(100)),
        sa.Column("value_score", sa.Float, default=0.0),
        sa.Column("adoption_count", sa.Integer, default=0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Expertise profiles
    op.create_table(
        "expertise_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("skills", sa.JSON),
        sa.Column("reputation", sa.Float, default=0.0),
        sa.Column("contributions", sa.Integer, default=0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence requests
    op.create_table(
        "intelligence_requests",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("request_type", sa.String(50)),
        sa.Column("query", sa.Text),
        sa.Column("source", sa.String(100)),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # AI identity
    op.create_table(
        "ai_identity",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("identity_type", sa.String(50)),
        sa.Column("permissions", sa.JSON),
        sa.Column("reputation_score", sa.Float, default=0.5),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Trust scores
    op.create_table(
        "trust_scores",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("entity_id", sa.String(36)),
        sa.Column("entity_type", sa.String(50)),
        sa.Column("reliability", sa.Float, default=0.5),
        sa.Column("accuracy", sa.Float, default=0.5),
        sa.Column("safety", sa.Float, default=1.0),
        sa.Column("overall", sa.Float, default=0.5),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Evolution events
    op.create_table(
        "evolution_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("event_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("phase", sa.String(50)),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_personal_ai_user", "personal_ai_profiles", ["user_id"])
    op.create_index("ix_life_os_user", "life_os_states", ["user_id"])
    op.create_index("ix_collaboration_team", "collaboration_sessions", ["team_id"])
    op.create_index("ix_agent_marketplace_category", "agent_marketplace", ["category"])
    op.create_index("ix_knowledge_assets_category", "knowledge_assets", ["category"])
    op.create_index("ix_expertise_user", "expertise_profiles", ["user_id"])
    op.create_index("ix_intelligence_requests_type", "intelligence_requests", ["request_type"])
    op.create_index("ix_trust_scores_entity", "trust_scores", ["entity_id"])
    op.create_index("ix_evolution_events_type", "evolution_events", ["event_type"])


def downgrade() -> None:
    op.drop_table("evolution_events")
    op.drop_table("trust_scores")
    op.drop_table("ai_identity")
    op.drop_table("intelligence_requests")
    op.drop_table("expertise_profiles")
    op.drop_table("knowledge_assets")
    op.drop_table("agent_capabilities")
    op.drop_table("agent_marketplace")
    op.drop_table("team_intelligence")
    op.drop_table("collaboration_sessions")
    op.drop_table("life_os_states")
    op.drop_table("personal_ai_profiles")
