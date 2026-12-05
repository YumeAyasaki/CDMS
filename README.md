# Ksynerx

## Run locally (with Docker Compose)

Copy the example environment file, then start the application, database, and mock service:

```sh
cp .env.example .env
docker compose up --build
```

The main app's `/health` endpoint returns `{"status":"ok"}` when the application
is ready. Set `APP_PORT` in `.env` to change the app's host port. The included
database credentials are for local development only.

Stop the services with `docker compose down`.

## Mock inventory service

The separate `mock` Compose service provides a small, read-only inventory API
for demos. Faker creates ten sample inventory items when the service starts;
the data is in memory and resets on restart. Set `MOCK_PORT` in `.env` to
change its host port; by default it is available on `http://localhost:5001`.
Other Compose containers can reach it at `http://mock:5001`.

```sh
BASE_URL=http://localhost:5001 # replace the port if MOCK_PORT differs

# List inventory
curl "$BASE_URL/inventory"

# Get one product's inventory
curl "$BASE_URL/inventory/1001"
```

Or tbh, just go straight to the docs endpoint: `http://localhost:5001/docs`.

Each item includes a `product_id`, `sku`, `available_quantity`, and `location`.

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