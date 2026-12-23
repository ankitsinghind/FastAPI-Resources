# Module 2 · API behavior and reuse

Build on Module 1 by shaping API responses, handling errors, reusing logic
with dependencies, and running shared request processing with middleware.

## Module outcome

By the end of this module, you will be able to:

- control which fields an endpoint returns with `response_model`;
- choose an appropriate HTTP status code for a result;
- raise FastAPI's built-in `HTTPException`;
- define an application-specific exception;
- return a consistent response from a global exception handler;
- share logic between endpoints with `Depends`;
- use middleware to run logic around requests and responses.

## Before you begin

- Complete [Module 1](../Module_1/MODULE_GUIDE.md).
- Complete the setup in the [course guide](../COURSE_GUIDE.md#start-here).
- Keep <http://127.0.0.1:8000/docs> open while practising.

## Lesson path

| Lesson | Topic | You will practise |
| --- | --- | --- |
| [01 · Response models](./L1/LESSON_GUIDE.md) | Public response schemas | Hide fields that should not be returned |
| [02 · Status codes and responses](./L2/LESSON_GUIDE.md) | HTTP status codes and `HTTPException` | Represent success and failure explicitly |
| [03 · Custom exception handling](./L3/LESSON_GUIDE.md) | Application errors and global handlers | Standardise custom error responses |
| [04 · Dependency injection](./L4/LESSON_GUIDE.md) | `Depends` and reusable logic | Share a dependency between endpoints |
| [05 · Middleware](./L5/LESSON_GUIDE.md) | Request and response processing | Run shared logic for each request |

## Suggested workflow

For each lesson, from that lesson's directory:

1. Read the lesson guide.
2. Start the example with `uvicorn main:app --reload`.
3. Try successful and failing requests in `/docs`.
4. Inspect the response status and JSON body.
5. Complete the practice task before continuing.

## Module checkpoint

Create a small `/products/{product_id}` endpoint that:

1. returns a public response model without an internal field;
2. returns `201 Created` when a product is created;
3. raises `HTTPException` when a product is not found; and
4. uses a custom exception handler to return one consistent error shape;
5. uses a dependency to provide shared data to two endpoints; and
6. uses middleware to observe every request without logging sensitive data.

## What comes next

The next module will introduce persistence so API data can survive a server
restart.
