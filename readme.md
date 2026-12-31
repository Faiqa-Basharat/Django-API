# Rohi Library API

A REST API for a small library, built with Django and Django REST Framework.

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

To use the admin panel, run `python manage.py createsuperuser`.

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/books/ | List all books |
| POST | /api/books/ | Add a book |
| GET | /api/books/<id>/ | Get one book |
| PUT | /api/books/<id>/ | Update all fields |
| PATCH | /api/books/<id>/ | Update some fields |
| DELETE | /api/books/<id>/ | Delete a book |
| GET | /api/books/?search=django | Search by title |
| GET | /api/books/?available=true | Available books only |
| GET | /api/books/stats/ | Library statistics |

## Postman Screenshots

### 201 OK
![200 OK]![alt text](image-2.png)

### 400 Bad Request
![400 Bad Request] ![alt text](image.png)

### 404 Not Found
![404 Not Found]![alt text](image-1.png)