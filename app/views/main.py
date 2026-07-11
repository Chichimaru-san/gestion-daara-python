# app/views/main.py
from flask import Blueprint, render_template

bp_main = Blueprint('main', __name__)

@bp_main.route('/')
def hello():
    return render_template('dashboard.html')