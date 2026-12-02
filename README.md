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