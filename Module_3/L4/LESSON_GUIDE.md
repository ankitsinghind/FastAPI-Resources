# Lesson 4 · Async basics

**Goal:** see how `async` and `await` work in a FastAPI route.

## Run it

From this lesson's folder, run:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> and call `GET /`. The example waits about
five seconds, then returns `{"message": "Async"}`.

## Key ideas

- `async def` defines a coroutine function.
- `await asyncio.sleep(5)` pauses this task without blocking the event loop.
- Async helps with waiting for I/O; it does not make CPU-heavy work run in
  parallel.

## Practice

Change the wait time and call the route again. Compare this non-blocking wait
with `time.sleep`, which blocks the thread.

**Next:** [Module 4 — Authentication](../../Module_4/MODULE_GUIDE.md)
