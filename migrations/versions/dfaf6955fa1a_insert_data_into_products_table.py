"""Insert data into products table

Revision ID: dfaf6955fa1a
Revises: 7eeaf1441dd4
Create Date: 2026-12-02 17:55:01.342531

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'dfaf6955fa1a'
down_revision = '7eeaf1441dd4'
branch_labels = None
depends_on = None


def upgrade():
  op.execute("""
        INSERT INTO categories (name) VALUES ('Smartphones'), ('Accessories')
        ON CONFLICT (name) DO NOTHING;
    """)
  op.execute("""
        INSERT INTO products (name, price, active, category_id)
        VALUES 
            ('Samsung Galaxy S24', 899.99, 1, (SELECT id FROM categories WHERE name = 'Smartphones')),
            ('Mechanical Keyboard', 120.00, 1, (SELECT id FROM categories WHERE name = 'Accessories'));
    """)


def downgrade():
  op.execute("""
        DELETE FROM products WHERE name IN ('Samsung Galaxy S24', 'Mechanical Keyboard');
    """)
  op.execute("""
        DELETE FROM categories WHERE name IN ('Smartphones', 'Accessories');
    """)
