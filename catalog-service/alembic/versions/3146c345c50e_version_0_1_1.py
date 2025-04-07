"""Version 0.1.1

Revision ID: 3146c345c50e
Revises: 
Create Date: 2025-04-07 12:40:43.506941

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3146c345c50e'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Create catalog schema
    op.execute('CREATE SCHEMA IF NOT EXISTS catalog')
    
    # Create categories table in catalog schema
    op.create_table('categories',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=50), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        schema='catalog'
    )
    
    # Create products table in catalog schema
    op.create_table('products',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=50), nullable=True),
        sa.Column('price', sa.Float(), nullable=True),
        sa.Column('category_id', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['category_id'], ['catalog.categories.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        schema='catalog'
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('products', schema='catalog')
    op.drop_table('categories', schema='catalog')
    op.execute('DROP SCHEMA IF EXISTS catalog')
