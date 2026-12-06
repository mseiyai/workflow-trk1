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

PostgreSQL schema changes are managed through Alembic.
Do not create tables automatically at API startup.
Do not drop databases or PostgreSQL clusters without explicit approval.
Never print passwords or commit populated credential files.

Database commands require the documented environment variables.
The API remains in memory until Lesson 8.
