# conftest.py
import pytest
import sqlite3
from pathlib import Path
import sys
import os

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from functions.routes import app as create_app

# Chemin vers la base de données de test
TEST_DB_PATH = Path(__file__).resolve().parent / "test_livres.db"


@pytest.fixture(scope="function")
def test_db():
    #Fixture pour créer et nettoyer la base de données de test
    # Supprimer la base si elle existe déjà
    if TEST_DB_PATH.exists():
        try:
            TEST_DB_PATH.unlink()
        except PermissionError:
            pass
    
    # Créer la table de test
    conn = sqlite3.connect(TEST_DB_PATH)
    cursor = conn.cursor()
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
    conn.commit()
    cursor.close()
    conn.close()
    
    yield TEST_DB_PATH
    
    # Nettoyer après les tests - forcer la fermeture des connexions
    import gc
    gc.collect()
    
    # Attendre un peu pour que Windows libère le fichier
    import time
    time.sleep(0.1)
    
    if TEST_DB_PATH.exists():
        try:
            TEST_DB_PATH.unlink()
        except PermissionError:
            # Si on ne peut pas supprimer, on vide juste la table
            try:
                conn = sqlite3.connect(TEST_DB_PATH)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM books")
                conn.commit()
                cursor.close()
                conn.close()
            except:
                pass


@pytest.fixture
def client(test_db, monkeypatch):
    #Fixture pour le client Flask de test
    # Modifier le chemin de la base de données pour utiliser celle de test
    monkeypatch.setattr('functions.models.DB_Path', test_db)
    
    # Créer l'application Flask
    flask_app = create_app()
    flask_app.config['TESTING'] = True
    
    with flask_app.test_client() as test_client:
        yield test_client
    
    # Forcer la fermeture des connexions après le test
    import gc
    gc.collect()


@pytest.fixture
def sample_book():
    #Fixture pour un livre exemple
    return {
        'image': 'https://example.com/book.jpg',
        'title': 'Test Book',
        'price': 19.99,
        'available': 10,
        'rating': 4.5
    }


@pytest.fixture
def populated_db(client, sample_book):
    #Fixture pour une base de données avec des livres
    # Ajouter quelques livres de test
    books = [
        {
            'image': 'https://example.com/book1.jpg',
            'title': 'Python pour débutants',
            'price': 29.99,
            'available': 5,
            'rating': 4.8
        },
        {
            'image': 'https://example.com/book2.jpg',
            'title': 'Flask en action',
            'price': 35.50,
            'available': 3,
            'rating': 4.2
        },
        {
            'image': 'https://example.com/book3.jpg',
            'title': 'Testing avec pytest',
            'price': 25.00,
            'available': 8,
            'rating': 4.9
        }
    ]
    
    for book in books:
        client.post('/api/v1/livres', json=book)
    
    yield client