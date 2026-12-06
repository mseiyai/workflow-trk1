# workflow-trk1

A learning project for tracking work in a small stationery business.

## Intended workflow

Create a task, move it through its statuses, and view dashboard totals.

## Task statuses

- pending
- in_progress
- done

## Current implementation

The Python/FastAPI backend stores tasks in PostgreSQL. The API supports
listing and creating tasks, updating their statuses, and viewing live status
counts through `GET /summary`. Created tasks and status changes survive API
restarts and development reloads when the API reconnects to the same database.
The React/TypeScript dashboard displays tasks and status totals, with status
filtering and title search.

## Planned technology

Docker is planned for a later lesson.

## Run locally

From the repository root, activate the virtual environment:

    source .venv/bin/activate

Print counts from `data/tasks.json` with the JSON sample utility:

    python -m backend.summary

The utility reads the sample file only. Use `GET /summary` for live counts
from PostgreSQL.

## API development

Activate the virtual environment and install dependencies:

    source .venv/bin/activate
    python -m pip install -r requirements.txt

Set the `DB_*` variables and apply the development migrations described below.
Then start the local development server in factory mode so Uvicorn calls
`create_app()` to build the API:

    python -m uvicorn backend.app:create_app --factory --reload --host 127.0.0.1 --port 8001

Interactive documentation:

    http://127.0.0.1:8001/docs

Endpoints:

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

Start the backend from the repository root in one terminal using the factory
command in [API development](#api-development).

Start the frontend from frontend/ in another terminal:

    npm run dev

Open http://127.0.0.1:5173.

Vite forwards /api requests to FastAPI during development.
A production deployment will require separate routing configuration.

Frontend checks, from frontend/:

    npm run lint
    npm run build

## PostgreSQL and migrations

The local setup uses PostgreSQL 17, cluster `workflow_trk1`, and port `55432`.
The development API and seed command use `DB_*` to connect to
`workflow_trk1_dev` as `workflow_trk1_owner`. The endpoint tests use `TEST_DB_*`
to connect to `workflow_trk1_test` as `workflow_trk1_test_owner`.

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
cluster running and the development database provisioned, apply migrations
explicitly from the repository root before starting the API. API startup
leaves schema changes and sample imports to these separate commands.

```bash
python -m alembic upgrade head
python -m alembic current
```

The first upgrade creates the `tasks` table. After migrating, you can
optionally import `data/tasks.json` into the development database:

    python -m backend.seed

The seed command inserts tasks only when the development `tasks` table is
empty. If tasks already exist, it skips the import and preserves them.

## Run the test suite

The full suite includes API endpoint tests that require a separate, migrated
`workflow_trk1_test` database with an empty `tasks` table. The tests insert
their own records and roll back their changes after each test.

From the repository root, activate the virtual environment and configure the
test connection. Enter the password for `workflow_trk1_test_owner` when prompted.

```bash
source .venv/bin/activate
export TEST_DB_HOST=127.0.0.1
export TEST_DB_PORT=55432
export TEST_DB_NAME=workflow_trk1_test
export TEST_DB_USER=workflow_trk1_test_owner
IFS= read -r -s -p 'Test PostgreSQL password: ' TEST_DB_PASSWORD
printf '\n'
export TEST_DB_PASSWORD
```

Alembic reads `DB_*` for either database. Once the test database is
provisioned, run its migration in a subshell (the commands in parentheses) so
the temporary `DB_*` settings apply only to the migration. Then run the suite
using the `TEST_DB_*` settings above.

```bash
(
    export DB_HOST="$TEST_DB_HOST" DB_PORT="$TEST_DB_PORT"
    export DB_NAME="$TEST_DB_NAME" DB_USER="$TEST_DB_USER"
    export DB_PASSWORD="$TEST_DB_PASSWORD"
    python -m alembic upgrade head
)
python -m unittest discover -s tests -v
```
