import os

# Chemin absolu du dossier racine du projet
basedir = os.path.abspath(os.path.dirname(__file__))


class BaseConfig:
    """Configuration commune a tous les environnements."""

    SECRET_KEY = os.getenv('SECRET_KEY', 'change-moi-en-production')
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(BaseConfig):
    """Configuration utilisee en developpement (local)."""

    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DEV_DATABASE_URL',
        'postgresql+psycopg2://postgres:motdepasse@localhost:5432/daara_python'
    )
    # Force l'encodage UTF-8 sur la connexion PostgreSQL : sans ca, les
    # caracteres accentues/speciaux peuvent etre mal enregistres selon
    # la configuration regionale de Windows.
    SQLALCHEMY_ENGINE_OPTIONS = (
        {'connect_args': {'client_encoding': 'utf8'}}
        if SQLALCHEMY_DATABASE_URI.startswith('postgresql')
        else {}
    )


class ProductionConfig(BaseConfig):
    """Configuration utilisee en production."""

    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'postgresql+psycopg2://postgres:motdepasse@localhost:5432/daara_python'
    )
    SQLALCHEMY_ENGINE_OPTIONS = (
        {'connect_args': {'client_encoding': 'utf8'}}
        if SQLALCHEMY_DATABASE_URI.startswith('postgresql')
        else {}
    )


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
