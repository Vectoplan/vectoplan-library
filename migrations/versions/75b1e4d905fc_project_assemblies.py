"""Immutable project assemblies and material snapshots."""
import sqlalchemy as sa
from alembic import op

revision = "75b1e4d905fc"
down_revision = "4f7bd989ce71"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "project_assemblies",
        sa.Column("tenant", sa.String(64), primary_key=True),
        sa.Column("assembly_id", sa.String(32), primary_key=True),
        sa.Column("version", sa.Integer, primary_key=True),
        sa.Column("payload", sa.JSON, nullable=False),
        sa.Column("created", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade():
    op.drop_table("project_assemblies")
