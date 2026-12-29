# File Upload and Static Files(Utility files that is to server to frontend)

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil # File copy, move, delete, etc.

app = FastAPI()

# STEP 1: Make uploads folder if it doesn't exist

UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# STEP 2: Static file-setup

#URL: http://127.0.0.1:8000/files/{filename}
app.mount("/files", StaticFiles(directory=UPLOAD_FOLDER), name="static")


# STEP 3: Uplaod file API

@app.post("/upload")
def upload_file(file: UploadFile = File(...)): # File Required
    filename = file.filename
    if not filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        return {
            "filename": filename,
            "message": "File uploaded successfully!", 
            "file_url": f"http://127.0.0.1:8000/files/{filename}"
        }


# STEP 4: Get file API

@app.get("/files/{filename}")
def get_file(filename: str):
    file_path = os.path.join(UPLOAD_FOLDER, filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return {
        "file_url": f"http://127.0.0.1:8000/files/{filename}"
    }    