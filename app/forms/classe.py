from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Optional


class ClasseForm(FlaskForm):
    code = StringField(
        "Code",
        validators=[DataRequired(message="Le code est obligatoire."), Length(max=200)],
    )
    libelle = StringField(
        "Libelle",
        validators=[DataRequired(message="Le libelle est obligatoire."), Length(max=100)],
    )
    niveau = StringField("Niveau", validators=[Optional(), Length(max=100)])

    maitre_matricule = SelectField(
        "Maitre",
        validators=[DataRequired(message="Vous devez selectionner un maitre.")],
    )

    submit = SubmitField("Enregistrer")
