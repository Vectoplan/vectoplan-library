"""Tenant-scoped parametric building recipes with immutable revisions."""
import sqlalchemy as sa
from alembic import op

revision = "f1b5b6221d8a"
down_revision = "75b1e4d905fc"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "building_recipe_revisions",
        sa.Column("tenant", sa.String(64), primary_key=True),
        sa.Column("recipe_id", sa.String(32), primary_key=True),
        sa.Column("version", sa.Integer, primary_key=True),
        sa.Column("payload", sa.JSON, nullable=False),
        sa.Column("created", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade():
    op.drop_table("building_recipe_revisions")
