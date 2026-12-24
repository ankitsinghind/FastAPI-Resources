# Lesson 2 · SQLAlchemy connection

**Goal:** connect FastAPI to SQLite with SQLAlchemy and provide a database
session to a route.

## Install

```powershell
python -m pip install sqlalchemy
```

## Run it

From this lesson's folder, run:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> and call `GET /`. The app creates a `todos`
table and returns a database connection message.

## Key ideas

- The engine connects SQLAlchemy to `test.db`.
- The `Todo` class describes the database table.
- `get_db` creates a session and closes it after the request.
- `Depends(get_db)` provides the session to the route.

## Practice

Add a route that accepts a Todo title and uses the provided session to save a
row.

**Next:** [Lesson 3 — Database CRUD](../L3/LESSON_GUIDE.md)
