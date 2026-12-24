# Lesson 1 · SQLite connection

**Goal:** create a SQLite database and table from a FastAPI application.

## Run it

From this lesson's folder, run:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> and call `GET /home`. It returns a message
confirming the example is connected to SQLite.

## Key ideas

- Python includes the `sqlite3` module; no database package is needed.
- The example creates `test.db` and a `users` table when the app starts.
- The database file is created in the current working folder.

## Practice

Add a column to the table definition, restart the application, and inspect the
database with a SQLite viewer.

**Next:** [Lesson 2 — SQLAlchemy connection](../L2/LESSON_GUIDE.md)
