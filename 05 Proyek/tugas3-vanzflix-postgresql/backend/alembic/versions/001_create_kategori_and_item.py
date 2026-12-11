"""create kategori and item tables

Revision ID: 001_create_vanzflix
Revises:
Create Date: 2026-12-11 11:52:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "001_create_vanzflix"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nama", sa.String(length=50), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("nama"),
    )
    op.create_table(
        "item",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("judul", sa.Text(), nullable=False),
        sa.Column("kategori_id", sa.Integer(), nullable=False),
        sa.Column("sutradara", sa.Text(), nullable=True),
        sa.Column("tahun_rilis", sa.Integer(), nullable=True),
        sa.Column("rating", sa.Numeric(precision=3, scale=1), nullable=True),
        sa.CheckConstraint("char_length(trim(judul)) >= 2", name="ck_item_judul_min_len"),
        sa.CheckConstraint("tahun_rilis BETWEEN 1888 AND 2100", name="ck_item_tahun_range"),
        sa.CheckConstraint("rating BETWEEN 0.0 AND 10.0", name="ck_item_rating_range"),
        sa.ForeignKeyConstraint(["kategori_id"], ["kategori.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("item")
    op.drop_table("kategori")

