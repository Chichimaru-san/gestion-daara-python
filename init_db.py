import os
from flask.cli import load_dotenv
from app import create_app, db

# Charger les variables d'environnement
load_dotenv()

# Créer l'application
app = create_app("development")

with app.app_context():
    print("Connexion à PostgreSQL et création des tables en cours...")
    try:
        # Cette commande force SQLAlchemy à créer toutes les tables
        # déclarées dans vos modèles s'il ne les trouve pas
        db.create_all()
        print("Félicitations ! Toutes les tables (y compris 'talibes') ont été créées avec succès.")
    except Exception as e:
        print("\nUne erreur est survenue lors de la création des tables :")
        print(e)