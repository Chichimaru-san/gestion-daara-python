from app.extension import db
from app.models.base import BaseModel


class Talibe(BaseModel):
<<<<<<< HEAD
   
   __tablename__ = "talibes"
   
=======

   __tablename__ = "talibes"

>>>>>>> origin/jean
   matricule = db.Column(db.String(50), primary_key=True)
   prenom = db.Column(db.String(100), nullable=False)
   nom = db.Column(db.String(100), nullable=False)
   date_naissance = db.Column(db.Date)
   nom_tuteur = db.Column(db.String(200))
   telephone_tuteur = db.Column(db.String(20))
   classe_code = db.Column(db.String(50), db.ForeignKey('classes.code'), nullable=False)

   classe = db.relationship('Classe', back_populates='talibes')

<<<<<<< HEAD
=======

>>>>>>> origin/jean
   # progressions = db.relationship('Progression', back_populates='talibe', cascade="all, delete-orphan")