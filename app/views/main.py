# app/views/main.py
from flask import Blueprint, render_template

bp_main = Blueprint('main', __name__)

@bp_main.route('/')
def dashboard():
    return render_template('dashboard.html')

@bp_main.route('/module')
def list():
    return render_template("progressions/formulaire.html")

