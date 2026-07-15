"""Enterprise Operating System tables

Revision ID: 017
Revises: 016
Create Date: 2026-07-15
"""
from alembic import op
import sqlalchemy as sa

revision = "017"
down_revision = "016"


def upgrade():
    # Enterprise Digital Twins
    op.create_table("enterprise_twins", sa.Column("id", sa.String(36), primary_key=True), sa.Column("org_id", sa.String(36), nullable=False), sa.Column("name", sa.String(255), nullable=False), sa.Column("twin_type", sa.String(50), nullable=False), sa.Column("config", sa.JSON), sa.Column("status", sa.String(50), default="active"), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()), sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Department Twins
    op.create_table("department_twins", sa.Column("id", sa.String(36), primary_key=True), sa.Column("twin_id", sa.String(36), sa.ForeignKey("enterprise_twins.id"), nullable=False), sa.Column("name", sa.String(255), nullable=False), sa.Column("headcount", sa.Integer, default=0), sa.Column("productivity", sa.Float, default=75.0), sa.Column("ai_adoption", sa.Float, default=0.0), sa.Column("skills", sa.JSON), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Business Processes
    op.create_table("business_processes", sa.Column("id", sa.String(36), primary_key=True), sa.Column("template_name", sa.String(100), nullable=False), sa.Column("name", sa.String(255), nullable=False), sa.Column("status", sa.String(50), default="active"), sa.Column("current_step", sa.Integer, default=0), sa.Column("total_steps", sa.Integer, default=0), sa.Column("data", sa.JSON), sa.Column("started_at", sa.DateTime(timezone=True), server_default=sa.func.now()), sa.Column("completed_at", sa.DateTime(timezone=True)))

    # Process Steps
    op.create_table("process_steps", sa.Column("id", sa.String(36), primary_key=True), sa.Column("process_id", sa.String(36), sa.ForeignKey("business_processes.id"), nullable=False), sa.Column("step_name", sa.String(255), nullable=False), sa.Column("step_order", sa.Integer, nullable=False), sa.Column("status", sa.String(50), default="pending"), sa.Column("assignee", sa.String(255)), sa.Column("data", sa.JSON), sa.Column("started_at", sa.DateTime(timezone=True)), sa.Column("completed_at", sa.DateTime(timezone=True)))

    # Knowledge Graph Nodes
    op.create_table("knowledge_nodes", sa.Column("id", sa.String(36), primary_key=True), sa.Column("name", sa.String(255), nullable=False), sa.Column("category", sa.String(100), nullable=False), sa.Column("content", sa.JSON), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Knowledge Graph Edges
    op.create_table("knowledge_edges", sa.Column("id", sa.String(36), primary_key=True), sa.Column("source_id", sa.String(36), sa.ForeignKey("knowledge_nodes.id"), nullable=False), sa.Column("target_id", sa.String(36), sa.ForeignKey("knowledge_nodes.id"), nullable=False), sa.Column("relationship", sa.String(100), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Expert Profiles
    op.create_table("expert_profiles", sa.Column("id", sa.String(36), primary_key=True), sa.Column("user_id", sa.String(36), nullable=False), sa.Column("skills", sa.JSON, nullable=False), sa.Column("proficiency", sa.JSON, nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Decision Simulations
    op.create_table("decision_simulations", sa.Column("id", sa.String(36), primary_key=True), sa.Column("decision", sa.JSON, nullable=False), sa.Column("scenarios", sa.JSON, nullable=False), sa.Column("recommended", sa.String(255)), sa.Column("confidence", sa.Float, default=0.5), sa.Column("status", sa.String(50), default="completed"), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Enterprise Assets (Marketplace)
    op.create_table("enterprise_assets", sa.Column("id", sa.String(36), primary_key=True), sa.Column("name", sa.String(255), nullable=False), sa.Column("asset_type", sa.String(50), nullable=False), sa.Column("organization", sa.String(255)), sa.Column("description", sa.Text), sa.Column("verified", sa.Boolean, default=False), sa.Column("rating", sa.Float, default=0.0), sa.Column("downloads", sa.Integer, default=0), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Command Center Alerts
    op.create_table("command_center_alerts", sa.Column("id", sa.String(36), primary_key=True), sa.Column("alert_type", sa.String(50), nullable=False), sa.Column("message", sa.Text, nullable=False), sa.Column("severity", sa.String(20), default="info"), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # KPI Tracking
    op.create_table("kpi_metrics", sa.Column("id", sa.String(36), primary_key=True), sa.Column("name", sa.String(255), nullable=False), sa.Column("value", sa.Float, nullable=False), sa.Column("target", sa.Float), sa.Column("status", sa.String(50)), sa.Column("recorded_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Process Optimization Logs
    op.create_table("optimization_logs", sa.Column("id", sa.String(36), primary_key=True), sa.Column("org_id", sa.String(36), nullable=False), sa.Column("optimization_type", sa.String(100), nullable=False), sa.Column("recommendations", sa.JSON), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    # Financial Projections
    op.create_table("financial_projections", sa.Column("id", sa.String(36), primary_key=True), sa.Column("projection", sa.JSON, nullable=False), sa.Column("result", sa.JSON), sa.Column("confidence", sa.Float, default=0.5), sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))


def downgrade():
    op.drop_table("financial_projections")
    op.drop_table("optimization_logs")
    op.drop_table("kpi_metrics")
    op.drop_table("command_center_alerts")
    op.drop_table("enterprise_assets")
    op.drop_table("decision_simulations")
    op.drop_table("expert_profiles")
    op.drop_table("knowledge_edges")
    op.drop_table("knowledge_nodes")
    op.drop_table("process_steps")
    op.drop_table("business_processes")
    op.drop_table("department_twins")
    op.drop_table("enterprise_twins")
