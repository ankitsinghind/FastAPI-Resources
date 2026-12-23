# Lesson 5 · Middleware

**Goal:** run shared logic around requests and responses across the
application.

## Key ideas

HTTP middleware runs for each request before the route handler and again after
the handler returns a response. In this example, the middleware prints a
message when a request arrives, awaits `call_next(request)` to continue
processing, then prints another message before returning the response.

Middleware is useful for cross-cutting work such as request timing or
consistent access logging. Keep logs free of sensitive data, and always pass
the request to `call_next` and return its response when the middleware should
allow normal processing to continue.

## Run it

From this lesson's directory, start the example:

```powershell
uvicorn main:app --reload
```

Open `/docs` and call `GET /`. Check the server terminal to see the middleware
messages around the request.

## Practice

Update the middleware to include the request method and path in its messages.
Call two different routes and confirm the middleware runs for each request.
Do not log request headers, tokens, or other sensitive values.

**Next:** Complete the [Module 2 checkpoint](../MODULE_GUIDE.md#module-checkpoint).
