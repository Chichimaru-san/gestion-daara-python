<<<<<<< HEAD
"""
Modele SQLAlchemy pour l'entite Classe (halqa).
"""
import enum

from app.extension import db
from app.models.base import BaseModel


class NiveauClasse(enum.Enum):
    DEBUTANT = "Debutant"
    INTERMEDIAIRE = "Intermediaire"
    AVANCE = "Avance"
=======
# STUB TEMPORAIRE — a completer par la personne en charge de Classe
# (libelle, niveau, maitre_matricule + relation vers Maitre, etc.)
from app.extension import db
from .base import BaseModel
>>>>>>> origin/Vyjin


class Classe(BaseModel):
    __tablename__ = "classes"

<<<<<<< HEAD
    # Code unique de la classe (ex: ARAB1)
    code = db.Column(
        db.String(20),
        nullable=False,
        unique=True,
        primary_key=True
    )
    libelle = db.Column(
        db.String(100),
        nullable=False
    )
    niveau = db.Column(
        db.String(50)
    )

    # Clé étrangère vers le Maître (obligatoire) - C'est la seule dont on a besoin !
    maitre_matricule = db.Column(
        db.String(50),
        db.ForeignKey("maitres.matricule"),
        nullable=False
    )

    # Relation avec le Maître (utilise la chaîne 'Maitre' pour éviter les imports circulaires)
    maitre = db.relationship('Maitre', back_populates='classes')
    # Dans app/models/classe.py
    # Si vous utilisez back_populates :
    talibes = db.relationship('Talibe', back_populates='classe')
    def __repr__(self):
        return f"<Classe {self.code} - {self.libelle}>"
=======
    code = db.Column(db.String(50), primary_key=True)
    libelle = db.Column(db.String(150), nullable=False)
>>>>>>> origin/Vyjin
