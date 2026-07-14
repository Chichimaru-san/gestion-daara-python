"""
Instances des extensions Flask.
Creees ici sans etre liees a une application, puis initialisees
dans app/__init__.py via init_app(app) (pattern "application factory").
"""

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
