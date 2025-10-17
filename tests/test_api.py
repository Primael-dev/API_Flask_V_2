# test_api.py
import pytest
import json


class TestRootEndpoint:
    #Tests pour la route racine de l'API
    
    def test_api_hello(self, client):
        #Test de la route de bienvenue
        response = client.get('/api')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        assert data['message'] == 'Hello ! My API is Runnig...'


class TestGetBooks:
    #Tests pour la récupération des livres
    
    def test_get_books_empty(self, client):
        #Test de récupération avec une base vide
        response = client.get('/api/v1/livres')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_books_populated(self, populated_db):
        #Test de récupération avec des livres existants
        response = populated_db.get('/api/v1/livres')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 3
        
        # Vérifier la structure du premier livre
        assert 'id' in data[0]
        assert 'title' in data[0]
        assert 'price' in data[0]
        assert 'available' in data[0]
        assert 'rating' in data[0]


class TestPostBook:
    #Tests pour l'ajout de livres
    
    def test_post_book_success(self, client, sample_book):
        #Test d'ajout réussi d'un livre
        response = client.post('/api/v1/livres', 
                              json=sample_book,
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert 'message' in data
        assert 'id' in data
        assert data['message'] == 'livre ajouté avec succées'
    
    def test_post_book_missing_fields(self, client):
        #Test d'ajout avec des champs manquants
        incomplete_book = {
            'title': 'Livre incomplet',
            'price': 15.99
        }
        response = client.post('/api/v1/livres', 
                              json=incomplete_book,
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'tous les champs sont requis' in data['error']
    
    def test_post_book_no_data(self, client):
        #Test d'ajout sans données
        response = client.post('/api/v1/livres', 
                              json=None,
                              content_type='application/json')
        assert response.status_code == 400


class TestGetSingleBook:
    #Tests pour la récupération d'un livre unique
    
    def test_get_book_success(self, populated_db):
        #Test de récupération d'un livre existant
        response = populated_db.get('/api/v1/livres/1')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == 1
        assert data['title'] == 'Python pour débutants'
    
    def test_get_book_not_found(self, client):
        #Test de récupération d'un livre inexistant
        response = client.get('/api/v1/livres/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert 'livre non trouvé' in data['error']


class TestUpdateBook:
    #Tests pour la mise à jour des livres
    
    def test_update_book_put_success(self, populated_db):
        #Test de mise à jour complète avec PUT
        updated_data = {
            'image': 'https://example.com/new_image.jpg',
            'title': 'Python Avancé',
            'price': 39.99,
            'available': 7,
            'rating': 5.0
        }
        response = populated_db.put('/api/v1/livres/1', 
                                   json=updated_data,
                                   content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        
        # Vérifier que la mise à jour a été effectuée
        response = populated_db.get('/api/v1/livres/1')
        book = json.loads(response.data)
        assert book['title'] == 'Python Avancé'
        assert book['price'] == 39.99
    
    def test_update_book_patch_partial(self, populated_db):
        #Test de mise à jour partielle avec PATCH
        partial_data = {
            'price': 24.99,
            'available': 15
        }
        response = populated_db.patch('/api/v1/livres/2', 
                                     json=partial_data,
                                     content_type='application/json')
        assert response.status_code == 200
        
        # Vérifier la mise à jour
        response = populated_db.get('/api/v1/livres/2')
        book = json.loads(response.data)
        assert book['price'] == 24.99
        assert book['available'] == 15
        assert book['title'] == 'Flask en action'  # Titre inchangé
    
    def test_update_book_not_found(self, client):
        #Test de mise à jour d'un livre inexistant
        updated_data = {'price': 29.99}
        response = client.put('/api/v1/livres/999', 
                             json=updated_data,
                             content_type='application/json')
        assert response.status_code == 404
    
    def test_update_book_no_data(self, populated_db):
        #Test de mise à jour sans données
        response = populated_db.put('/api/v1/livres/1', 
                                   json=None,
                                   content_type='application/json')
        assert response.status_code == 400


class TestDeleteBook:
    #Tests pour la suppression de livres
    
    def test_delete_book_success(self, populated_db):
        #Test de suppression réussie
        response = populated_db.delete('/api/v1/livres/1')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        
        # Vérifier que le livre a été supprimé
        response = populated_db.get('/api/v1/livres/1')
        assert response.status_code == 404
    
    def test_delete_book_not_found(self, client):
        #Test de suppression d'un livre inexistant
        response = client.delete('/api/v1/livres/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data


class TestIntegration:
    #Tests d'intégration complets
    
    def test_complete_crud_workflow(self, client, sample_book):
        #Test du workflow CRUD complet
        # CREATE
        response = client.post('/api/v1/livres', json=sample_book)
        assert response.status_code == 201
        book_id = json.loads(response.data)['id']
        
        # READ
        response = client.get(f'/api/v1/livres/{book_id}')
        assert response.status_code == 200
        book = json.loads(response.data)
        assert book['title'] == sample_book['title']
        
        # UPDATE
        updated_data = {'title': 'Updated Test Book', 'price': 25.99}
        response = client.patch(f'/api/v1/livres/{book_id}', json=updated_data)
        assert response.status_code == 200
        
        # Vérifier la mise à jour
        response = client.get(f'/api/v1/livres/{book_id}')
        book = json.loads(response.data)
        assert book['title'] == 'Updated Test Book'
        assert book['price'] == 25.99
        
        # DELETE
        response = client.delete(f'/api/v1/livres/{book_id}')
        assert response.status_code == 200
        
        # Vérifier la suppression
        response = client.get(f'/api/v1/livres/{book_id}')
        assert response.status_code == 404