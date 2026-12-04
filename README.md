# Ksynerx

## Run locally (with Docker Compose)

Copy the example environment file, then start the application and database:

```sh
cp .env.example .env
docker compose up --build
```

The `/health` endpoint returns `{"status":"ok"}` when the application
is ready. Set `APP_PORT` in `.env` to change the host port. The included database
credentials are for local development only.

Stop the services with `docker compose down`.

## Generate a database migration

Start PostgreSQL before generating a revision; Alembic compares the models with
the live database. Copy `.env.example` to `.env` first if you have not already.

```sh
uv run alembic revision --autogenerate -m "something something here"
```

and then apply the migration with:

```sh
uv run alembic upgrade head
```

Generated revisions are written to `alembic/versions/` and are available in
the repository. Review the generated revision before
applying it. If `DATABASE_URL` is set, Alembic uses that URL instead of the
individual PostgreSQL environment variables; it must point to a database
reachable from the command's environment. The local command uses
`POSTGRES_HOST_PORT` as its host-side PostgreSQL port.