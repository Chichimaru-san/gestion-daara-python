from flask import Blueprint, render_template, flash, redirect, url_for, request, abort
from psycopg2 import IntegrityError
from app.forms.talibe import TalibeForm
from app.models.classe import Classe
from app.models.talibe import Talibe
from app.extension import db



bp_talibe = Blueprint('talibe', __name__, url_prefix="/talibes")

def _filtrer_requete():
    q = Talibe.query

    mot = request.args.get('mot')

    if mot:
        q = q.filter(
            Talibe.nom.ilike(f'%{mot}%') |
            Talibe.prenom.ilike(f'%{mot}%') |
            Talibe.telephone.ilike(f'%{mot}%')
        )

    return q.order_by(Talibe.nom.asc())


@bp_talibe.route("/")
def liste():
    page = request.args.get('page', 1, type=int)
    pagination = _filtrer_requete().paginate(page=page, per_page=5, error_out=False)
    return render_template(
        "talibes/liste.html",
        talibes=pagination.items,
        pagination=pagination,
        q=request.args.get('mot',''),
        )



@bp_talibe.route('/nouveau', methods=['GET','POST'])
def creer():
    from app.models.classe import Classe

    form = TalibeForm()
    
    classes = Classe.query.order_by(Classe.code).all()

    form.code_classe.choices = [
        (c.code, c.libelle)
        for c in classes
    ]
    
    if form.validate_on_submit():
        talibe = Talibe(
        matricule = form.matricule.data,
        prenom = form.prenom.data,
        nom = form.nom.data,
        date_naissance = form.date_naissance.data,
        nom_tuteur = form.nom_tuteur.data,
        telephone_tuteur = form.telephone_tuteur.data,
        classe =  Classe.query.filter_by(code=form.code_classe.data).first())

        if Talibe.query.filter_by(
                matricule=form.matricule.data
        ).first():
            flash("Ce matricule existe déjà.", "danger")
            return render_template(
                "talibes/formulaire.html",
                form=form
            )
        
        try:
            db.session.add(talibe)
            db.session.commit()
            flash("Talibe ajouté avec succés", 'success')
            return redirect(url_for("talibe.liste"))
        
        except IntegrityError:
            db.session.rollback()            
            flash ("Matricule déjà existant","danger")

    else:
        print(form.errors)
    return render_template(
        "talibes/formulaire.html",
        form=form,
    )

@bp_talibe.route('/<matricule>/modifier', methods=['GET','POST'])
def modifier(matricule):
    talibe = db.session.get(Talibe,matricule)
    if talibe is None:
        abort(404)

    form = TalibeForm(obj=talibe)
    classes = Classe.query.order_by(Classe.code).all()

    form.code_classe.choices = [
        (c.code, c.libelle)
        for c in classes
    ]

    if request.method == "GET":
        form.code_classe.data = talibe.classe_code

    if form.validate_on_submit():
        talibe.matricule = form.matricule.data
        talibe.prenom = form.prenom.data
        talibe.nom = form.nom.data
        talibe.date_naissance = form.date_naissance.data
        talibe.nom_tuteur = form.nom_tuteur.data
        talibe.telephone_tuteur = form.telephone_tuteur.data
        talibe.classe = Classe.query.filter_by(code=form.code_classe.data).first()

        db.session.commit()
        flash(f"Talibe ⟪ {matricule} ⟫ modifié", "success")
        return redirect((url_for('talibe.liste')))
    return render_template(
        "talibes/formulaire.html",
        form=form,
        talibe=talibe
    )




@bp_talibe.route('/<matricule>/supprimer', methods=['POST'])
def supprimer(matricule):
    talibe = db.session.get(Talibe, matricule)
    if talibe is None:
        abort(404)

    db.session.delete(talibe)
    db.session.commit()
    flash("Talibe supprimé avec succès", "success")
    return redirect(url_for('talibe.liste'))
