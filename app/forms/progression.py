from datetime import date
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, DateField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, NumberRange, ValidationError

def date_doit_etre_future(form, field):
    if field.data and field.data <= date.today():
        raise ValidationError("La date d'évaluation doit être dans le futur.")

class ProgressionForm(FlaskForm):
    talibe_matricule = SelectField('Talibé', validators=[DataRequired()])
    sourate = StringField('Sourate', validators=[DataRequired()])
    nombre_versets = IntegerField('Nombre de versets', validators=[
        DataRequired(), 
        NumberRange(min=0, message="Le nombre de versets doit être >= 0")
    ])
    date_evaluation = DateField('Date d\'évaluation', validators=[DataRequired(), date_doit_etre_future])
    observations = TextAreaField('Observations')
    submit = SubmitField('Enregistrer')