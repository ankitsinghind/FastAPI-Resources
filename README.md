# FastAPI Course

> Learn to build clear, validated Python APIs with FastAPI, one practical lesson at a time.

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-learning-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

This repository is a hands-on FastAPI course. Each lesson contains a small,
runnable example that focuses on one API concept. The examples intentionally
start simple and become more structured as the course progresses.

## Start here

### Requirements

- Python 3.8 or newer
- A terminal and a code editor
- Basic Python knowledge, including functions, dictionaries, and type hints

### Setup

```powershell
git clone https://github.com/ankitsinghind/FASTAPI.git
cd FASTAPI
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install "fastapi[standard]"
```

If PowerShell does not allow activation, run commands with
`.venv\Scripts\python.exe` instead.

### Run a lesson

Every lesson can be run independently:

```powershell
cd "Module_2\L3"
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs> to try the endpoint through FastAPI's
interactive Swagger UI. Stop the server with `Ctrl+C` before starting another
lesson.

## Course roadmap

| Module | Focus | Status |
| --- | --- | --- |
| [Module 1 — Foundations](./Module_1/MODULE_GUIDE.md) | Routes, parameters, request bodies, Pydantic, and CRUD | Available |
| [Module 2 — API behavior](./Module_2/MODULE_GUIDE.md) | Responses, errors, dependencies, and middleware | In progress |
| [Module 3 — Persistence](./Module_3/MODULE_GUIDE.md) | SQLite, SQLAlchemy, CRUD, and async basics | In progress |
| [Module 4 — Authentication](./Module_4/MODULE_GUIDE.md) | Password hashing, OAuth2, and JWT | In progress |
| Module 5 — Production APIs | Testing, deployment and observability | Planned |
| Module 6 — Capstone | Build and ship a complete API | Planned |

## Module guides

Each module guide links to its lesson guides and describes what to practise:

- [Module 1 — Foundations](./Module_1/MODULE_GUIDE.md): 8 lessons.
- [Module 2 — API behavior](./Module_2/MODULE_GUIDE.md): 5 lessons.
- [Module 3 — Persistence](./Module_3/MODULE_GUIDE.md): 4 lessons.
- [Module 4 — Authentication](./Module_4/MODULE_GUIDE.md): 2 lessons.

Install the extra packages when you reach each module:

Module 3:

```powershell
python -m pip install sqlalchemy
```

Module 4:

```powershell
python -m pip install "python-jose[cryptography]" "passlib[bcrypt]" "python-multipart"
```

## Learning loop

For each lesson:

1. Read the example and identify the route being demonstrated.
2. Run the application with Uvicorn.
3. Try both successful and failing requests in `/docs`.
4. Change one part of the example and observe the response.
5. Complete a small practice task before moving on.

For a module's learning goals and lesson path, see its `MODULE_GUIDE.md`.

## Repository layout

```text
FASTAPI/
├── Module_1/              # Foundations
│   ├── MODULE_GUIDE.md
│   └── L1/ ... L8/
├── Module_2/              # API design
│   ├── MODULE_GUIDE.md
│   └── L1/ ... L5/
├── Module_3/              # Persistence
│   ├── MODULE_GUIDE.md
│   └── L1/ ... L4/
├── Module_4/              # Authentication
│   ├── MODULE_GUIDE.md
│   ├── L1/                # JWT basics
│   └── L2/                # Password hashing and OAuth2
└── README.md              # Quick start and course overview
```