<<<<<<< HEAD
from datetime import date

from flask_wtf import FlaskForm
from wtforms import DateField, SelectField, StringField, SubmitField, ValidationError
from wtforms.validators import DataRequired, Length, Regexp


class TalibeForm(FlaskForm):
    matricule = StringField(
        "matricule",
        validators=[
            DataRequired(message="Le matricule est obligatoire"),
            Length(min=3,max=50, message="Entre 3 et 50 caractères")
        ]
    )
    prenom = StringField(
        "Prenom",
        validators=[
            DataRequired(message="Le prenom est obligatoire"),
            Length(min=2,max=100, message="Entre 2 et 100 caractères")
        ]
    )
    nom = StringField(
        "Nom",
        validators=[
            DataRequired(message="Le nom est obligatoire"),
            Length(min=2,max=100, message="Entre 2 et 100 caractères")
        ]
    )
    date_naissance = DateField('Date (DD-MM-YYYY)',
                               format='%Y-%m-%d',
                               validators=[DataRequired(message="La date de naissance est obligatoire")],
                               )
    
    nom_tuteur = StringField(
        "Nom du tuteur",
        validators=[
            DataRequired(message="Le nom du tuteur est obligatoire"),
            Length(min=2,max=100, message="Entre 2 et 100 caractères")
        ]
    )
    
    telephone_tuteur = StringField(
        "Téléphone du tuteur",
        validators=[
            DataRequired(message="Le numero du tuteur est obligatoire"),
            Regexp(
                r"^7\d{8}$",
                message="téléphone invalide."
            )
        ]
    )
    
    code_classe = SelectField(
        "Classe",
        validators=[DataRequired(message="La classe est obligatoire")],
    )
    
    
    
    submit = SubmitField("Enregistrer")
    
    def validate_date_naissance(self,field):
        today = date.today()
        if field.data > today:
            raise ValidationError("La date de naissance ne peut pas être dans le futur !")
        
        if today.year - field.data.year -  ((today.month, today.day) < (field.data.month, field.data.day)) < 2:
            raise ValidationError("L'âge minum requis est 2 ans")

=======
from app.models.base import BaseModel
from app.extension import db 

class Talibe(BaseModel):
   
   __tablename__ = "talibes"
   
   matricule = db.Column(db.String(50),unique=True, primary_key=True)
   prenom = db.Column(db.String(100), nullable=False)
   nom = db.Column(db.String(100), nullable=False)
   date_naissance = db.Column(db.Date)
   nom_tuteur = db.Column(db.String(200))
   telephone_tuteur = db.Column(db.String(20))
   classe_code = db.Column(db.String(50), db.ForeignKey('classes.code'), nullable=False)

   classe = db.relationship('Classe', back_populates='talibes')

   progressions = db.relationship('Progression', back_populates='talibe', cascade="all, delete-orphan")
>>>>>>> origin/Vyjin
