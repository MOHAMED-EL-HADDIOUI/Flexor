"""Autonomous intelligence economy tables

Revision ID: 012_autonomous_intelligence_economy
Revises: 011_autonomous_civilization_network
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "012_autonomous_intelligence_economy"
down_revision: Union[str, None] = "011_autonomous_civilization_network"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # AI organizations
    op.create_table(
        "ai_organizations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("departments", sa.JSON),
        sa.Column("agents", sa.JSON),
        sa.Column("metrics", sa.JSON, nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Virtual departments
    op.create_table(
        "virtual_departments",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("department_type", sa.String(50)),
        sa.Column("agents", sa.JSON),
        sa.Column("metrics", sa.JSON, nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Executive agents
    op.create_table(
        "executive_agents",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("role", sa.String(50)),
        sa.Column("name", sa.String(255)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("decisions", sa.JSON, nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Workforce members
    op.create_table(
        "workforce_members",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("member_type", sa.String(50)),
        sa.Column("skills", sa.JSON),
        sa.Column("productivity", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Task marketplace
    op.create_table(
        "task_marketplace",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("title", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("required_skills", sa.JSON),
        sa.Column("budget", sa.Float),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence services
    op.create_table(
        "intelligence_services_v2",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("service_type", sa.String(50)),
        sa.Column("description", sa.Text),
        sa.Column("quality_score", sa.Float, default=0.0),
        sa.Column("cost_per_use", sa.Float, default=0.0),
        sa.Column("usage_count", sa.Integer, default=0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Startup models
    op.create_table(
        "startup_models",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("market_opportunity", sa.String(100)),
        sa.Column("business_model", sa.String(100)),
        sa.Column("estimated_revenue", sa.Float),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Venture simulations
    op.create_table(
        "venture_simulations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("scenario", sa.JSON),
        sa.Column("outcome", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Financial intelligence
    op.create_table(
        "financial_intelligence",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("analysis_type", sa.String(100)),
        sa.Column("result", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Governance decisions
    op.create_table(
        "governance_decisions_v2",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("decision_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("reasoning", sa.Text),
        sa.Column("outcome", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Reliability events
    op.create_table(
        "reliability_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("service_id", sa.String(100)),
        sa.Column("status", sa.String(20)),
        sa.Column("latency_ms", sa.Float),
        sa.Column("error_rate", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence scores
    op.create_table(
        "intelligence_scores_v2",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("metric_name", sa.String(100)),
        sa.Column("metric_value", sa.Float),
        sa.Column("context", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_ai_organizations_status", "ai_organizations", ["status"])
    op.create_index("ix_virtual_departments_type", "virtual_departments", ["department_type"])
    op.create_index("ix_workforce_members_type", "workforce_members", ["member_type"])
    op.create_index("ix_task_marketplace_status", "task_marketplace", ["status"])
    op.create_index("ix_intelligence_services_v2_type", "intelligence_services_v2", ["service_type"])
    op.create_index("ix_reliability_events_service", "reliability_events", ["service_id"])
    op.create_index("ix_intelligence_scores_v2_metric", "intelligence_scores_v2", ["metric_name"])


def downgrade() -> None:
    op.drop_table("intelligence_scores_v2")
    op.drop_table("reliability_events")
    op.drop_table("governance_decisions_v2")
    op.drop_table("financial_intelligence")
    op.drop_table("venture_simulations")
    op.drop_table("startup_models")
    op.drop_table("intelligence_services_v2")
    op.drop_table("task_marketplace")
    op.drop_table("workforce_members")
    op.drop_table("executive_agents")
    op.drop_table("virtual_departments")
    op.drop_table("ai_organizations")
