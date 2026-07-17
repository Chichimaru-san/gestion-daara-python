<<<<<<< HEAD
from app.extension import db
from app.models.base import BaseModel


class Maitre(BaseModel):
    __tablename__ = "maitres"

    matricule = db.Column(db.String(50), primary_key=True)
    prenom = db.Column(db.String(100), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    telephone = db.Column(db.String(20))

    classes = db.relationship(
        "Classe",
        back_populates="maitre",
        lazy="select"
    )
=======
"""
Modele SQLAlchemy pour l'entite Maitre.
"""
from app.extension import db
from app.models.base import BaseModel

class Maitre(BaseModel):
    __tablename__ = "maitres"

    # Clé primaire : le matricule du maître (ex: M001)
    matricule = db.Column(db.String(50), primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    telephone = db.Column(db.String(20))

    # Relation avec les classes
    classes = db.relationship('Classe', back_populates='maitre')
>>>>>>> origin/jean

    def __repr__(self):
        return f"<Maitre {self.matricule} - {self.prenom} {self.nom}>"