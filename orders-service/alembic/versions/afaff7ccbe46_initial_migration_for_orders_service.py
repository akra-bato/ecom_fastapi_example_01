"""Initial migration for orders service

Revision ID: afaff7ccbe46
Revises: 
Create Date: 2025-04-07 15:23:30.310818

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'afaff7ccbe46'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Create orders schema
    op.execute('CREATE SCHEMA IF NOT EXISTS orders')
    
    # Create orders table in orders schema
    op.create_table('orders',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('total_amount', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        schema='orders'
    )

    # Create order_items table in orders schema
    op.create_table('order_items',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('order_id', sa.Integer(), nullable=False),
        sa.Column('product_id', sa.Integer(), nullable=True),
        sa.Column('quantity', sa.Integer(), nullable=True),
        sa.Column('subtotal', sa.Float(), nullable=True),
        sa.ForeignKeyConstraint(['order_id'], ['orders.orders.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        schema='orders'
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('order_items', schema='orders')
    op.drop_table('orders', schema='orders')
    op.execute('DROP SCHEMA IF EXISTS orders')
