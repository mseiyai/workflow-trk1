# workflow-trk1

A learning project for tracking work in a small stationery business.

## Intended workflow

Create a task, move it through its statuses, and view dashboard totals.

## Task statuses

- pending
- in_progress
- done

## Current implementation

Python functions count tasks and filter them by status.
A local read-only FastAPI service exposes health, tasks, and summary endpoints.
Tasks are read from the sample JSON file.
No frontend, write endpoints, database, or authentication is implemented yet.

## Planned technology

Python/FastAPI, React/TypeScript, PostgreSQL, and Docker.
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

Read-only endpoints:

- GET /health
- GET /tasks
- GET /tasks?status=pending
- GET /summary
- GET /summary?status=pending

Use only synthetic sample data. This is not a production deployment.