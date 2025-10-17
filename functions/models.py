#importation des librairies nécessaires
import sqlite3
from pathlib import Path

#chemin vers la bdd
BASE_DIR=Path(__file__).resolve().parent.parent
DB_Path=BASE_DIR / "db" / "livres.db"

#fonction d'affichage de tt les livres
def get_books():

    try:
        #connection et fermeture  avec with
        with sqlite3.connect(DB_Path) as conn:
            #retourner le resultat sous forme d'objet
            conn.row_factory = sqlite3.Row
            #mise en place du point d'entrée de la requete sql
            cursor=conn.cursor()
            #execution de la requete d'affichage de tout les livres
            cursor.execute("SELECT * FROM books")
            #récupération des livres dans books
            books=[dict(row) for row in cursor.fetchall()]
        #retourner les livres
        return books
    #capture des exceptions liées à sqlite3
    except sqlite3.Error as e:
        print(f"Erreur lors de la récupération des livres: {e}")
        #retourner une liste vide en cas d'erreur
        return []
        

#fonction d'ajout d'un livre
def post_book(image,title,price,available,rating):
    #connection et fermeture  avec with
    try:
        #connection et fermeture  avec with
        with sqlite3.connect(DB_Path) as conn:
            #mise en place du point d'entrée de la requete sql
            cursor=conn.cursor()
            #execution de la requete d'insertion
            cursor.execute('INSERT INTO books(image,title,price,available,rating) VALUES (?,?,?,?,?)',(image,title,price,available,rating))
            #enrégistrement
            conn.commit()
            #retourner la dernere ligne ajouter
            return cursor.lastrowid
    #capture des exceptions liées à sqlite3
    except sqlite3.Error as e:
        print(f"Erreur lors de l'ajout du livre: {e}")
        #ne rien retourner en cas d'erreur
        return None
    
        
#fonction d'affichage d'un seul livre en lui passant l'id
def book_view(book_id):
    try:
        #connection et fermeture  avec with
        with sqlite3.connect(DB_Path) as conn:
            #retourner le resultat sous forme d'objet
            conn.row_factory=sqlite3.Row
            #mise en place du point d'entrée de la requete sql
            cursor=conn.cursor()
            #execution de la requete d'affichage d'un livre unique
            cursor.execute('SELECT * FROM books WHERE id=?',(book_id,))   
            #récupération du livre unique
            book=cursor.fetchone() 
        #retourner le livre sous forme de dictionnaire si le le livre est bien recupérer sinon rien
        return dict(book) if book else None
    #capture des exceptions liées à sqlite3
    except sqlite3.Error as e:
        print(f"Erreur lors de la récupération du livre {book_id}: {e}")
        #retourner rien
        return None
    
    

#fonction de suppression de livre via id
def book_delete(book_id):
    try:
        #connection et fermeture  avec with
        with sqlite3.connect(DB_Path) as conn:
            #mise en place du point d'entrée de la requete sql
            cursor = conn.cursor()
            #execution de la requete de suppression du livre via id
            cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
            #enrégistrement 
            conn.commit()

            #vérifier qu'une ligne a été retirée, si oui return true sinon false
            if cursor.rowcount >0:
                return True
            else :
                return False
        
    #capture des exceptions liées à sqlite3
    except sqlite3.Error as e:
        print(f"Erreur lors de la suppression du livre {book_id}: {e}")
        #retourner False
        return False
    


#fonction de mis à jour du livre 
def update_book(book_id, **kwargs):
    
    try:
        #
        if not kwargs:
            return False
        
        #creation de la requete dynamique
        fields=', '.join([f"{key}=?"for key in kwargs.keys()])
        values = list(kwargs.values())
        values.append(book_id)

        #connection et fermeture avec with
        with sqlite3.connect(DB_Path) as conn:
            #mise en place du point d'entrée de la requete sql
            cursor=conn.cursor()
            #execution de la requete de mise à jour
            cursor.execute(f"UPDATE books SET {fields} WHERE id=?", values)
            #enrégistrement
            conn.commit()
            return cursor.rowcount >0

    #capture des exceptions sql
    except sqlite3.Error as e:
        print(f"Erreur lors de la mise à jour: {e}")
        return False

    
    

    

