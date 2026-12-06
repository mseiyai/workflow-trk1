# Issue 006: Create tasks and update their status

## Problem

The shop owner needs to record new work and move it through its statuses.

## Scope

Use temporary server-memory storage initialized from the sample JSON.
Do not introduce a database, authentication, or deployment.

## Acceptance criteria

- [ ] POST /tasks accepts a title and returns 201.
- [ ] The server assigns a unique ID and defaults status to pending.
- [ ] Titles are trimmed and must contain 1–200 characters.
- [ ] Blank titles and unexpected request fields return 422.
- [ ] PATCH /tasks/{id} changes only status.
- [ ] Invalid or missing status values return 422.
- [ ] Updating an unknown task returns 404.
- [ ] Reads, filters, and summaries reflect successful writes.
- [ ] Tests use independent application state.
- [ ] The dashboard creates tasks and changes statuses.
- [ ] Write controls are disabled while their request is pending.
- [ ] Failed creation preserves the entered title and shows an error.
- [ ] Creation clears dashboard filters so the new task is visible.
- [ ] Restarting the server restores the sample dataset.
- [ ] The sample JSON remains unchanged.