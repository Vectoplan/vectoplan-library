"""Immutable account-specific cost book revisions."""

import sqlalchemy as sa
from alembic import op

revision = "4f7bd989ce71"
down_revision = "31703968e7d1"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "work_catalog_revisions",
        sa.Column("tenant", sa.String(64), primary_key=True),
        sa.Column("revision", sa.Integer, primary_key=True),
        sa.Column("works", sa.JSON, nullable=False),
        sa.Column("created", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade():
    op.drop_table("work_catalog_revisions")
