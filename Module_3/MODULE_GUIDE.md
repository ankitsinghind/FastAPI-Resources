# Module 3 · Persistence

Learn how to keep API data in a database instead of only in memory.

## Module outcome

By the end of this module, you will be able to connect to SQLite, use
SQLAlchemy sessions, create basic CRUD routes, and understand a simple async
route.

## Before you begin

- Complete [Module 1](../Module_1/MODULE_GUIDE.md) and know the basics of
  FastAPI routes and dependencies.
- Install SQLAlchemy for Lessons 2 and 3:

  ```powershell
  python -m pip install sqlalchemy
  ```

SQLite is included with Python, so Lesson 1 needs no extra package.

## Lesson path

| Lesson | Topic | You will practise |
| --- | --- | --- |
| [01 · SQLite connection](./L1/LESSON_GUIDE.md) | Connect with Python's `sqlite3` | Create a database and table |
| [02 · SQLAlchemy connection](./L2/LESSON_GUIDE.md) | Engine, model, and session | Create a table and provide a database session |
| [03 · Database CRUD](./L3/LESSON_GUIDE.md) | Create, read, update, and delete | Manage Todo records |
| [04 · Async basics](./L4/LESSON_GUIDE.md) | `async` and `await` | Wait without blocking the event loop |

## Run a lesson

Open a terminal in the lesson's folder and run:

```powershell
uvicorn main:app --reload
```

Use <http://127.0.0.1:8000/docs> to try the routes. Each lesson runs as a
separate example. Lessons 1–3 create their own `test.db` file in the lesson
folder; their data is not shared.

## Module checkpoint

Extend the Todo CRUD example with a `completed` update route. Confirm that a
record remains in the database after stopping and restarting the server.

**Next:** [Module 4 — Authentication](../Module_4/MODULE_GUIDE.md)
