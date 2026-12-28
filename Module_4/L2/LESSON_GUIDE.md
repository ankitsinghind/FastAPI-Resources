# Lesson 2 · Password hashing and OAuth2

**Goal:** check a login form, return a JWT, and require that token to access a
protected route.

## Install packages

From the project folder, run:

```powershell
python -m pip install "python-jose[cryptography]" "passlib[bcrypt]" "python-multipart"
```

## Run it

From this lesson's folder, start the API:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> and try:

1. `POST /login` with username `admin` and password `1234`.
2. Copy the `access_token` from the response.
3. Use **Authorize** and enter the token, then call `GET /dashboard`.

## Key ideas

- Passlib hashes the stored password and checks a submitted password.
- `/login` accepts form fields and returns an access token.
- `OAuth2PasswordBearer` reads the token from the `Authorization: Bearer ...`
  header.
- `GET /dashboard` only returns data when the token is valid.

## Practice

Try logging in with the wrong password, then try the dashboard without a token.
Both requests should be rejected.

The example uses a dummy user and a hard-coded secret. Do not use these
settings for a real application.
