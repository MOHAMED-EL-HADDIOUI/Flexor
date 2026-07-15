"""Civilization infrastructure tables

Revision ID: 014_civilization_infrastructure
Revises: 013_civilization_operating_system
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "014_civilization_infrastructure"
down_revision: Union[str, None] = "013_civilization_operating_system"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Intelligence snapshots
    op.create_table(
        "intelligence_snapshots",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("snapshot_type", sa.String(50)),
        sa.Column("data", sa.JSON),
        sa.Column("checksum", sa.String(64)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Legacy knowledge
    op.create_table(
        "legacy_knowledge",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("entry_type", sa.String(50)),
        sa.Column("content", sa.JSON),
        sa.Column("era", sa.String(50)),
        sa.Column("timestamp", sa.DateTime(timezone=True)),
    )

    # Institutions
    op.create_table(
        "institutions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("institution_type", sa.String(50)),
        sa.Column("agents", sa.JSON, nullable=True),
        sa.Column("goals", sa.JSON, nullable=True),
        sa.Column("metrics", sa.JSON, nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Institutional agents
    op.create_table(
        "institutional_agents",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("institution_id", sa.String(36), sa.ForeignKey("institutions.id")),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("role", sa.String(100)),
        sa.Column("permissions", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence protocols
    op.create_table(
        "intelligence_protocols",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("version", sa.String(50)),
        sa.Column("specification", sa.JSON),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Education profiles
    op.create_table(
        "education_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("skills", sa.JSON),
        sa.Column("learning_style", sa.String(50)),
        sa.Column("goals", sa.JSON, nullable=True),
        sa.Column("progress", sa.Float, default=0.0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Innovation projects
    op.create_table(
        "innovation_projects",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("title", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("stage", sa.String(50)),
        sa.Column("impact_score", sa.Float, default=0.0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Resource allocations v2
    op.create_table(
        "resource_allocations_v2",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("resource_type", sa.String(50)),
        sa.Column("capacity", sa.Float),
        sa.Column("utilization", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Trust network
    op.create_table(
        "trust_network",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("entity_id", sa.String(36)),
        sa.Column("entity_type", sa.String(50)),
        sa.Column("trust_score", sa.Float, default=0.5),
        sa.Column("interactions", sa.Integer, default=0),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Civilization operations
    op.create_table(
        "civilization_operations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("event_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("severity", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence indexes
    op.create_table(
        "intelligence_indexes",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("metric_name", sa.String(100)),
        sa.Column("metric_value", sa.Float),
        sa.Column("components", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Future readiness scores
    op.create_table(
        "future_readiness_scores",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("readiness_type", sa.String(100)),
        sa.Column("score", sa.Float),
        sa.Column("factors", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_intelligence_snapshots_type", "intelligence_snapshots", ["snapshot_type"])
    op.create_index("ix_legacy_knowledge_type", "legacy_knowledge", ["entry_type"])
    op.create_index("ix_institutions_type", "institutions", ["institution_type"])
    op.create_index("ix_institutional_agents_institution", "institutional_agents", ["institution_id"])
    op.create_index("ix_intelligence_protocols_status", "intelligence_protocols", ["status"])
    op.create_index("ix_education_profiles_user", "education_profiles", ["user_id"])
    op.create_index("ix_innovation_projects_stage", "innovation_projects", ["stage"])
    op.create_index("ix_trust_network_entity", "trust_network", ["entity_id"])
    op.create_index("ix_civilization_operations_type", "civilization_operations", ["event_type"])
    op.create_index("ix_intelligence_indexes_metric", "intelligence_indexes", ["metric_name"])


def downgrade() -> None:
    op.drop_table("future_readiness_scores")
    op.drop_table("intelligence_indexes")
    op.drop_table("civilization_operations")
    op.drop_table("trust_network")
    op.drop_table("resource_allocations_v2")
    op.drop_table("innovation_projects")
    op.drop_table("education_profiles")
    op.drop_table("intelligence_protocols")
    op.drop_table("institutional_agents")
    op.drop_table("institutions")
    op.drop_table("legacy_knowledge")
    op.drop_table("intelligence_snapshots")
