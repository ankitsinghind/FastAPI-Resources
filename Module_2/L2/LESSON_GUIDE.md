# Lesson 2 · Status codes and responses

**Goal:** communicate the result of an API operation with a meaningful HTTP
status code and response body.

## Key ideas

HTTP status codes describe what happened:

| Status | Meaning | Example |
| --- | --- | --- |
| `200 OK` | The request succeeded | Fetch users |
| `201 Created` | A resource was created | Create a user |
| `404 Not Found` | The requested resource does not exist | Unknown user ID |
| `500 Internal Server Error` | The server could not complete the request | Unexpected failure |

The example uses `status.HTTP_201_CREATED` for `POST /create_user` and
`HTTPException` for a missing user. FastAPI turns the exception into an error
response with the appropriate status code.

## Run it

```powershell
uvicorn main:app --reload
```

Try these requests in `/docs`:

- `POST /create_user` to see a `201` response.
- `GET /users` to see a successful list response.
- `GET /users/1` to find the known user.
- `GET /users/2` to receive a `404` error.

## Practice

Add a `DELETE /users/{user_id}` route. Return `204 No Content` when
`user_id` is `1`, and raise `HTTPException` with `404` for any other ID.

**Next:** [Lesson 3 — Custom exception handling](../L3/LESSON_GUIDE.md)
