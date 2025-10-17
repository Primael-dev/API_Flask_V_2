# API_Flask

Auteur 

BANKOLE Primael M. William

Licence 

Ce projet est sous licence MIT.

---

## Description

Ce projet est un projet continuant la logique du projet précédent mais avec une BDD non stable

---

## Installation

1.  Ouvrez votre terminal et naviguez vers le dossier du projet **`Projet_4`**.

2.  Créez un environnement virtuel pour le projet :
    ```bash
    python -m venv env
    ```

3.  Activez cet environnement :
    * **Sur Windows :**
        ```bash
        env\Scripts\activate
        ```
    * **Sur macOS ou Linux :**
        ```bash
        source env/bin/activate
        ```

4.  Installez les modules nécessaires à l'exécution du programme à l'aide du fichier `requirements.txt` :
    ```bash
    pip install -r requirements.txt
    ```

---

## Utilisation

Une fois l'installation terminée et l'environnement activé, lancez le script en exécutant la commande suivante dans le terminal :

```bash
python app.py 
``` 
pour le test de l'Api avec Postman (recommandé)

```bash
pytest 
``` 
pour le test rapide et automatique de l'API

## Itinéraires
​
| Verbe | URL | Réponse réussie | Réponse erreur |
|-------|-----|----------------|----------------|
| GET | /api/v1/livres | 200 + [] | – |
| POST | /api/v1/livres | 201 + livre | 400 |
| GET | /api/v1/livres/<id> | 200 + livre | 404 |
| PUT | /api/v1/livres/<id> | 200 + livre | 400 / 404 |
| PATCH | /api/v1/livres/<id> | 200 + livre | 400 / 404 |
| DELETE | /api/v1/livres/<id> | 204 | 404 |

## Exemple de Corps de Requête (Payload)

Les routes POST, PUT, et PATCH attendent un corps de requête au format JSON.

    {
        
        "image": "https://images.example.com/miserables.jpg",
        "title": "Les",
        "price": 1,
        "available": "En stock (int\u00e9grale)",
        "rating": 5
    }
