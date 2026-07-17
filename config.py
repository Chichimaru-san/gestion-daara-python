import os
from urllib.parse import quote_plus


class BaseConfig:
    SECRET_KEY = os.getenv('SECRET_KEY', 'daara_hejg')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(BaseConfig):
    DEBUG = True
    password = quote_plus("admin@")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DEV_DATABASE_URL',
        f'postgresql+psycopg2://postgres:{password}@localhost:5432/db_daara_python'
    )

class ProductionConfig(BaseConfig):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}