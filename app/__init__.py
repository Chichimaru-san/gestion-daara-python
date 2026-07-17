from flask import Flask

from app.extension import csrf, db, migrate
from config import config



def create_app(nom_config="dev"):
    app = Flask(__name__)

    app.config.from_object(config.get(nom_config, config['development']))

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # --- IMPORTATION DES MODÈLES POUR LE METADATA DE SQLALCHEMY ---
    from app.models.maitre import Maitre
    from app.models.classe import Classe
    from app.models.talibe import Talibe

    # --- BLUEPRINTS ---
    from app.views.main import bp_main
    from app.views.talibe import bp_talibe
    from app.views.classe import bp_classes
    from app.views.maitre import bp_maitre

    app.register_blueprint(bp_main)
    app.register_blueprint(bp_talibe)
    app.register_blueprint(bp_classes)
    app.register_blueprint(bp_maitre)

    return app