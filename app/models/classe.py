from app.extension import db
from app.models.base import BaseModel


class Classe(BaseModel):
    __tablename__ = "classes"

    # Cle saisie par l'utilisateur (pas d'auto-increment)
    code = db.Column(db.String(200), primary_key=True)
    libelle = db.Column(db.String(200), nullable=False)
    niveau = db.Column(db.String(50))

    maitre_matricule = db.Column(
        db.String(50), db.ForeignKey("maitres.matricule"), nullable=False
    )

    # Relations
    maitre = db.relationship("Maitre", back_populates="classes")
    talibes = db.relationship("Talibe", back_populates="classe")

    def __repr__(self):
        return f"<Classe {self.code} - {self.libelle}>"
