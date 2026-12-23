# Lesson 3 · Custom exception handling

**Goal:** define application-specific errors and return a consistent response
when they occur.

## Key ideas

FastAPI includes `HTTPException` for common HTTP errors. A custom exception is
useful when an application needs to describe a domain-specific failure, such
as a user not being found.

This lesson:

1. defines `User_Not_Found_Exception`;
2. raises it when the requested name is not `ankit`; and
3. registers a global handler that converts it into a `404` JSON response.

The handler keeps error formatting in one place, so route functions only need
to raise the relevant exception.

## Run it

```powershell
uvicorn main:app --reload
```

Try these requests in `/docs`:

- `GET /users/ankit` returns the user with a successful response.
- `GET /users/rohan` returns `404` with:

```json
{
  "status": "error",
  "message": "User rohan not found"
}
```

## Practice

Add a `Product_Not_Found_Exception` and a `/products/{name}` route. Register a
handler that returns the same `404` status but uses a product-specific message.

## Checkpoint reflection

1. What is the benefit of handling an exception globally?
2. Which part of the response is controlled by the exception handler?
3. When would `HTTPException` be enough instead of a custom exception?

**Next:** Complete the [Module 2 checkpoint](../MODULE_GUIDE.md#module-checkpoint).
