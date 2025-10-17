#Importation des librairies importantes
from flask import Flask, request,jsonify

#importation des fonctions depuis le fichier models.py contenu dans functions et de la fonction initialisant la bdd
from functions.models import get_books, post_book, book_view, book_delete, update_book
from functions.database import init_db


def app():
    #création de l'instance de l'applicaation Flask
    app=Flask(__name__)

    #initialisation de la bdd
    init_db()
    #route de la racine et la fonction de bienvenue sur l'api
    @app.route('/api')
    def hello():
        return jsonify({'message':'Hello ! My API is Runnig...'}),200


    #route concernant les methods 'post' et 'get' pour affichage de tout les livres et ajout d'un livre
    @app.route('/api/v1/livres', methods=['GET','POST'])
    def views_books():

        #vérifications des methods afin d'exécuter le bon code
        
        if request.method=='GET':
            books=get_books()
            return jsonify(books),200
        
        if request.method=='POST':
            #requete pour recuper les données
            data=request.get_json()

            #vérifications de la data récuperer
            fields=['image','title','price','available','rating']
            if not data or not all(field in data for field in fields):
                return jsonify({'error':'tous les champs sont requis'}),400
            
            # Ajout du livre
            book_id = post_book(
                data['image'],
                data['title'],
                data['price'],
                data['available'],
                data['rating']
            )

            if book_id:
                return jsonify({'message':'livre ajouté avec succées', 'id':book_id}),201
            else:
                return jsonify({"error":"erreur lors de la création du livre"}),500
        
    #route concernant les méthods 'get' (ce get pour un livre unique), 'put', 'delete' et 'patch' . L'url utilise l'id du livre 
    @app.route('/api/v1/livres/<book_id>',methods=['GET','PUT','DELETE','PATCH'])
    def single_book(book_id):

        #vérifications des methods afin d'exécuter le bon code

        #affichage livre
        if request.method=='GET':
            book=book_view(book_id)
            if book :
                return jsonify(book),200
            else:
                return jsonify({'error':'livre non trouvé'}),404
        
        if request.method in ['PUT','PATCH']:
            
            #récupération du json

            data=request.get_json()

            if not data:
                return jsonify({'error':'données manquants'}),400
            
            #mise à jur du livre
            success=update_book(book_id, **data)

            if success:
                return jsonify({'message': 'Livre mis à jour avec succès'}), 200
            else:
                return jsonify({'error': 'Livre non trouvé ou erreur lors de la mise à jour'}), 404


        if request.method=='DELETE':

            #suppression du livre
            success=book_delete(book_id)
            if success:
                return jsonify({'message': 'Livre supprimé avec succès'}), 200
            else:
                return jsonify({'error': 'Livre non trouvé'}), 404


    return app