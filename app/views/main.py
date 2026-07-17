# app/views/main.py
from flask import Blueprint, render_template

bp_main = Blueprint('main', __name__)

@bp_main.route('/')
def dashboard():
    from app.models.classe import Classe
    from app.models.talibe import Talibe
    total_talibes = Talibe.query.count()
    total_classes = Classe.query.count()
    return render_template('dashboard.html',
                           total_talibes=total_talibes, 
                           total_classes=total_classes)


