# Book API

REST API desenvolupada amb Django REST Framework per a la practica de backend, Docker, MySQL, GitHub Actions, Docker Hub i desplegament a AWS EC2.

## Funcionalitats

- Registre d'usuaris amb correu, usuari i contrasenya.
- Inici de sessio amb JWT Bearer Token.
- 2 endpoints publics per consultar categories i llibres.
- 2 endpoints privats per crear llibres i ressenyes amb token valid.
- Base de dades MySQL en contenidor Docker.
- Pipeline de GitHub Actions per executar tests, publicar la imatge a Docker Hub i desplegar a EC2.

## Endpoints

| Metode | URL | Tipus | Descripcio |
| --- | --- | --- | --- |
| GET | `/api/health/` | Public | Comprovar estat de l'API |
| POST | `/api/auth/register/` | Public | Registrar usuari |
| POST | `/api/auth/login/` | Public | Obtenir `access` i `refresh` token |
| GET | `/api/categories/` | Public | Llistar categories |
| GET | `/api/books/` | Public | Llistar llibres |
| POST | `/api/books/` | Privat | Crear llibre |
| POST | `/api/reviews/` | Privat | Crear ressenya |
| GET | `/api/auth/profile/` | Privat | Veure perfil autenticat |

## Execucio local amb Docker

```bash
docker compose up --build
```

L'API queda disponible a:

```text
http://localhost:8000
```

El contenidor crea dades inicials automaticament. Usuari de prova:

```text
username: admin
password: Admin123!
```

## Exemples per Postman

### Registre

`POST http://localhost:8000/api/auth/register/`

```json
{
  "username": "alumne",
  "email": "alumne@example.com",
  "password": "Password123!"
}
```

### Login

`POST http://localhost:8000/api/auth/login/`

```json
{
  "username": "alumne",
  "password": "Password123!"
}
```

La resposta conte un `access` token. Als endpoints privats cal afegir la capcalera:

```text
Authorization: Bearer <access_token>
```

### Crear llibre privat

`POST http://localhost:8000/api/books/`

```json
{
  "title": "Tirant lo Blanc",
  "author": "Joanot Martorell",
  "isbn": "9788476600079",
  "publication_year": 1490,
  "category": 1
}
```

### Crear ressenya privada

`POST http://localhost:8000/api/reviews/`

```json
{
  "book": 1,
  "rating": 5,
  "comment": "Molt recomanable."
}
```

## Tests

```bash
python manage.py test
```

## Variables de GitHub Actions

Cal configurar aquests secrets al repositori:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `EC2_HOST`
- `EC2_USER`
- `EC2_SSH_KEY`
- `SECRET_KEY`
- `DATABASE_PASSWORD`
- `MYSQL_ROOT_PASSWORD`

## Gestio de branques recomanada

- `main`: branca estable amb desplegament automatic.
- `dev`: integracio de funcionalitats abans de publicar.
- `feature/auth-jwt`: registre i autenticacio.
- `feature/library-endpoints`: models i endpoints de llibres.
- `feature/docker-deploy`: Docker, GitHub Actions i EC2.

Per a la memoria, cal adjuntar captures de les branques, commits, merges, execucions de GitHub Actions, Docker Hub, EC2 i crides Postman.
