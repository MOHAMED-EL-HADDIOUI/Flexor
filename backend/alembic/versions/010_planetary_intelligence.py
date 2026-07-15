"""Planetary intelligence tables

Revision ID: 010_planetary_intelligence
Revises: 009_cognitive_civilization
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "010_planetary_intelligence"
down_revision: Union[str, None] = "009_cognitive_civilization"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Intelligence nodes
    op.create_table(
        "intelligence_nodes",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("node_type", sa.String(50)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("trust_score", sa.Float, default=0.5),
        sa.Column("latency_ms", sa.Float, default=100.0),
        sa.Column("status", sa.String(20)),
        sa.Column("region", sa.String(50)),
        sa.Column("last_seen", sa.DateTime(timezone=True)),
    )

    # Cognitive routes
    op.create_table(
        "cognitive_routes",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("source", sa.String(36)),
        sa.Column("destination", sa.String(36)),
        sa.Column("latency_ms", sa.Float),
        sa.Column("trust_score", sa.Float),
        sa.Column("relevance_score", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Agent societies
    op.create_table(
        "agent_societies",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("members", sa.JSON),
        sa.Column("rules", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Agent contracts
    op.create_table(
        "agent_contracts",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("negotiation_id", sa.String(36)),
        sa.Column("agreement", sa.JSON),
        sa.Column("participants", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Interface contexts
    op.create_table(
        "interface_contexts",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("preferred_modality", sa.String(50)),
        sa.Column("interaction_history", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Knowledge lifecycle
    op.create_table(
        "knowledge_lifecycle",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("title", sa.String(255)),
        sa.Column("content", sa.Text),
        sa.Column("status", sa.String(20)),
        sa.Column("version", sa.Integer, default=1),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Knowledge authority
    op.create_table(
        "knowledge_authority",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("knowledge_id", sa.String(36)),
        sa.Column("validator", sa.String(255)),
        sa.Column("credibility_score", sa.Float),
        sa.Column("validated_at", sa.DateTime(timezone=True)),
    )

    # Governance rules
    op.create_table(
        "governance_rules",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("rule_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("scope", sa.String(50)),
        sa.Column("enforced", sa.Boolean, default=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # AI constitution
    op.create_table(
        "ai_constitution",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("right_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("scope", sa.String(50)),
        sa.Column("limitations", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Discoveries
    op.create_table(
        "discoveries",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("finding", sa.Text),
        sa.Column("evidence", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("impact", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Security events
    op.create_table(
        "security_events_v2",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("threat_type", sa.String(100)),
        sa.Column("severity", sa.String(20)),
        sa.Column("description", sa.Text),
        sa.Column("source", sa.String(255)),
        sa.Column("actions_taken", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Planetary metrics
    op.create_table(
        "planetary_metrics",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("metric_name", sa.String(100)),
        sa.Column("metric_value", sa.Float),
        sa.Column("region", sa.String(50)),
        sa.Column("timestamp", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_intelligence_nodes_type", "intelligence_nodes", ["node_type"])
    op.create_index("ix_intelligence_nodes_region", "intelligence_nodes", ["region"])
    op.create_index("ix_cognitive_routes_source", "cognitive_routes", ["source"])
    op.create_index("ix_knowledge_lifecycle_status", "knowledge_lifecycle", ["status"])
    op.create_index("ix_governance_rules_scope", "governance_rules", ["scope"])
    op.create_index("ix_discoveries_impact", "discoveries", ["impact"])
    op.create_index("ix_security_events_v2_severity", "security_events_v2", ["severity"])
    op.create_index("ix_planetary_metrics_name", "planetary_metrics", ["metric_name"])


def downgrade() -> None:
    op.drop_table("planetary_metrics")
    op.drop_table("security_events_v2")
    op.drop_table("discoveries")
    op.drop_table("ai_constitution")
    op.drop_table("governance_rules")
    op.drop_table("knowledge_authority")
    op.drop_table("knowledge_lifecycle")
    op.drop_table("interface_contexts")
    op.drop_table("agent_contracts")
    op.drop_table("agent_societies")
    op.drop_table("cognitive_routes")
    op.drop_table("intelligence_nodes")
