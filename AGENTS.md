# Instructions for workflow-trk1

## Project

This is a beginner learning project for a small stationery business.
Read README.md and docs/product.md before proposing changes.
Distinguish implemented features from planned features.

## Working style

- Explain unfamiliar concepts before using them.
- Keep changes small and limited to the requested lesson.
- Preserve existing work.
- Ask before adding third-party dependencies.
- Do not introduce frameworks or infrastructure ahead of the lesson.

## Verification

Run commands from the repository root using the project virtual environment:

- python -m backend.summary
- python -m unittest discover -s tests -v
- bash scripts/check-workspace.sh

Report which commands actually ran and their results.
Never report an unrun test as passing.

## Boundaries

Do not commit, push, merge, publish, or deploy unless I explicitly request it.
Do not store credentials or real customer information in the repository.

## Frontend verification

For frontend changes, run these commands from frontend/:

- npm run lint
- npm run build

Also verify the dashboard in the browser.
Do not report lint or build success as passing browser interaction tests.

## Database work

The API stores tasks in PostgreSQL. Apply schema changes explicitly through
Alembic. Do not create tables automatically at API startup or during test setup.
Do not drop databases or PostgreSQL clusters without explicit approval.
Never print passwords or commit populated credential files.

Database commands require the documented environment variables.

- Run integration tests only against the migrated `workflow_trk1_test`
  database as `workflow_trk1_test_owner`, configured through `TEST_DB_*`.
- Stop if the test configuration is missing or the target is incorrect. Never
  fall back to development database settings or credentials.
- Roll back each test's changes. Do not use destructive cleanup such as
  `DELETE`, `TRUNCATE`, or `DROP`. Stop if existing task rows are present.

## Docker work

Use the workflow-trk1 Compose project and explicit .env.compose file.
Never print populated environment files or rendered Compose secrets.
Keep .env.compose out of Git and Docker build contexts.

Do not delete database volumes or run broad Docker prune commands.
The API runs as a non-root user.
The application database role must not be a PostgreSQL superuser.
Migrations run in the separate migrate service, not API startup code.

Native WSL databases remain separate from the Compose database.

## CI and pull requests

Run the tracked-environment guard before publishing changes.
Do not report hosted CI success from local results alone.
Review the PR diff and the checks for its current head commit before merging.
Do not change billing limits or bypass repository rules.
