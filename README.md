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

Docker Compose can run the API and a separate PostgreSQL database. The
frontend still runs through Vite on the host.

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

Start the backend from the repository root using either the factory command
in [API development](#api-development) or the
[Docker Compose setup](#docker-compose-lesson-9). Both use host port `8001`,
so run only one API at a time.

Start the frontend from frontend/ in another terminal:

    npm run dev

Open http://127.0.0.1:5173.

Vite forwards /api requests to FastAPI during development.
A production deployment will require separate routing configuration.

Frontend checks, from frontend/:

    npm run lint
    npm run build

Lint and build success checks the source and production bundle, but it does
not provide browser interaction test coverage. Verify dashboard behavior in a
browser separately.

## GitHub and CI (Lesson 10)

GitHub Actions runs these three CI jobs for pull requests and pushes to
`main`, and when the workflow is started manually:

- Backend tests and migrations
- Frontend lint and build
- Container builds

CI uses Python 3.13 for the backend job and Node 24 for the frontend job. The
backend job creates a disposable PostgreSQL role and test database using CI-only
credentials. Those temporary credentials are safe only for the isolated CI
runner and are not local database credentials. Keep local development and test
passwords private, supply them through the documented environment variables,
and never commit them.

Before opening a pull request, check that populated environment files are not
tracked. Run this from the repository root:

    python scripts/check_tracked_env.py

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

## Docker Compose (Lesson 9)

Run the Compose commands from the repository root, where `compose.yaml` and
`.env.compose` live. Define `dc` in your Bash session as a shortcut that loads
the Compose environment file. The path is relative to your current directory,
so return to the repository root before running `dc` from a frontend terminal.

```bash
dc() { docker compose --env-file .env.compose "$@"; }
```

On first setup, copy the example, which contains empty password settings.

```bash
(umask 077; cp -n .env.compose.example .env.compose)
```

Fill in `TRK1_COMPOSE_ADMIN_PASSWORD` and `TRK1_COMPOSE_APP_PASSWORD` in the
ignored `.env.compose` with two distinct local passwords. Keep the populated
file out of Git. The database uses these settings when it first initializes
the volume. Editing the file later does not change passwords stored in an
existing database.

Build the images, start the services, and inspect the applied migration:

```bash
dc build db api
dc up --detach --wait api
dc logs migrate
dc exec api python -m alembic current
```

Compose waits for PostgreSQL to become healthy, runs `migrate` once, and starts
the API after the migration exits successfully. `alembic current` shows the
revision recorded in the Docker database. To load sample tasks, run this
explicitly after startup. It only inserts rows when the task table is empty.

```bash
dc exec api python -m backend.seed
```

The native WSL PostgreSQL cluster uses `127.0.0.1:55432` and hosts the native
development and test databases. In Compose, the API and migration service
connect to `db:5432` over the Compose network. The Docker database has its own
data in the `db_data` named volume, even though it uses the same
`workflow_trk1_dev` database name. Docker publishes the API at
`http://127.0.0.1:8001` and leaves PostgreSQL on the Compose network. Vite
still runs outside Docker with `npm run dev` from `frontend/` and forwards
`/api` requests to that host API port.

### Check persistence

With the Docker API running, create a synthetic task in the dashboard and note
its ID and status from `GET /tasks` at `http://127.0.0.1:8001/docs`. Then run
these commands from the repository root:

```bash
dc down
dc up --detach --wait api
.venv/bin/python scripts/check_container_api.py
```

Fetch `GET /tasks` again and confirm the same task ID and status are present.
The script checks that the API responds and that its summary matches the
tasks. The task comparison verifies that the data survived container
recreation without reseeding.

**Keep the named volume.** Plain `dc down` removes the containers and keeps
`db_data`. Running `dc down --volumes` or removing the volume directly deletes
the Docker database and its tasks.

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
