from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extension import db
from app.models.classe import Classe
from app.models.maitre import Maitre
from app.forms.classe import ClasseForm
from app.exceptions import (
    ClasseIntrouvableException,
    ClasseDejaExistanteException,
    SuppressionImpossibleException
)
from app.utils.csv_exporter import exporter_csv

# Déclaration du Blueprint avec le préfixe d'URL correspondant
bp_classes = Blueprint('classes', __name__, url_prefix='/classes')


@bp_classes.route('/')
def lister():
    q = request.args.get('q', '').strip()

    query = Classe.query

    # Filtre de recherche par libellé ou code
    if q:
        query = query.filter(
            (Classe.libelle.ilike(f'%{q}%')) |
            (Classe.code.ilike(f'%{q}%'))
        )

    classes = query.order_by(Classe.libelle).all()
    return render_template('classes/liste.html', classes=classes, q=q)


@bp_classes.route('/nouveau', methods=['GET', 'POST'])
def creer():
    form = ClasseForm()
    form.maitre_matricule.choices = [
        (m.matricule, f"{m.prenom} {m.nom}") for m in Maitre.query.order_by(Maitre.nom).all()
    ]

    if form.validate_on_submit():
        try:
            # Vérification de l'unicité de la clé primaire (saisie utilisateur)
            if db.session.get(Classe, form.code.data):
                raise ClasseDejaExistanteException(form.code.data)

            nouvelle_classe = Classe(
                code=form.code.data,
                libelle=form.libelle.data,
                niveau=form.niveau.data,
                maitre_matricule=form.maitre_matricule.data
            )
            db.session.add(nouvelle_classe)
            db.session.commit()

            flash('La classe a été ajoutée avec succès.', 'success')
            return redirect(url_for('classes.lister'))

        except ClasseDejaExistanteException as e:
            db.session.rollback()
            flash(str(e), 'danger')

    return render_template('classes/formulaire.html', form=form, classe=None)


@bp_classes.route('/<code_classe>/modifier', methods=['GET', 'POST'])
def modifier(code_classe):
    """
    Formulaire de modification d'une classe existante.
    Le code d'une classe (clé primaire) est en lecture seule dans le template.
    """
    classe = db.session.get(Classe, code_classe)
    if not classe:
        raise ClasseIntrouvableException(code_classe)

    # On lie le formulaire à l'instance existante
    form = ClasseForm(obj=classe)

    # Alimentation de la liste déroulante des maîtres
    form.maitre_matricule.choices = [
        (m.matricule, f"{m.prenom} {m.nom}") for m in Maitre.query.order_by(Maitre.nom).all()
    ]

    if form.validate_on_submit():
        try:
            # Mise à jour des valeurs
            classe.libelle = form.libelle.data
            classe.niveau = form.niveau.data
            classe.maitre_matricule = form.maitre_matricule.data

            db.session.commit()
            flash('La classe a été modifiée avec succès.', 'success')
            return redirect(url_for('classes.lister'))

        except Exception as e:
            db.session.rollback()
            flash(f"Une erreur est survenue lors de la modification : {str(e)}", 'danger')

    return render_template('classes/formulaire.html', form=form, classe=classe)


@bp_classes.route('/<code_classe>/supprimer', methods=['POST'])
def supprimer(code_classe):
    """
    Supprime une classe si elle ne possède pas de talibés rattachés.
    """
    classe = db.session.get(Classe, code_classe)
    if not classe:
        raise ClasseIntrouvableException(code_classe)

    try:
        # Règle métier : Suppression INTERDITE si la classe contient au moins un talibé
        if len(classe.talibes) > 0:
            raise SuppressionImpossibleException(
                f"Suppression impossible : La classe '{classe.libelle}' contient encore des talibés."
            )

        db.session.delete(classe)
        db.session.commit()
        flash('La classe a été supprimée avec succès.', 'success')

    except SuppressionImpossibleException as e:
        flash(str(e), 'danger')
    except Exception as e:
        db.session.rollback()
        flash(f"Erreur lors de la suppression : {str(e)}", 'danger')

    return redirect(url_for('classes.lister'))


@bp_classes.route('/exporter')
def exporter():
    q = request.args.get('q', '').strip()

    query = Classe.query
    if q:
        query = query.filter(
            (Classe.libelle.ilike(f'%{q}%')) |
            (Classe.code.ilike(f'%{q}%'))
        )

    classes = query.order_by(Classe.libelle).all()

    # Préparation des en-têtes et des lignes de données pour le CSV
    entetes = ['Code', 'Libellé', 'Niveau', 'Nom Enseignant / Maître']
    lignes = []

    for c in classes:
        maitre_nom = f"{c.maitre.prenom} {c.maitre.nom}" if c.maitre else "Non assigné"
        lignes.append([
            c.code,
            c.libelle,
            c.niveau,
            maitre_nom
        ])

    # Génération du nom de fichier dynamique avec la date et l'heure actuelles
    nom_fichier = f"classes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    return exporter_csv(nom_fichier, entetes, lignes)