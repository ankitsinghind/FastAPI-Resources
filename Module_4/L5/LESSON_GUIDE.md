# Lesson 5 · Environment variables

**Goal:** move deployment settings such as secrets and CORS origins out of
application source code.

## Install packages

From the project folder, run:

```powershell
python -m pip install python-dotenv
```

## Run it

From this lesson's folder, start the API:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> and call `GET /`.

## Key ideas

- `load_dotenv()` reads key/value settings from `.env`.
- `config.py` centralizes access to environment-based settings.
- `SECRET_KEY`, `DB_URL`, and `ORIGIN` are examples of deployment settings.
- The CORS middleware reads the frontend origin from `Settings.origin`.
- Environment-specific values can change without editing the route code.

## Practice

Change `ORIGIN` in `.env`, restart the server, and confirm that the API applies
the new CORS setting. Then remove `SECRET_KEY` and `DB_URL` from the lesson
files and replace the example database and secret values with values local to
your environment.

Never commit a real `.env` file or secret key. Add `.env` to `.gitignore`, use
a dedicated secret manager in production, and provide a safe placeholder in
example documentation.

**Previous:** [Lesson 4 - CORS](../L4/LESSON_GUIDE.md)
