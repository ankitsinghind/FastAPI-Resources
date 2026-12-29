# Module 4 · Authentication

Learn how an API checks a user's password, creates a JWT, and protects a route.

## Module outcome

By the end of this module, you will be able to hash passwords, issue JWTs after
login, and require a bearer token to access a protected endpoint.

## Before you begin

- Know how to create FastAPI routes and use `Depends`.
- Install the packages used in Lesson 2:

  ```powershell
  python -m pip install "python-jose[cryptography]" "passlib[bcrypt]" "python-multipart"
  ```

## Lesson path

| Lesson | Topic | You will practise |
| --- | --- | --- |
| [01 · Authentication basics](./L1/LESSON_GUIDE.md) | Create and verify JWTs | Log in and send a token to a protected route |
| [02 · Password hashing and OAuth2](./L2/LESSON_GUIDE.md) | Hash passwords and use bearer tokens | Log in with form data and access a protected route |
| [03 · File uploads](./L3/LESSON_GUIDE.md) | Upload and serve files | Save a file and access it through a static URL |
| [04 · CORS](./L4/LESSON_GUIDE.md) | Cross-origin browser access | Configure an approved frontend origin |
| [05 · Environment variables](./L5/LESSON_GUIDE.md) | Externalize configuration | Read secrets and CORS settings from `.env` |

## Run a lesson

Open a terminal in the lesson's folder and run:

```powershell
uvicorn main:app --reload
```

Use <http://127.0.0.1:8000/docs> to try its routes. Each lesson is a separate
example; stop the server with `Ctrl+C` before running another lesson.

## Module checkpoint

Update the Lesson 2 example to use a secret key stored outside the source code.
Then test that a wrong password is rejected and that a missing or invalid token
cannot access the protected route.

These lessons use demo users and in-memory data. They are for learning, not
production authentication.
