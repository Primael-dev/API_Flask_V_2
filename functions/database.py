import sqlite3
from pathlib import Path

# Chemin vers la base de données
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db" / "livres.db"


def init_db ():

    try:
        # Créer le dossier db s'il n'existe pas
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        
        # Connection et fermeture avec with
        with sqlite3.connect(DB_PATH) as conn:
            #mise en place du poitn d'entrée
            cursor = conn.cursor()
            #requéte de création de la bdd
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    image TEXT NOT NULL,
                    title TEXT NOT NULL,
                    price REAL NOT NULL CHECK(price >= 0),
                    available INTEGER NOT NULL,
                    rating REAL NOT NULL CHECK(rating >= 0 AND rating <= 5)
                )
            """)
            #enregistrement
            conn.commit()
        print("Base de données initialisée avec succès.")
    except sqlite3.Error as e:
        print(f"Erreur lors de l'initialisation de la base de données: {e}")


