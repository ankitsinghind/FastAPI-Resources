# Lesson 1 · Authentication basics

**Goal:** create a JWT at login and check it before returning protected data.

## Try it

From this lesson's folder, run:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs>:

1. Call `POST /login` with username `admin` and password `1234`.
2. Copy the returned token.
3. Call `GET /dashboard` and provide the token in the `token` header.

## Key ideas

- The login route creates a JWT with the username in its payload.
- The dashboard route decodes the JWT before returning data.
- This first example reads the token from a header named `token`; Lesson 2 uses
  the standard `Authorization: Bearer ...` header.

## Practice

The login check in `main.py` uses `and` between its username and password
checks. Change it so that login is rejected when either value is incorrect,
then test a wrong username and a wrong password separately.

The secret and users in this lesson are hard-coded for demonstration only.

**Next:** [Lesson 2 — Password hashing and OAuth2](../L2/LESSON_GUIDE.md)
