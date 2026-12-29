# Lesson 3 · File uploads and static files

**Goal:** accept an uploaded file, save it on the server, and expose it through
a static-file URL.

## Run it

From this lesson's folder, start the API:

```powershell
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs>:

1. Use `POST /upload` and select a file.
2. Copy the returned `filename` or `file_url`.
3. Open `http://127.0.0.1:8000/files/{filename}` in a browser.

The example creates an `uploads` folder beside `main.py` if it does not exist.

## Key ideas

- `UploadFile` represents an uploaded file and provides a file-like interface.
- `File(...)` marks the upload as a required form field.
- `shutil.copyfileobj` streams file data into a file on disk.
- `StaticFiles` serves files under the `/files` URL prefix.
- `os.path.exists` and `HTTPException` handle missing files cleanly.

## Practice

Upload a file with the same name as an existing file and observe what happens.
Then update the route so that each upload receives a unique filename, or return
a clear `409 Conflict` response instead of replacing the existing file.

This example stores files in local disk storage. Use object storage or a
managed file service for production deployments.

**Previous:** [Lesson 2 - Password hashing and OAuth2](../L2/LESSON_GUIDE.md)
**Next:** [Lesson 4 - CORS](../L4/LESSON_GUIDE.md)
