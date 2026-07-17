from flask import Flask

from app.extension import csrf, db, migrate
from config import config


<<<<<<< HEAD

def create_app(nom_config="dev"):
    app = Flask(__name__)
    app.config.from_object(config.get(nom_config, config['development']))

=======
def create_app(nom_config="dev"):
    app = Flask(__name__)
    
    app.config.from_object(config.get(nom_config, config['development']))
    
>>>>>>> origin/Vyjin
    db.init_app(app)
    migrate.init_app(app,db)
    csrf.init_app(app)
    
<<<<<<< HEAD
    from app.views.classe import bp_classe
    from app.views.main import bp_main
    from app.views.maitre import bp_maitre
    from app.views.talibe import bp_talibe

    app.register_blueprint(bp_main)
    app.register_blueprint(bp_maitre)
    app.register_blueprint(bp_classe)
    app.register_blueprint(bp_talibe)
    
=======
    from app.views.main import bp_main
    from app.views.progression import bp_progressions
    app.register_blueprint(bp_main)
    app.register_blueprint(bp_progressions)

    # TODO (tes camarades) : décommenter une fois leurs blueprints remplis
    # from app.views.talibe import bp_talibe
    # from app.views.maitre import bp_maitre
    # from app.views.classe import bp_classe
    # app.register_blueprint(bp_talibe)
    # app.register_blueprint(bp_maitre)
    # app.register_blueprint(bp_classe)

>>>>>>> origin/Vyjin
    return app