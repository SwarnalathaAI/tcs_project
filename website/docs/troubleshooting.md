---
sidebar_position: 6
---

# Troubleshooting

Common issues and their solutions for the AI Root Cause & Decision Agent mini project.

## Setup Issues

### `.env file not found`

Run the init step first:

```bash
make init
```

### Secrets not generated

If `.env` exists but values are empty, run:

```bash
make init
```

### Missing LLM API key

The analysis workflow needs a valid LLM key in `.env`. Add one of the supported provider keys, then restart the app.

## Port Conflicts

### Port already in use

Check which process is using the port:

```bash
# macOS/Linux
lsof -i :3000

# Windows
netstat -ano | findstr :3000
```

Free these common ports before starting the stack:

- 3000 - Frontend
- 5080 - API
- 5006 - RCA chatbot
- 5432 - PostgreSQL
- 6379 - Redis

## Container Issues

### Container won't start

Check container status and logs:

```bash
docker compose ps
docker logs aurora-server
```

### Out of memory

Increase Docker memory allocation in Docker Desktop. 8 GB or more is recommended.

### Build failures

Try a clean rebuild:

```bash
make nuke
make dev
```

## Database Issues

### Connection refused to PostgreSQL

1. Confirm the database container is running.
2. Check the PostgreSQL logs.
3. Verify `POSTGRES_HOST=postgres` and `POSTGRES_PORT=5432` in `.env`.

### Database reset needed

If the schema is out of sync, reset and rebuild:

```bash
make clean
make dev
```

## Frontend Issues

### White screen or loading forever

1. Check the browser console.
2. Verify the API is reachable:

```bash
curl http://localhost:5080/health
```

3. Check frontend logs.

### Authentication errors

Verify `AUTH_SECRET` and `FRONTEND_URL` in `.env`, then restart the frontend container.

## Getting Help

If the project still does not start:

1. Re-run `make init`
2. Restart the stack with `make down` and `make dev`
3. Share the exact error message and the relevant container logs
