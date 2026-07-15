"""Telemetry tables

Revision ID: 004_telemetry
Revises: 003_performance_indexes
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "004_telemetry"
down_revision: Union[str, None] = "003_performance_indexes"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "telemetry_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("source", sa.String(50)),
        sa.Column("event_type", sa.String(100)),
        sa.Column("timestamp", sa.DateTime(timezone=True)),
        sa.Column("duration_seconds", sa.Integer, nullable=True),
        sa.Column("metadata", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "activity_sessions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("session_type", sa.String(50)),
        sa.Column("started_at", sa.DateTime(timezone=True)),
        sa.Column("ended_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("duration_seconds", sa.Integer, nullable=True),
        sa.Column("source", sa.String(50)),
        sa.Column("metadata", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "productivity_signals",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("signal_type", sa.String(50)),
        sa.Column("timestamp", sa.DateTime(timezone=True)),
        sa.Column("value", sa.Float, default=0.0),
        sa.Column("duration_seconds", sa.Integer, nullable=True),
        sa.Column("confidence", sa.Float, default=0.8),
        sa.Column("metadata", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_index("ix_telemetry_events_user_type", "telemetry_events", ["user_id", "event_type"])
    op.create_index("ix_telemetry_events_user_time", "telemetry_events", ["user_id", "timestamp"])
    op.create_index("ix_activity_sessions_user_type", "activity_sessions", ["user_id", "session_type"])
    op.create_index("ix_productivity_signals_user_type", "productivity_signals", ["user_id", "signal_type"])


def downgrade() -> None:
    op.drop_table("productivity_signals")
    op.drop_table("activity_sessions")
    op.drop_table("telemetry_events")
