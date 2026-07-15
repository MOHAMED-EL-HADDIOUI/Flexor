"""Autonomous civilization network tables

Revision ID: 011_autonomous_civilization_network
Revises: 010_planetary_intelligence
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "011_autonomous_civilization_network"
down_revision: Union[str, None] = "010_planetary_intelligence"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Civilization objectives
    op.create_table(
        "civilization_objectives",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("priority", sa.Integer, default=5),
        sa.Column("progress", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence nodes federation
    op.create_table(
        "intelligence_nodes_federation",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("region", sa.String(50)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("trust_score", sa.Float, default=0.5),
        sa.Column("status", sa.String(20)),
        sa.Column("registered_at", sa.DateTime(timezone=True)),
    )

    # Federated models
    op.create_table(
        "federated_models",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("version", sa.String(50)),
        sa.Column("participants", sa.JSON),
        sa.Column("accuracy", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Intelligence assets
    op.create_table(
        "intelligence_assets",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("asset_type", sa.String(50)),
        sa.Column("owner", sa.String(36)),
        sa.Column("value", sa.Float, default=0.0),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Cognitive market transactions
    op.create_table(
        "cognitive_market_transactions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("buyer", sa.String(36)),
        sa.Column("seller", sa.String(36)),
        sa.Column("asset_id", sa.String(36)),
        sa.Column("price", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Autonomous actions
    op.create_table(
        "autonomous_actions_v2",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("action_type", sa.String(100)),
        sa.Column("description", sa.Text),
        sa.Column("assigned_to", sa.JSON),
        sa.Column("status", sa.String(20)),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Workflow executions
    op.create_table(
        "workflow_executions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("workflow_id", sa.String(36)),
        sa.Column("steps_completed", sa.Integer),
        sa.Column("status", sa.String(20)),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Sensor events
    op.create_table(
        "sensor_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("sensor_id", sa.String(100)),
        sa.Column("event_type", sa.String(100)),
        sa.Column("value", sa.Float),
        sa.Column("unit", sa.String(50)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Embodied agents
    op.create_table(
        "embodied_agents",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("agent_type", sa.String(50)),
        sa.Column("location_id", sa.String(100)),
        sa.Column("status", sa.String(20)),
        sa.Column("capabilities", sa.JSON),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Augmentation profiles
    op.create_table(
        "augmentation_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("cognitive_level", sa.Float, default=50.0),
        sa.Column("augmentation_score", sa.Float, default=0.0),
        sa.Column("assistances", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Discoveries network
    op.create_table(
        "discoveries_network",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("finding", sa.Text),
        sa.Column("confidence", sa.Float),
        sa.Column("collaborators", sa.JSON),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Evolution cycles
    op.create_table(
        "evolution_cycles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("phase", sa.String(50)),
        sa.Column("description", sa.Text),
        sa.Column("result", sa.JSON, nullable=True),
        sa.Column("status", sa.String(20)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    # Indexes
    op.create_index("ix_civilization_objectives_status", "civilization_objectives", ["status"])
    op.create_index("ix_intelligence_nodes_federation_region", "intelligence_nodes_federation", ["region"])
    op.create_index("ix_federated_models_status", "federated_models", ["status"])
    op.create_index("ix_intelligence_assets_type", "intelligence_assets", ["asset_type"])
    op.create_index("ix_sensor_events_sensor", "sensor_events", ["sensor_id"])
    op.create_index("ix_augmentation_profiles_user", "augmentation_profiles", ["user_id"])
    op.create_index("ix_discoveries_network_status", "discoveries_network", ["status"])
    op.create_index("ix_evolution_cycles_phase", "evolution_cycles", ["phase"])


def downgrade() -> None:
    op.drop_table("evolution_cycles")
    op.drop_table("discoveries_network")
    op.drop_table("augmentation_profiles")
    op.drop_table("embodied_agents")
    op.drop_table("sensor_events")
    op.drop_table("workflow_executions")
    op.drop_table("autonomous_actions_v2")
    op.drop_table("cognitive_market_transactions")
    op.drop_table("intelligence_assets")
    op.drop_table("federated_models")
    op.drop_table("intelligence_nodes_federation")
    op.drop_table("civilization_objectives")
