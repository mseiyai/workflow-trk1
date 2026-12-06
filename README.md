# workflow-trk1

A learning project for tracking work in a small stationery business.

## Intended workflow

Create a task, move it through its statuses, and view dashboard totals.

## Task statuses

- pending
- in_progress
- done

## Current implementation

A local Python program reads sample tasks and counts them by status.
A reusable Python function filters tasks by status.
Unit tests cover counting and filtering behavior.
No web interface, HTTP API, or database is implemented yet.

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
