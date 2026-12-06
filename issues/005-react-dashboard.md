# Issue 005: Read-only task dashboard

## Problem

The shop owner needs a browser interface for reading tasks and status totals.

## Scope

Use React, TypeScript, and the existing FastAPI endpoints.
Do not add write operations, a database, or deployment.

## Acceptance criteria

- [ ] The dashboard displays all four sample tasks.
- [ ] Selecting a status requests filtered tasks and filtered summary counts.
- [ ] Status totals describe the selected status.
- [ ] Loading is displayed while requests are pending.
- [ ] Request failures display an error and a Retry button.
- [ ] Empty results display a clear message.
- [ ] Outdated requests cannot overwrite newer results.
- [ ] The exercise adds case-insensitive title search.
- [ ] Title search narrows the list without changing API status totals.
- [ ] Frontend lint and build commands pass.
- [ ] Existing backend tests continue passing.
