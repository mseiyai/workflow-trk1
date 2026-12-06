# Issue 004: Read-only task API

## Problem

The future dashboard needs an HTTP interface for reading tasks and counts.

## Scope

Read the existing sample JSON file.
Reuse the existing filtering and summary functions.
Do not implement writes, a database, authentication, or deployment.

## Acceptance criteria

- [ ] GET /health returns 200 and {"status": "ok"}.
- [ ] GET /tasks returns the four sample tasks.
- [ ] GET /tasks?status=pending returns tasks 1 and 4 in order.
- [ ] Unknown status filters return 422.
- [ ] GET /summary returns pending=2, in_progress=1, done=1.
- [ ] POST /tasks returns 405.
- [ ] Existing 11 tests continue passing.
- [ ] New endpoint tests pass.
- [ ] After the exercise, /summary supports an optional status filter.
- [ ] Existing business logic and sample JSON remain unchanged.

## Verification

    python -m unittest discover -s tests -v
    python -m backend.summary
    python -m pip check

Also run the server and verify the endpoints with HTTP requests.
