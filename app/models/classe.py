from app.extension import db
from app.models.base import BaseModel 

class Classe(BaseModel):
    __tablename__ = "classes"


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

    # Relation avec Talibe
    talibes = db.relationship(
        "Talibe",
        back_populates="classe",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Classe {self.code}>"