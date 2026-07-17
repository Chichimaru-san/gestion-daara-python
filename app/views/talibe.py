from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.exceptions import TalibeDejaExistantException, TalibeIntrouvableException
from app.extension import db
from app.forms.talibe import TalibeForm
from app.models.classe import Classe
from app.models.talibe import Talibe
from app.utils.csv_exporter import exporter_csv

bp_talibe = Blueprint("talibe", __name__, url_prefix="/talibes")


def _filtrer_talibes():
    q = Talibe.query
    mot = request.args.get("mot", "").strip()
    if mot:
        q = q.filter(
            Talibe.nom.ilike(f"%{mot}%")
            | Talibe.prenom.ilike(f"%{mot}%")
            | Talibe.matricule.ilike(f"%{mot}%")
        )
    return q.order_by(Talibe.classe_code.asc(), Talibe.nom.asc())

@bp_talibe.route("/")
def liste():
    page = request.args.get("page", 1, type=int)
    pagination = _filtrer_talibes().paginate(page=page, per_page=5, error_out=False)
    return render_template(
        "talibes/liste.html",
        talibes=pagination.items,
        pagination=pagination,
        q=request.args.get("mot", "")
    )


@bp_talibe.route("/nouveau", methods=["GET", "POST"])
def creer():

    form = TalibeForm()

    form.code_classe.choices =  [("", "-- Sélectionnez une classe --")] + [(c.code, c.libelle) for c in Classe.query.all()]

    if form.validate_on_submit():
        talibe = Talibe(
            matricule=form.matricule.data,
            prenom=form.prenom.data,
            nom=form.nom.data,
            date_naissance=form.date_naissance.data,
            nom_tuteur=form.nom_tuteur.data,
            telephone_tuteur=form.telephone_tuteur.data,
            classe=Classe.query.filter_by(code=form.code_classe.data).first(),
        )
        
        try:
            if db.session.get(Talibe, form.matricule.data):
                raise TalibeDejaExistantException(form.matricule.data)
            
            db.session.add(talibe)
            db.session.commit()
            flash("Talibe ajouté avec succés", "success")
            
            return redirect(url_for("talibe.liste"))
        
        except TalibeDejaExistantException as e:
            flash(str(e), "danger")

    return render_template(
        "talibes/formulaire.html",
        form=form,
    )


@bp_talibe.route("/<matricule>/modifier", methods=["GET", "POST"])
def modifier(matricule):
    try:
        talibe = db.session.get(Talibe, matricule)
        if talibe is None:
            raise TalibeIntrouvableException(matricule)
        
        form = TalibeForm(obj=talibe)
        form.code_classe.choices = [(c.code, c.libelle) for c in Classe.query.all()]


        if request.method == "GET":
            form.code_classe.data = talibe.classe_code

        if form.validate_on_submit():
            talibe.prenom = form.prenom.data
            talibe.nom = form.nom.data
            talibe.date_naissance = form.date_naissance.data
            talibe.nom_tuteur = form.nom_tuteur.data
            talibe.telephone_tuteur = form.telephone_tuteur.data
            talibe.classe = Classe.query.filter_by(code=form.code_classe.data).first()

            db.session.commit()
            flash(f"Talibe ⟪ {matricule} ⟫ modifié", "success")
            return redirect((url_for("talibe.liste")))
        return render_template("talibes/formulaire.html", form=form, talibe=talibe)
    
    except TalibeIntrouvableException as e:
        flash(str(e),"danger")
        return redirect(url_for("talibe.liste"))
        
        

    


@bp_talibe.route("/<matricule>/supprimer", methods=["POST"])
def supprimer(matricule):
    talibe = db.session.get(Talibe, matricule)
    try:
        if talibe is None:
            raise TalibeIntrouvableException(matricule)

        db.session.delete(talibe)
        db.session.commit()
        flash("Talibe supprimé avec succès", "success")
        return redirect(url_for("talibe.liste"))
    except TalibeIntrouvableException as e:
        flash(str(e),"danger") 
        return redirect(url_for("talibe.liste"))

@bp_talibe.route("/exporter")
def exporter():
    entetes = [
        "Matricule",
        "Prenom",
        "Nom",
        "Date de naissance",
        "Classe"
    ]
    
    talibes = _filtrer_talibes().all()
    
    lignes = []
    for t in talibes:
        lignes.append([ t.matricule, t.prenom, t.nom, t.date_naissance.strftime("%d/%m/%Y") , t.classe.libelle ])
    
    
    return exporter_csv(f"talibes_{datetime.now()}.csv",entetes,lignes)