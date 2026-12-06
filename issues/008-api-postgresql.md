# Issue 008: PostgreSQL-backed API

## Problem

Tasks must survive API restarts.

## Scope

Replace memory storage with PostgreSQL.
Keep the existing endpoints, validation, and response shapes.
Do not change the frontend or database schema.

## Acceptance criteria

- [ ] Each request gets its own database session.
- [ ] Successful writes commit before returning success.
- [ ] Failed transactions roll back.
- [ ] PostgreSQL generates IDs.
- [ ] Listing, filtering, and summaries read PostgreSQL.
- [ ] Tasks survive API restarts.
- [ ] Startup does not create tables or seed data.
- [ ] Sample seeding is an explicit command that preserves existing rows.
- [ ] Integration tests use a separate database and role.
- [ ] Test changes are rolled back without deleting existing data.
- [ ] Tests do not assume specific generated IDs.
- [ ] Existing test coverage is adapted rather than skipped.
- [ ] Frontend lint, build, and browser workflows still work.