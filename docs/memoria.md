# Practica REST API amb Docker i desplegament a AWS EC2

## Portada

- Estudiant: Alvaro Jimenez Lillo
- Modul: Desenvolupament al núvol
- Professor: Carles Canals Gozálvez
- Projecte: Book API
- Data: 04/05/2026

## Index

1. Introduccio
2. Metodologia
3. Desenvolupament de la REST API
4. Dockeritzacio
5. Gestio de branques
6. Pipeline de desplegament
7. Proves amb Postman
8. Conclusions
9. Bibliografia

## 1. Introduccio

L'objectiu de la practica ha estat desenvolupar una REST API amb un framework backend modern. En aquest projecte s'ha utilitzat Django REST Framework per crear una API de gestio d'un cataleg de llibres, amb registre d'usuaris, inici de sessio amb Bearer Token, endpoints publics i endpoints privats.

## 2. Metodologia

S'han utilitzat Django REST Framework, JSON Web Tokens, MySQL, Docker, Docker Compose, GitHub Actions, Docker Hub i una instancia AWS EC2. El desenvolupament s'ha organitzat amb branques descriptives i integracio mitjancant pull requests.

## 3. Desenvolupament de la REST API

L'API inclou els endpoints seguents:

| Endpoint | Metode | Acces | Funcio |
| --- | --- | --- | --- |
| `/api/auth/register/` | POST | Public | Registrar un usuari |
| `/api/auth/login/` | POST | Public | Iniciar sessio i obtenir token |
| `/api/categories/` | GET | Public | Consultar categories |
| `/api/books/` | GET | Public | Consultar llibres |
| `/api/books/` | POST | Privat | Crear llibres |
| `/api/reviews/` | POST | Privat | Crear ressenyes |

Afegir captura: resposta correcta del registre.

Afegir captura: resposta correcta del login amb token.

Afegir captura: resposta correcta dels endpoints publics.

Afegir captura: resposta correcta dels endpoints privats amb Bearer Token.

Afegir captura: error 401 quan es crida un endpoint privat sense token.

## 4. Dockeritzacio

L'aplicacio s'ha dockeritzat amb dos contenidors: un contenidor per a l'aplicacio Django i un contenidor MySQL. La configuracio es troba als fitxers `Dockerfile` i `docker-compose.yml`.

Afegir captura: contenidors iniciats amb `docker compose ps`.

## 5. Gestio de branques

S'ha proposat una estructura basada en `main`, `dev` i branques `feature/...`. Els canvis s'integren amb pull requests per mantenir una branca principal estable.

Afegir captura: historial de commits.

Afegir captura: branques creades i merges.

## 6. Pipeline de desplegament

El workflow `.github/workflows/deploy.yml` executa tests, construeix la imatge Docker, la publica a Docker Hub i desplega l'aplicacio a AWS EC2 mitjancant SSH i Docker Compose.

URL Docker Hub: `https://hub.docker.com/r/USUARI/book-api`

IP publica EC2: `http://IP_PUBLICA`

Afegir captura: execucio correcta de GitHub Actions.

Afegir captura: imatge publica a Docker Hub.

Afegir captura: API accessible des de la IP publica.

## 7. Proves amb Postman

Les crides s'han provat amb Postman. Els endpoints publics retornen dades sense autenticacio, mentre que els endpoints privats requereixen la capcalera `Authorization: Bearer <token>`.

Afegir captures numerades de totes les crides.

## 8. Conclusions

La practica ha permes consolidar la creacio d'una API REST, l'autenticacio amb Bearer Token, l'ús de base de dades, la dockeritzacio, la gestio de branques i el desplegament automatitzat amb GitHub Actions, Docker Hub i AWS EC2.

## 9. Bibliografia

- Django REST Framework documentation.
- Simple JWT documentation.
- Docker documentation.
- GitHub Actions documentation.
- AWS EC2 documentation.
