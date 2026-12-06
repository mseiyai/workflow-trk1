# workflow-trk1

A learning project for tracking work in a small stationery business.

## Intended workflow

Create a task, move it through its statuses, and view dashboard totals.

## Task statuses

- pending
- in_progress
- done

## Current implementation

The Python/FastAPI backend loads tasks from the sample JSON file into memory.
The API supports listing and creating tasks, updating their statuses, and
viewing summary counts.
The React/TypeScript dashboard displays tasks and status totals, with status
filtering and title search.

## Planned technology

Connecting the API to PostgreSQL is planned for Lesson 8. Docker is planned
for a later lesson.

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

## PostgreSQL and migrations (Lesson 7)

The local setup uses PostgreSQL 17, cluster `workflow_trk1`, and port `55432`.
The development database is `workflow_trk1_dev`, owned by the non-superuser
role `workflow_trk1_owner`.

From the repository root, activate the virtual environment and set the five
variables listed in `.env.example`. In Bash, `read -s` hides the password as
you type. Enter the password for `workflow_trk1_owner` at the prompt and keep
it out of tracked files.

```bash
source .venv/bin/activate
export DB_HOST=127.0.0.1
export DB_PORT=55432
export DB_NAME=workflow_trk1_dev
export DB_USER=workflow_trk1_owner
IFS= read -r -s -p 'PostgreSQL password: ' DB_PASSWORD
printf '\n'
export DB_PASSWORD
```

Alembic applies and records versioned database schema changes. With the local
cluster running, use the same shell to list revisions, apply the schema, and
check the revision recorded in the database.

```bash
python -m alembic history
python -m alembic upgrade head
python -m alembic current
```

The first upgrade creates `tasks`. Once the database is at the latest
revision, repeating `python -m alembic upgrade head` applies no additional
changes. The API still uses in-memory storage in Lesson 7.

## Database schema

Set the documented database environment variables in the current terminal.
Supply DB_PASSWORD through hidden terminal input; never commit it.

Apply migrations:

    python -m alembic upgrade head

Check the applied revision and model comparison:

    python -m alembic current
    python -m alembic check

PostgreSQL schema preparation is complete, but the API still uses memory.
Connecting the API to PostgreSQL is Lesson 8.
