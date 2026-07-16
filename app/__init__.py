


from flask import Flask

from config import DevelopmentConfig
from app.extension import db, migrate


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
  
    from app.views.main import bp_main
    from app.views.maitre import bp_maitre

    app.register_blueprint(bp_main)
    app.register_blueprint(bp_maitre)
    return app