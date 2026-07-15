"""Civilization operating system tables

Revision ID: 013_civilization_operating_system
Revises: 012_autonomous_intelligence_economy
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "013_civilization_operating_system"
down_revision: Union[str, None] = "012_autonomous_intelligence_economy"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Civilization states
    op.create_table(
        "civilization_states",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("total_nodes", sa.Integer, default=0),
        sa.Column("active_agents", sa.Integer, default=0),
        sa.Column("knowledge_items", sa.Integer, default=0),
        sa.Column("intelligence_score", sa.Float, default=0.0),
        sa.Column("innovation_index", sa.Float, default=0.0),
        sa.Column("collaboration_score", sa.Float, default=0.0),
        sa.Column("economic_activity", sa.Float, default=0.0),
        sa.Column("governance_health", sa.Float, default=1.0),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Resource allocations
    op.create_table(
        "resource_allocations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("resource_type", sa.String(50)),
        sa.Column("current", sa.Float),
        sa.Column("optimized", sa.Float),
        sa.Column("savings", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Simulation scenarios
    op.create_table(
        "simulation_scenarios",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("parameters", sa.JSON),
        sa.Column("outcome", sa.JSON),
        sa.Column("confidence", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Future predictions
    op.create_table(
        "future_predictions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("prediction_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("probability", sa.Float),
        sa.Column("impact", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Agent lifecycle
    op.create_table(
        "agent_lifecycle",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("stage", sa.String(20)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("performance", sa.Float, default=0.0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("last_updated", sa.DateTime(timezone=True)),
    )

    # Agent personalities
    op.create_table(
        "agent_personalities",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("agent_id", sa.String(36)),
        sa.Column("behavior", sa.String(50)),
        sa.Column("specialization", sa.String(100)),
        sa.Column("communication_style", sa.String(50)),
        sa.Column("traits", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence resources
    op.create_table(
        "intelligence_resources",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("resource_type", sa.String(50)),
        sa.Column("capacity", sa.Float),
        sa.Column("utilization", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Model ecosystems
    op.create_table(
        "model_ecosystems",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("version", sa.String(50)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("performance", sa.Float, default=0.0),
        sa.Column("cost_per_inference", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Global knowledge nodes
    op.create_table(
        "global_knowledge_nodes",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("source", sa.String(50)),
        sa.Column("content", sa.JSON, nullable=True),
        sa.Column("connections", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Collective problems
    op.create_table(
        "collective_problems",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("problem_type", sa.String(50)),
        sa.Column("description", sa.Text),
        sa.Column("required_capabilities", sa.JSON),
        sa.Column("status", sa.String(20)),
        sa.Column("solution", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Governance models
    op.create_table(
        "governance_models",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("rules", sa.JSON),
        sa.Column("approved_by", sa.JSON, nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Evolution inventions
    op.create_table(
        "evolution_inventions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("cycle_id", sa.String(36)),
        sa.Column("description", sa.Text),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_resource_allocations_type", "resource_allocations", ["resource_type"])
    op.create_index("ix_agent_lifecycle_stage", "agent_lifecycle", ["stage"])
    op.create_index("ix_intelligence_resources_type", "intelligence_resources", ["resource_type"])
    op.create_index("ix_model_ecosystems_status", "model_ecosystems", ["status"])
    op.create_index("ix_global_knowledge_nodes_source", "global_knowledge_nodes", ["source"])
    op.create_index("ix_collective_problems_type", "collective_problems", ["problem_type"])
    op.create_index("ix_collective_problems_status", "collective_problems", ["status"])


def downgrade() -> None:
    op.drop_table("evolution_inventions")
    op.drop_table("governance_models")
    op.drop_table("collective_problems")
    op.drop_table("global_knowledge_nodes")
    op.drop_table("model_ecosystems")
    op.drop_table("intelligence_resources")
    op.drop_table("agent_personalities")
    op.drop_table("agent_lifecycle")
    op.drop_table("future_predictions")
    op.drop_table("simulation_scenarios")
    op.drop_table("resource_allocations")
    op.drop_table("civilization_states")
