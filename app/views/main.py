# app/views/main.py
from flask import Blueprint, render_template

bp_main = Blueprint('main', __name__)

@bp_main.route('/')
def dashboard():
    from app.models.classe import Classe
    from app.models.maitre import Maitre
    from app.models.progression import Progression
    from app.models.talibe import Talibe
    total_maitres = Maitre.query.count()
    total_classes = Classe.query.count()
    total_talibes = Talibe.query.count()
    total_progressions = Progression.query.count()
    return render_template('dashboard.html',
                           total_talibes=total_talibes, 
                           total_progressions=total_progressions,
                           total_classes=total_classes,
                           total_maitres=total_maitres)


