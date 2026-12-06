# Issue 009: Containerize the API and PostgreSQL

## Scope

Package the existing API and a separate PostgreSQL database.
Keep the frontend running through Vite.
Do not modify existing WSL databases or application behavior.

## Acceptance criteria

- [ ] API dependencies and source are packaged in an image.
- [ ] The API runs as a non-root operating-system user.
- [ ] Database passwords are excluded from Git and build contexts.
- [ ] The application database role is not a PostgreSQL superuser.
- [ ] PostgreSQL is not published on a host port.
- [ ] The API is published only on host loopback port 8001.
- [ ] A healthy database is required before migrations run.
- [ ] Successful migration is required before the API starts.
- [ ] Sample seeding remains an explicit command.
- [ ] Tasks survive removing and recreating the containers.
- [ ] The database named volume is preserved.
- [ ] Existing application tests and frontend checks still pass.