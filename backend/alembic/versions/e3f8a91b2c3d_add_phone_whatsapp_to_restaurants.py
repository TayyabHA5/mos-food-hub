"""add phone whatsapp to restaurants

Revision ID: e3f8a91b2c3d
Revises: d2c657c30718
Create Date: 2026-10-10 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e3f8a91b2c3d'
down_revision: Union[str, None] = 'd2c657c30718'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('restaurants', sa.Column('phone', sa.String(), nullable=True))
    op.add_column('restaurants', sa.Column('whatsapp', sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column('restaurants', 'whatsapp')
    op.drop_column('restaurants', 'phone')
