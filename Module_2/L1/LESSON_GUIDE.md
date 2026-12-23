# Lesson 1 · Response models

**Goal:** control the data an endpoint sends back to a client.

## Key ideas

A response model defines the public shape of an API response. In this example,
the internal `User` model includes a password, while `User_Response` exposes
only the user's name and age. FastAPI uses `response_model` to filter the
returned dictionary before sending it to the client.

This is useful for keeping sensitive values such as passwords, tokens, and
private keys out of API responses.

## Run it

```powershell
uvicorn main:app --reload
```

Open `/docs` and call `GET /`. The response contains `name` and `age`, but not
`password`.

## Practice

Add an `email` field to `User`, then decide whether it belongs in
`User_Response`. Test the endpoint and confirm that fields omitted from the
response model are not returned.

**Next:** [Lesson 2 — Status codes and responses](../L2/LESSON_GUIDE.md)
