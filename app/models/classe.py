# STUB TEMPORAIRE — a completer par la personne en charge de Classe
# (libelle, niveau, maitre_matricule + relation vers Maitre, etc.)
from app.extension import db
from .base import BaseModel


class Classe(BaseModel):
    __tablename__ = "classes"

    code = db.Column(db.String(50), primary_key=True)
    libelle = db.Column(db.String(150), nullable=False)
