from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Length, Optional

from app.models.classe import NiveauClasse


class ClasseForm(FlaskForm):
    code = StringField(
        "Code",
        validators=[DataRequired(message="Le code est obligatoire."), Length(max=200)],
    )
    libelle = StringField(
        "Libelle",
        validators=[DataRequired(message="Le libelle est obligatoire."), Length(max=100)],
    )

    niveau = SelectField(
        "Niveau",
        choices=[("", "-- Sélectionner un niveau --")] + [(n.value, n.value) for n in NiveauClasse],
        validators=[DataRequired(message="Le niveau est obligatoire")],
    )
    maitre_matricule = SelectField(
        "Maitre",
        validators=[DataRequired(message="Vous devez selectionner un maitre.")],
    )

    submit = SubmitField("Enregistrer")
