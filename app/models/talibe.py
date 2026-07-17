# STUB TEMPORAIRE — a completer par la personne en charge de Talibe
# (date_naissance, nom_tuteur, telephone_tuteur, etc.)
from app.extension import db
from .base import BaseModel


class Talibe(BaseModel):
    __tablename__ = "talibes"

    matricule = db.Column(db.String(50), primary_key=True)
    prenom = db.Column(db.String(100), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    classe_code = db.Column(
        db.String(50), 
        #db.ForeignKey('classes.code'),
        nullable=True
    )
    
