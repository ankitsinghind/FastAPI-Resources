# Lesson 3 · Database CRUD

**Goal:** create, read, update, and delete Todo records in SQLite.

## Install

```powershell
python -m pip install sqlalchemy
```

## Run it

From this lesson's folder, run:

```powershell
uvicorn main:app --reload
```

Use <http://127.0.0.1:8000/docs> to try the routes:

- `POST /todos/` creates a Todo using the `title` parameter.
- `GET /todos/` lists Todo records.
- `GET /todos/{todo_id}` reads one Todo.
- `PUT /todos/{todo_id}` updates its title.
- `DELETE /todos/{todo_id}` deletes it.

## Key ideas

- SQLAlchemy sessions perform database operations.
- `commit()` saves changes; `refresh()` reloads the saved row.
- A missing Todo returns `404 Not Found`.

## Practice

Create a Todo, update it, read it again, and then delete it. Try reading it
after deletion and confirm that the API returns `404`.

**Next:** [Lesson 4 — Async basics](../L4/LESSON_GUIDE.md)
