from flask import Blueprint, render_template, request, redirect, url_for, flash

from app.extension import db
from app.models.maitre import Maitre
from app.forms.maitre import MaitreForm
from app.utils.csv_exporter import exporter_csv
from app.exceptions import (
    MaitreIntrouvableException,
    MaitreDejaExistantException,
    SuppressionImpossibleException,
)

bp_maitre = Blueprint('maitre', __name__, url_prefix='/maitres')


def _maitres_filtres(q: str):
    """Requête partagée par liste() et exporter() pour ne pas dupliquer le filtre."""
    query = Maitre.query
    if q:
        query = query.filter(
            Maitre.nom.ilike(f'%{q}%')
            | Maitre.prenom.ilike(f'%{q}%')
            | Maitre.matricule.ilike(f'%{q}%')
        )
    return query.order_by(Maitre.nom).all()


@bp_maitre.route('/')
def liste():
    q = request.args.get('q', '').strip()
    maitres = _maitres_filtres(q)
    return render_template('maitres/liste.html', maitres=maitres, q=q)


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
        # Le matricule reste en lecture seule : on ne le modifie jamais ici,
        # même si le champ readonly a été bidouillé côté client.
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

    # Règle métier (section 11 du sujet) : suppression interdite si le maître
    # encadre au moins une classe. À activer dès que la relation Classe existe :
    #
    # if maitre.classes:
    #     raise SuppressionImpossibleException(
    #         f"Impossible de supprimer {maitre.matricule} : il encadre encore des classes."
    #     )

    db.session.delete(maitre)
    db.session.commit()
    flash('Maître supprimé avec succès.', 'success')
    return redirect(url_for('maitre.liste'))


@bp_maitre.route('/exporter')
def exporter():
    """Exporte la liste affichée (filtrée par q si présent, sinon complète)."""
    q = request.args.get('q', '').strip()
    maitres = _maitres_filtres(q)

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