# Lesson 4 · Dependency injection

**Goal:** share reusable logic between endpoints by providing dependencies with
FastAPI's `Depends`.

## Key ideas

A dependency is a function that FastAPI runs before an endpoint. Its return
value is passed to the endpoint, so shared work can be defined once and reused
by multiple routes.

In this lesson, `current_user` supplies user data to both `/profile` and
`/dashboard`. The `verify_token` dependency in `auth.py` checks a request
header and raises `HTTPException` with `401 Unauthorized` when the token is
missing or does not match.

The fixed token is only a teaching example. Do not use hard-coded tokens or
this pattern as production authentication.

## Run it

From this lesson's directory, start the dependency-injection example:

```powershell
uvicorn main:app --reload
```

Open `/docs` and try `GET /profile` and `GET /dashboard` to see the shared
dependency in action.

The token example is a separate app in `auth.py`. Stop the first server, then
start that app:

```powershell
uvicorn auth:app --reload
```

Open `/docs` again and try:

- `GET /secure-data` with no token to receive a `401` response.
- `GET /secure-data` with the demo token configured in `verify_token` to see
  the authorized response.

## Practice

Create a dependency that returns a shared setting, such as a page-size limit,
and use it in two endpoints. Change the dependency's value and confirm both
endpoints receive the update.

**Next:** [Lesson 5 — Middleware](../L5/LESSON_GUIDE.md)
