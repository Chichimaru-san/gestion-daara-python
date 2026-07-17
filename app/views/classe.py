"""
Blueprint (controleur MVC) pour l'entite Classe.
Interroge directement la base via db.session / Model.query (pas de
couche repository intermediaire), conformement au sujet.
"""

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.exceptions import (
    ClasseDejaExistanteException,
    ClasseIntrouvableException,
    SuppressionImpossibleException,
)
from app.extension import db
from app.forms.classe import ClasseForm
from app.models.classe import Classe
from app.models.maitre import Maitre
from app.utils.csv_exporter import exporter_csv

bp_classe = Blueprint("classe", __name__, url_prefix="/classes")


def _charger_choix_maitres(form):
    """Alimente le SelectField maitre_matricule depuis la BDD (obligatoire, jamais de saisie libre)."""
    form.maitre_matricule.choices = [
        (m.matricule, f"{m.prenom} {m.nom}")
        for m in Maitre.query.order_by(Maitre.nom).all()
    ]

def _filtrer_classes(q):
    query = Classe.query
    if q:
        query = query.filter(
            Classe.libelle.ilike(f"%{q}%") | Classe.code.ilike(f"%{q}%")
        )
    return query.order_by(Classe.code)


@bp_classe.route("/")
def lister():
    q = request.args.get("q", "").strip()
    page = request.args.get("page", 1, type=int)
    pagination = _filtrer_classes(q).paginate(page=page, per_page=5, error_out=False)
    return render_template(
        "classes/liste.html",
        classes=pagination.items,
        pagination=pagination,
        q=q,
    )

@bp_classe.route("/nouveau", methods=["GET", "POST"])
def creer():
    form = ClasseForm()
    _charger_choix_maitres(form)

    if form.validate_on_submit():
        try:
            if db.session.get(Classe, form.code.data):
                raise ClasseDejaExistanteException(form.code.data)

            classe = Classe(
                code=form.code.data,
                libelle=form.libelle.data,
                niveau=form.niveau.data,
                maitre_matricule=form.maitre_matricule.data,
            )
            db.session.add(classe)
            db.session.commit()
            flash("Classe ajoutee avec succes.", "success")
            return redirect(url_for("classe.lister"))
        except ClasseDejaExistanteException as e:
            flash(str(e), "danger")

    return render_template("classes/formulaire.html", form=form, classe=None)


@bp_classe.route("/<code>/modifier", methods=["GET", "POST"])
def modifier(code):
    classe = db.session.get(Classe, code)
    if not classe:
        flash(str(ClasseIntrouvableException(code)), "danger")
        return redirect(url_for("classe.lister"))

    form = ClasseForm(obj=classe)
    _charger_choix_maitres(form)

    if request.method == "GET":
        # pre-selectionne le maitre actuel dans le SelectField
        form.maitre_matricule.data = classe.maitre_matricule

    if form.validate_on_submit():
        # le code (cle) reste en lecture seule : on ne le modifie jamais ici
        classe.libelle = form.libelle.data
        classe.niveau = form.niveau.data
        classe.maitre_matricule = form.maitre_matricule.data
        db.session.commit()
        flash("Classe modifiee avec succes.", "success")
        return redirect(url_for("classe.lister"))

    return render_template("classes/formulaire.html", form=form, classe=classe)


@bp_classe.route("/<code>/supprimer", methods=["POST"])
def supprimer(code):
    try:
        classe = db.session.get(Classe, code)
        if classe is None:
            raise ClasseIntrouvableException(code)
        print(classe.talibes)
        if classe.talibes:
            raise SuppressionImpossibleException(
                "Impossible de supprimer cette classe : elle contient encore des talibes."
            )
        db.session.delete(classe)
        db.session.commit()
        flash("Classe supprimee avec succes.", "success")
        return redirect((url_for("classe.lister")))
    except (ClasseIntrouvableException, SuppressionImpossibleException) as e:
        flash(str(e), "danger")
        return redirect(url_for("classe.lister"))


@bp_classe.route("/exporter")
def exporter():
    q = request.args.get("q", "").strip()
    classes = _filtrer_classes(q).all() 

    entetes = ["code", "libelle", "niveau", "maitre"]
    lignes = [
        [c.code, c.libelle, c.niveau or "", f"{c.maitre.prenom} {c.maitre.nom}"]
        for c in classes
    ]
    return exporter_csv("classes.csv", entetes, lignes)