from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.exceptions import ProgressionIntrouvableException
from app.extension import db
from app.forms.progression import ProgressionForm
from app.models.progression import Progression
from app.models.talibe import Talibe
from app.utils.csv_exporter import exporter_csv

bp_progressions = Blueprint("progressions", __name__, url_prefix="/progressions")


def _filtrer_requete():
    mot = request.args.get("mot", "").strip()
    query = Progression.query

    if mot:
        query = query.join(Talibe).filter(
            db.or_(
                Progression.sourate.ilike(f"%{mot}%"),
                Talibe.nom.ilike(f"%{mot}%"),
                Talibe.prenom.ilike(f"%{mot}%"),
            )
        )

    return query.order_by(Progression.date_evaluation.desc())


@bp_progressions.route("/")
def lister():
    page = request.args.get("page", 1, type=int)
    pagination = _filtrer_requete().paginate(page=page, per_page=5, error_out=False)
    return render_template(
        "progressions/liste.html",
        progressions=pagination.items,
        pagination=pagination,
        q=request.args.get("mot", ""),
    )


@bp_progressions.route("/nouveau", methods=["GET", "POST"])
def creer():
    form = ProgressionForm()
    form.talibe_matricule.choices = [("", "-- Sélectionnez une classe --")] + [
        (t.matricule, f"{t.prenom} {t.nom}") for t in Talibe.query.all()
    ]

    if form.validate_on_submit():
        prog = Progression(
            sourate=form.sourate.data,
            nombre_versets=form.nombre_versets.data,
            date_evaluation=form.date_evaluation.data,
            observations=form.observations.data,
            talibe_matricule=form.talibe_matricule.data,
        )
        db.session.add(prog)
        db.session.commit()
        flash("Progression ajoutée !", "success")
        return redirect(url_for("progressions.lister"))
    return render_template("progressions/formulaire.html", form=form, progression=None)


@bp_progressions.route("/<int:id>/modifier", methods=["GET", "POST"])
def modifier(id):
    prog = db.session.get(Progression, id)
    if not prog:
        raise ProgressionIntrouvableException(id)

    form = ProgressionForm(obj=prog)
    form.talibe_matricule.choices = [
        (t.matricule, f"{t.prenom} {t.nom}") for t in Talibe.query.all()
    ]

    if form.validate_on_submit():
        form.populate_obj(prog)
        db.session.commit()
        flash("Mise à jour réussie.", "success")
        return redirect(url_for("progressions.lister"))
    return render_template("progressions/formulaire.html", form=form, progression=prog)


@bp_progressions.route("/<int:id>/supprimer", methods=["POST"])
def supprimer(id):
    prog = db.session.get(Progression, id)
    if not prog:
        raise ProgressionIntrouvableException(id)
    db.session.delete(prog)
    db.session.commit()
    flash("Supprimé.", "success")
    return redirect(url_for("progressions.lister"))


@bp_progressions.route("/exporter")
def exporter():
    entetes = ["Talibe", "Sourate", "Versets", "Date", "Observations"]

    progs = _filtrer_requete().all()

    lignes = []
    for p in progs:
        lignes.append(
            [
                f"{p.talibes.prenom} {p.talibes.nom}",
                p.sourate,
                p.nombre_versets,
                p.date_evaluation.strftime("%d/%m/%Y"),
                p.observations or "",
            ]
        )

    return exporter_csv(
        f"progressions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv", entetes, lignes
    )
