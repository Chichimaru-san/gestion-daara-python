from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, SubmitField, ValidationError
from wtforms.validators import DataRequired, Length, Regexp
from datetime import date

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
                               validators=[DataRequired()])
    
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
            DataRequired(),
            Regexp(
                r"^\d{9}$",
                message="Le numéro doit contenir exactement 9 chiffres."
            )
        ]
    )
    
    code_classe = SelectField(
        "Classe",
        validators=[DataRequired()]
    )
    
    
    
    submit = SubmitField("Enregistrer")
    
    def validate_date_naissance(self,field):
        today = date.today()
        if field.data > today:
            raise ValidationError("La date de naissance ne peut pas être dans le futur !")
        
        if today.year - field.data.year -  ((today.month, today.day) < (field.data.month, field.data.day)) < 2:
            raise ValidationError("L'âge minum requis est 2 ans")

