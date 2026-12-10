# Payment Webhook Gateway

Payment Webhook Gateway is a FastAPI service for receiving, validating, deduplicating, and forwarding payment-provider webhooks.

Payment providers can deliver the same event more than once, and unverified events can cause incorrect payment updates. This gateway solves that by acting as a reliable boundary: it verifies provider signatures before accepting a webhook, records events idempotently by provider and event ID, and forwards only valid events to the application that owns the payment state.

## Planned architecture

```text
Payment provider
      |
      | signed HTTP webhook
      v
FastAPI gateway
  - signature and timestamp verification
  - provider-specific parsing
  - idempotency lookup and persistence
  - retry/dead-letter handling
      |
      | verified, deduplicated event
      v
Destination application or queue
```

The repository is organized as an asynchronous FastAPI application:

- `main.py` — application setup, middleware, lifespan hooks, and route registration
- `routes/` — HTTP endpoints, including the `/health` health check
- `core/` — configuration, logging, middleware, exception handling, security, dependencies, and database setup
- `db/` — SQLAlchemy models and repositories for persistent webhook state
- `services/` — provider integrations and webhook processing orchestration
- `schema/` — request and response models
- `migrations/` — Alembic database migrations
- `tests/` — automated tests

The intended webhook flow is:

1. Receive the raw webhook payload and provider headers.
2. Verify the signature and replay timestamp using the provider's secret.
3. Derive an idempotency key from the provider and event ID.
4. Atomically store or retrieve the event so concurrent retries produce the same result.
5. Forward the verified event to the configured destination.
6. Retry failed deliveries and retain failed events for inspection or replay.

Webhook processing, provider-specific verification, forwarding, and database models are planned capabilities and are not yet complete in this repository. The current application exposes `/health` and API documentation at `/docs`.

## Prerequisites

- Python 3.11+
- PostgreSQL
- `pip`

## Run locally

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure PostgreSQL:

Create a PostgreSQL database and set `DATABASE_URL_SYNC` to its connection string in a `.env` file at the project root:

```dotenv
DATABASE_URL_SYNC=postgresql://USER:PASSWORD@HOST:5432/DATABASE
```

The application converts this synchronous URL to the `postgresql+asyncpg` form used by SQLAlchemy.

4. Start the API:

```bash
uvicorn main:app --reload
```

The service will be available at:

- API docs: <http://localhost:8000/docs>
- Health check: <http://localhost:8000/health>

## Run with Docker

```bash
docker build -t payment-webhook-gateway .
docker run --rm -p 8000:8000 \
  -e DATABASE_URL_SYNC='postgresql://USER:PASSWORD@HOST:5432/DATABASE' \
  payment-webhook-gateway
```

## Database migrations

Apply migrations with Alembic:

```bash
alembic upgrade head
```

## Tests

```bash
pytest
```
