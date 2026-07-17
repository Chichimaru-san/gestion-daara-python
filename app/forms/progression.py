from datetime import date

from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    IntegerField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, NumberRange, ValidationError


def date_doit_etre_future(form, field):
    if field.data and field.data > date.today():
        raise ValidationError("La date d'évaluation ne peut pas être dans le futur.")

class ProgressionForm(FlaskForm):
    talibe_matricule = SelectField('Talibé', validators=[DataRequired(message="Le talibe est obligatoire")])
    sourate = StringField('Sourate', validators=[DataRequired(message="La sourate est obligatoire")])
    nombre_versets = IntegerField('Nombre de versets', validators=[
        DataRequired(message="La nombre de versets est obligatoire"), 
        NumberRange(min=0, message="Le nombre de versets doit être >= 0")
    ])
    date_evaluation = DateField('Date d\'évaluation', validators=[DataRequired(message="La date d'évaluation est obligatoire"), date_doit_etre_future])
    observations = TextAreaField('Observations')
    submit = SubmitField('Enregistrer')