# workflow-trk1

A learning project for tracking work in a small stationery business.

## Intended workflow

Create a task, move it through its statuses, and view dashboard totals.

## Task statuses

- pending
- in_progress
- done

## Current implementation

The Python/FastAPI backend reads tasks from the sample JSON file and provides
read-only endpoints for health, tasks, and summary counts.
The React/TypeScript dashboard displays tasks and status totals, with status
filtering and title search. Task creation and status updates are planned.

## Planned technology

PostgreSQL and Docker.
Each tool will be introduced when its lesson requires it.

## Run locally

From the repository root, activate the virtual environment:

    source .venv/bin/activate

Print task counts:

    python -m backend.summary

Run tests:

    python -m unittest discover -s tests -v

## API development

Activate the virtual environment and install dependencies:

    source .venv/bin/activate
    python -m pip install -r requirements.txt

Start the local development server:

    python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8001

Interactive documentation:

    http://127.0.0.1:8001/docs

endpoints:

- GET /health
- GET /tasks
- GET /tasks?status=pending
- GET /summary
- GET /summary?status=pending
- POST /tasks
- PATCH /tasks/{id}
Use only synthetic sample data. This is not a production deployment.

## Frontend development

Install dependencies from frontend/:

    npm ci

Start the backend from the repository root in one terminal:

    source .venv/bin/activate
    python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8001

Start the frontend from frontend/ in another terminal:

    npm run dev

Open http://127.0.0.1:5173.

Vite forwards /api requests to FastAPI during development.
A production deployment will require separate routing configuration.

Frontend checks, from frontend/:

    npm run lint
    npm run build

## Temporary storage

The API initializes an in-memory task list from data/tasks.json.
Creating tasks and changing statuses do not modify that file.
Browser refreshes preserve changes while the server remains running.
Server restarts and Python development reloads discard changes.

Run one server process for this lesson.
This is a synthetic-data learning application, not production storage.

The command-line summary still reads the original JSON seed file.
PostgreSQL persistence will be introduced in Lessons 7–8.