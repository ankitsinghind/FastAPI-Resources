# Lesson 4 · CORS

**Goal:** allow a browser application on another origin to call the API.

## Run it

From this lesson's folder, start the API:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> and call `GET /`. The route itself is not
protected, but the CORS middleware controls which browser origins may read its
response.

## Key ideas

- CORS is enforced by the browser, not by curl or Swagger UI.
- `CORSMiddleware` adds the required response headers for cross-origin requests.
- `allow_origins` is a list of exact frontend origins.
- `allow_methods=["*"]` allows every HTTP method.
- `allow_headers=["*"]` allows every requested header.
- `allow_credentials=True` allows browser credentials for approved origins.

The example permits requests from `http://localhost:5173`, a common local
Vite frontend origin.

## Practice

Run the API on port `8000` and add a frontend request from
`http://localhost:5173`. Change the allowed origin to match a frontend that
you run on a different port, then confirm that an origin not in the list is
blocked.

In production, keep the allowlist explicit. Avoid `allow_origins=["*"]` when
credentials are enabled.

**Previous:** [Lesson 3 - File uploads](../L3/LESSON_GUIDE.md)
**Next:** [Lesson 5 - Environment variables](../L5/LESSON_GUIDE.md)
