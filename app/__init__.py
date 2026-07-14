import os
from flask import Flask

from config import config
from app.extension import db, migrate, csrf


def create_app(config_name=None):
    """
    Application factory : cree et configure l'application Flask.
    """
    app = Flask(__name__)

    config_name = config_name or os.getenv('FLASK_CONFIG', 'default')
    app.config.from_object(config[config_name])

    # Initialisation des extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # --- Import des modeles ---
    # Necessaire pour que Flask-Migrate detecte toutes les tables.
    from app.models import maitre, classe, talibe, progression  # noqa: F401

    # --- Enregistrement des blueprints ---
    from app.views.main import bp_main
    app.register_blueprint(bp_main)

    # A DECOMMENTER par chacun quand son blueprint sera pret :
    # from app.views.maitre import bp_maitres
    # app.register_blueprint(bp_maitres)

    # from app.views.classe import bp_classes
    # app.register_blueprint(bp_classes)

    # from app.views.talibe import bp_talibes
    # app.register_blueprint(bp_talibes)

    # from app.views.progression import bp_progressions
    # app.register_blueprint(bp_progressions)

    return app