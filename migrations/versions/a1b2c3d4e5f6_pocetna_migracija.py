"""pocetna migracija

Revision ID: a1b2c3d4e5f6
Revises:
Create Date: 2026-06-15 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = 'a1b2c3d4e5f6'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('trkaci',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('ime', sa.String(length=30), nullable=False),
        sa.Column('prezime', sa.String(length=30), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('klub', sa.String(length=50), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_table('staze',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('oznaka', sa.String(length=80), nullable=False),
        sa.Column('tip_terena', sa.String(length=30), nullable=True),
        sa.Column('kapacitet', sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_table('utrke',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('naziv', sa.String(length=60), nullable=False),
        sa.Column('udaljenost_km', sa.Integer(), nullable=False),
        sa.Column('sezona', sa.Integer(), nullable=True),
        sa.Column('organizator_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['organizator_id'], ['trkaci.id']),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_table('termini',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('dan_u_tjednu', sa.String(length=10), nullable=False),
        sa.Column('vrijeme_pocetka', sa.String(length=10), nullable=False),
        sa.Column('trajanje', sa.Integer(), nullable=False),
        sa.Column('trkac_id', sa.Integer(), nullable=True),
        sa.Column('utrka_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['trkac_id'], ['trkaci.id']),
        sa.ForeignKeyConstraint(['utrka_id'], ['utrke.id']),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade():
    op.drop_table('termini')
    op.drop_table('utrke')
    op.drop_table('staze')
    op.drop_table('trkaci')
