from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Regexp


class MaitreForm(FlaskForm):
    matricule = StringField(
<<<<<<< HEAD
        'Matricule',
        validators=[DataRequired(message="Le matricule est obligatoire."),
                    Length(max=50)]
    )
    prenom = StringField(
        'Prénom',
        validators=[DataRequired(message="Le prénom est obligatoire."),
                    Length(max=100)]
    )
    nom = StringField(
        'Nom',
        validators=[DataRequired(message="Le nom est obligatoire."),
                    Length(max=100)]
    )
    telephone = StringField(
        'Téléphone',
        validators=[DataRequired(), #chichimaru -optional
                    Length(max=20),
                    Regexp(r'^7\d{8}$',  # chichimaru
                    message="Téléphone invalide.")]
    )
    submit = SubmitField('Enregistrer')
=======
        "Matricule",
        validators=[
            DataRequired(message="Le matricule est obligatoire."),
            Length(min=3, max=50, message="Entre 3 et 50 caractères")
        ]
    )
    prenom = StringField(
        "Prenom",
        validators=[
            DataRequired(message="Le prenom est obligatoire."),
            Length(min=2, max=100, message="Entre 2 et 100 caractères")
        ]
    )
    nom = StringField(
        "Nom",
        validators=[
            DataRequired(message="Le nom est obligatoire."),
            Length(min=2, max=100, message="Entre 2 et 100 caractères")
        ]
    )
    telephone = StringField(
        "Téléphone",
        validators=[
            DataRequired(message="Le téléphone est obligatoire."),
            Regexp(r"^\d{9}$", message="Le numéro doit contenir exactement 9 chiffres.")
        ]
    )

    submit = SubmitField("Enregistrer")
>>>>>>> origin/jean
