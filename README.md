# Productivity Notes API

## Description
A Flask REST API for a productivity app where users keep private notes. It uses
session-based authentication and bcrypt password hashing. Users can only see and
change their own notes.

## Installation
You need Python 3.14 and Pipenv.

```bash
pipenv install --dev
pipenv run flask db upgrade
pipenv run python seed.py
```

## Run
```bash
pipenv run python app.py
```
The API runs at http://127.0.0.1:5555

The seed file creates two users, `monicah` and `george`, with password `password123`.

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check the API is running |
| POST | `/signup` | Create an account (`username`, `password`, `password_confirmation`) |
| POST | `/login` | Log in (`username`, `password`) |
| GET | `/check_session` | Get the logged-in user |
| DELETE | `/logout` | Log out |
| GET | `/notes` | List your notes |
| POST | `/notes` | Create a note (`title`, `content`, optional `category`) |
| GET | `/notes/<id>` | View one of your notes |
| PATCH | `/notes/<id>` | Update one of your notes |
| DELETE | `/notes/<id>` | Delete one of your notes |

All `/notes` routes require you to be logged in.