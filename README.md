# Users REST API - Project 2

A database-backed REST API built with FastAPI, SQLAlchemy, and SQLite.

## Stack

- Python 3.x
- FastAPI
- SQLAlchemy 2.0 (ORM)
- SQLite (persistent storage)
- Pydantic (validation)
- Uvicorn

## How to Run

pip install -r requirements.txt
uvicorn main:app --reload

## Endpoints

| Method | Route       | Success | Error    |
| ------ | ----------- | ------- | -------- |
| POST   | /users      | 201     | 409, 422 |
| GET    | /users      | 200     | —        |
| GET    | /users/{id} | 200     | 404      |
| PUT    | /users/{id} | 200     | 404      |
| DELETE | /users/{id} | 204     | 404      |
| GET    | /health     | 200     | —        |

## Example Request

POST /users
{"email": "test@example.com", "age": 24, "is_active": true}

## Example Response

{"id": 1, "email": "test@example.com", "age": 24,
"is_active": true, "created_at": "2026-07-12T00:00:00"}

## Key Concepts

- Data persists across server restarts via SQLite
- Duplicate emails return 409 Conflict
- ORM handles all SQL — no raw queries
- Pydantic separates API schema from DB model
