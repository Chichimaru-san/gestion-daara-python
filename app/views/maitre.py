from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.exceptions import (
    MaitreDejaExistantException,
    MaitreIntrouvableException,
    SuppressionImpossibleException,
)
from app.extension import db
from app.forms.maitre import MaitreForm
from app.models.maitre import Maitre
from app.utils.csv_exporter import exporter_csv

bp_maitre = Blueprint('maitre', __name__, url_prefix='/maitres')


def _filtrer_maitres(q: str):
    """Requête partagée par liste() et exporter() pour ne pas dupliquer le filtre."""
    query = Maitre.query
    if q:
        query = query.filter(
            Maitre.nom.ilike(f'%{q}%')
            | Maitre.prenom.ilike(f'%{q}%')
            | Maitre.matricule.ilike(f'%{q}%')
        )
    return query.order_by(Maitre.nom)


@bp_maitre.route('/')
def liste():
    page = request.args.get("page", 1, type=int)
    q = request.args.get("q", "").strip()

    pagination = _filtrer_maitres(q).paginate(
        page=page,
        per_page=5,
        error_out=False
    )

    return render_template(
        "maitres/liste.html",
        maitres=pagination.items,
        pagination=pagination,
        q=q
    )

@bp_maitre.route('/nouveau', methods=['GET', 'POST'])
def creer():
    form = MaitreForm()

    if form.validate_on_submit():
        try:
            if db.session.get(Maitre, form.matricule.data):
                raise MaitreDejaExistantException(form.matricule.data)

            maitre = Maitre(
                matricule=form.matricule.data,
                prenom=form.prenom.data,
                nom=form.nom.data,
                telephone=form.telephone.data,
            )
            db.session.add(maitre)
            db.session.commit()
            flash('Maître ajouté avec succès.', 'success')
            return redirect(url_for('maitre.liste'))

        except MaitreDejaExistantException as e:
            flash(str(e), 'danger')

    return render_template('maitres/formulaire.html', form=form, maitre=None)


@bp_maitre.route('/<matricule>/modifier', methods=['GET', 'POST'])
def modifier(matricule):
    maitre = db.session.get(Maitre, matricule)
    if not maitre:
        raise MaitreIntrouvableException(matricule)

    form = MaitreForm(obj=maitre)

    if form.validate_on_submit():
        maitre.prenom = form.prenom.data
        maitre.nom = form.nom.data
        maitre.telephone = form.telephone.data
        maitre.maj()
        db.session.commit()
        flash('Maître modifié avec succès.', 'success')
        return redirect(url_for('maitre.liste'))

    return render_template('maitres/formulaire.html', form=form, maitre=maitre)


@bp_maitre.route('/<matricule>/supprimer', methods=['POST'])
def supprimer(matricule):
    maitre = db.session.get(Maitre, matricule)
    if not maitre:
        raise MaitreIntrouvableException(matricule)
    if maitre.classes:
        raise SuppressionImpossibleException(
            "Impossible de supprimer ce maître : il possède encore des classes."
        )

    db.session.delete(maitre)
    db.session.commit()
    flash('Maître supprimé avec succès.', 'success')
    return redirect(url_for('maitre.liste'))


@bp_maitre.route('/exporter')
def exporter():
    """Exporte la liste affichée (filtrée par q si présent, sinon complète)."""
    q = request.args.get('q', '').strip()
    maitres = _filtrer_maitres(q)

    entetes = ['Matricule', 'Prenom', 'Nom', 'Telephone']
    lignes = [
        [m.matricule, m.prenom, m.nom, m.telephone or '']
        for m in maitres
    ]
    return exporter_csv('maitres.csv', entetes, lignes)


@bp_maitre.errorhandler(MaitreIntrouvableException)
def gerer_maitre_introuvable(e):
    flash(str(e), 'danger')
    return redirect(url_for('maitre.liste'))


@bp_maitre.errorhandler(SuppressionImpossibleException)
def gerer_suppression_impossible(e):
    flash(str(e), 'danger')
    return redirect(url_for('maitre.liste'))