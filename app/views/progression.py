from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.exceptions import ProgressionIntrouvableException
from app.extension import db
from app.forms.progression import ProgressionForm
from app.models.progression import Progression
from app.models.talibe import Talibe
from app.utils.csv_exporter import exporter_csv

bp_progressions = Blueprint('progressions', __name__, url_prefix='/progressions')

@bp_progressions.route('/')
def lister():
    talibe_id = request.args.get('talibe', '').strip()
    query = Progression.query
    if talibe_id:
        query = query.filter_by(talibe_matricule=talibe_id)
    
    progressions = query.order_by(Progression.date_evaluation.desc()).all()
    talibes = Talibe.query.all()
    return render_template('progressions/liste.html', progressions=progressions, talibes=talibes, selected_talibe=talibe_id)

@bp_progressions.route('/nouveau', methods=['GET', 'POST'])
def creer():
    form = ProgressionForm()
    form.talibe_matricule.choices = [(t.matricule, f"{t.prenom} {t.nom}") for t in Talibe.query.all()]

    if form.validate_on_submit():
        prog = Progression(
            sourate=form.sourate.data,
            nombre_versets=form.nombre_versets.data,
            date_evaluation=form.date_evaluation.data,
            observations=form.observations.data,
            talibe_matricule=form.talibe_matricule.data
        )
        db.session.add(prog)
        db.session.commit()
        flash('Progression ajoutée !', 'success')
        return redirect(url_for('progressions.lister'))
    return render_template('progressions/formulaire.html', form=form, progression=None)

@bp_progressions.route('/<int:id>/modifier', methods=['GET', 'POST'])
def modifier(id):
    prog = db.session.get(Progression, id)
    if not prog:
        raise ProgressionIntrouvableException(id)

    form = ProgressionForm(obj=prog)
    form.talibe_matricule.choices = [(t.matricule, f"{t.prenom} {t.nom}") for t in Talibe.query.all()]

    if form.validate_on_submit():
        form.populate_obj(prog)
        db.session.commit()
        flash('Mise à jour réussie.', 'success')
        return redirect(url_for('progressions.lister'))
    return render_template('progressions/formulaire.html', form=form, progression=prog)

@bp_progressions.route('/<int:id>/supprimer', methods=['POST'])
def supprimer(id):
    prog = db.session.get(Progression, id)
    if not prog: 
        raise ProgressionIntrouvableException(id)
    db.session.delete(prog)
    db.session.commit()
    flash('Supprimé.', 'success')
    return redirect(url_for('progressions.lister'))

@bp_progressions.route('/exporter')
def exporter():
    # Logique simplifiée pour l'export CSV
    progs = Progression.query.all()
    entetes = ["Talibe", "Sourate", "Versets", "Date"]
    lignes = [[p.talibe.nom, p.sourate, p.nombre_versets, p.date_evaluation] for p in progs]
    return exporter_csv("progressions.csv", entetes, lignes)