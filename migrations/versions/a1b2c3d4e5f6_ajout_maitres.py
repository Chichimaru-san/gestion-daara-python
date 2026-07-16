"""ajout table maitres + colonnes niveau/maitre_matricule sur classes

Revision ID: a1b2c3d4e5f6
Revises: 1f318a01c36b
Create Date: 2026-07-17

"""
from alembic import op
import sqlalchemy as sa

revision = 'a1b2c3d4e5f6'
down_revision = '1f318a01c36b'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('maitres',
        sa.Column('matricule', sa.String(length=50), nullable=False),
        sa.Column('nom', sa.String(length=100), nullable=False),
        sa.Column('prenom', sa.String(length=100), nullable=False),
        sa.Column('telephone', sa.String(length=20), nullable=True),
        sa.Column('cree_le', sa.DateTime(), nullable=True),
        sa.Column('maj_le', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('matricule')
    )
    op.add_column('classes', sa.Column('niveau', sa.String(length=50), nullable=True))
    # nullable=True ici pour ne pas casser si des lignes existent deja dans "classes"
    op.add_column('classes', sa.Column('maitre_matricule', sa.String(length=50), nullable=True))
    op.create_foreign_key(
        'fk_classes_maitre_matricule_maitres',
        'classes', 'maitres',
        ['maitre_matricule'], ['matricule']
    )


def downgrade():
    op.drop_constraint('fk_classes_maitre_matricule_maitres', 'classes', type_='foreignkey')
    op.drop_column('classes', 'maitre_matricule')
    op.drop_column('classes', 'niveau')
    op.drop_table('maitres')