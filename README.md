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

The separate `mock` Compose service provides a small product API for demos.
Faker creates ten sample products when the service starts; the data is in
memory and resets on restart. `MOCK_SEED` in `.env` defaults to `42`; use the
same seed to generate the same initial products and timestamps across runs.
Change the seed to generate a different dataset. Set `MOCK_PORT` in `.env` to
change its host port; by default it is available on `http://localhost:5001`.
Other Compose containers can reach it at `http://mock:5001`.

The product list is zero-based paged with `PageIndex` and `PageSize` (default
page size 10, maximum 200). Products use the same fields as the `products`
table: `product_id`, `sku`, `partner_sku`, `name`, `is_active`, `payload`,
`created_at`, and `updated_at`.

```sh
BASE_URL=http://localhost:5001 # replace the port if MOCK_PORT differs

# List the first page, or get a product by ID
curl "$BASE_URL/api/v1/Products?PageIndex=0&PageSize=5"
curl "$BASE_URL/api/v1/Products/1001"

# Activate or deactivate a product
curl -X PUT "$BASE_URL/api/v1/Products/1001/activate"
curl -X PUT "$BASE_URL/api/v1/Products/1001/deactivate"

# Rename a product
curl -X PATCH "$BASE_URL/api/v1/Products/1001" \
  -H 'Content-Type: application/json' \
  -d '{"name":"Updated product name"}'
```

See the interactive API docs at `http://localhost:5001/docs`. Or just go there to test.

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