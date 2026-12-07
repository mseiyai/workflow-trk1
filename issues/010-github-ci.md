# Issue 010: GitHub continuous integration

## Problem

Changes need reproducible checks outside the developer's machine.

## Scope

Publish workflow-trk1 and add CI.
Do not deploy, publish container images, or change account spending limits.

## Acceptance criteria

- Backend CI uses Python 3.13 and a disposable PostgreSQL 17 service.
- The test database and role match the integration-test safety checks.
- Alembic applies migrations before tests.
- Tests finish without leaving task rows.
- Private environment files are rejected if tracked.
- Frontend lint and build run using npm ci and Node 24.
- Both Docker images build.
- The API image imports successfully and runs as non-root.
- The workflow uses read-only repository permissions.
- All three PR jobs pass before the user chooses to merge.
- CI passes for the resulting main commit.
