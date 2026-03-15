# 🚀 FastAPI Backend Template

A **simple but powerful** backend template built with FastAPI, featuring production-ready patterns for building scalable APIs.

## 📁 Project Structure

```
├── main.py                     # Application entrypoint
├── tasks.py                    # CLI task runner (invoke)
├── pyproject.toml              # Python dependencies & project config (uv)
├── Dockerfile                  # Docker build config
├── docker-compose.yml          # Docker compose config
├── .env.example                # Environment variables template
│
├── app/                        # Application layer
│   ├── Kernel.py               # FastAPI app initialization & lifespan
│   ├── controllers/            # Request handlers (thin layer)
│   ├── services/               # Business logic layer
│   ├── schemas/                # Pydantic request/response models (auto-loaded)
│   ├── models/                 # SQLAlchemy ORM models
│   ├── middleware/             # Security middleware (JWT, CORS, Signature, Role)
│   ├── utils/                  # Utility functions (HTTP response, signature, etc.)
│   ├── traits/                 # Reusable mixins (HTTP client, uploaders)
│   ├── generative/             # LLM/AI engine & manager (optional)
│   ├── command/                # Custom CLI commands (auto-discovered)
│   └── tools/                  # LangChain tools (optional)
│
├── config/                     # Configuration layer
│   ├── setting.py              # Pydantic Settings (env management)
│   ├── credentials.py          # Cloud credentials (GCP, etc.)
│   ├── logger.py               # Logging setup
│   ├── middleware.py            # CORS & APM middleware setup
│   ├── exception.py            # Global exception handlers
│   ├── routes.py               # Route registration & rate limiting
│   ├── ratelimit.py            # Redis-based rate limiter config
│   ├── redis.py                # Redis manager (async, serialization)
│   └── postgreDb.py            # PostgreSQL config (async + sync + auto-create DB)
│
├── core/                       # Framework core
│   ├── cache/                  # In-memory cache with TTL (singleton + decorator)
│   ├── queue/                  # Redis-backed reliable task queue (BRPOPLPUSH)
│   ├── scheduler/              # APScheduler cron job manager (decorator-based)
│   ├── distribution_lock/      # Redis distributed lock (async context manager)
│   ├── migrations/             # Alembic multi-DB migration engine
│   ├── entrypoint.py           # CLI entrypoints (seeder, migrations, commands)
│   ├── alembic.ini             # Alembic configuration
│   └── static.py               # CLI help text constants
│
├── routes/                     # Route definitions
│   ├── api/v1.py               # API v1 endpoints
│   └── cron.py                 # Scheduled tasks (cron jobs)
│
├── test/                       # Test suites
│   └── unit_test/              # Unit tests
│
├── seeder/                     # Database seeders
│   ├── config.json             # Seeder run order config
│   └── seed/                   # Seeder scripts
│
└── assets/                     # Static assets & datasets
    └── dataset/
```

## ✨ Features

### Core
- **FastAPI** with async support, auto-docs (Swagger/ReDoc)
- **Pydantic Settings** — type-safe env management with `.env` files
- **Versioned API routes** — `/api/v1/`, easily add `/api/v2/`
- **Global exception handling** — consistent error responses
- **Rate limiting** — Redis-based per-IP rate limiting via `fastapi-limiter`

### Security (4 middleware layers)
- **CORS Middleware** — origin validation at route dependency level
- **JWT Middleware** — HS256/RS256 token validation with configurable keys
- **Signature Middleware** — HMAC-SHA256 request signing with timestamp validation
- **Role Middleware** — composable role-based access control via JWT claims

### Database
- **PostgreSQL** — async (asyncpg) + sync (psycopg2) engines
- **Auto-create database** — automatically creates DB if it doesn't exist
- **SQLAlchemy ORM** — declarative models with async session support
- **Alembic migrations** — multi-database autogenerate with dynamic config discovery

### Caching & Queues
- **In-memory cache** — thread-safe singleton with fixed/sliding TTL + decorator
- **Redis manager** — async client with auto serialization (JSON/pickle)
- **Task queue** — reliable Redis queue with BRPOPLPUSH pattern, concurrency control
- **Distributed lock** — Redis-based async lock with Lua script for safety

### Scheduling
- **APScheduler** — cron job support with `@scheduled_task` decorator
- **Auto-discovery** — scans `routes/cron.py` for decorated tasks

### CLI Tooling (via `invoke`)
- `invoke db:seed` — run database seeders
- `invoke migrate:build --msg "description"` — create migration
- `invoke migrate:upgrade` — apply migrations
- `invoke migrate:fresh` — reset & rebuild migrations
- `invoke test` — run pytest
- `invoke command:*` — run custom commands from `app/command/`

### Generative AI (Optional)
- **LLM Manager** — lazy-loading, config-driven factory for multiple providers
- **Default configs** — JSON-based fallback model configurations
- Supports: **Vertex AI (Gemini)**, **Azure OpenAI**, **AWS Bedrock** (commented)

### DevOps
- **Docker** + **docker-compose** — production-ready containerization
- **Gunicorn** with Uvicorn workers
- **Health check** endpoint built-in

## 🚀 Quick Start

### 1. Clone & Setup
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 2. Install Dependencies
```bash
uv sync
# With optional groups:
uv sync --extra genai        # + Generative AI deps
uv sync --extra mongodb      # + MongoDB deps
uv sync --extra monitoring   # + APM deps
```

### 3. Run Development Server
```bash
uv run python main.py
# or
uv run uvicorn main:app --reload --port 8000
```

### 4. Run with Docker
```bash
docker network create app_network
docker-compose up --build
```

### 5. Run Tests
```bash
uv run invoke test
# or
uv run pytest --color=yes
```

## 📋 CLI Commands

```bash
uv run invoke --list           # List all available commands
uv run invoke migrate          # Show migration help
uv run invoke db               # Show seeder help
uv run invoke migrate:fresh    # Reset & rebuild all migrations
uv run invoke test             # Run all tests
```

## 🔒 Security Usage

### JWT Protected Route
```python
from app.middleware import JwtMiddleware
from fastapi import Depends

jwt_auth = JwtMiddleware(algo="HS256", key="JWT_HS_SECRET")

@router.get("/protected", dependencies=[Depends(jwt_auth)])
async def protected_route():
    return {"message": "Authenticated"}
```

### Role-Based Access
```python
from app.middleware import JwtMiddleware, RoleMiddleware

jwt_auth = JwtMiddleware()
admin_only = RoleMiddleware("admin", jwt_auth)

@router.get("/admin", dependencies=[Depends(admin_only)])
async def admin_route():
    return {"message": "Admin access"}
```

### Signature Protected Route
```python
from app.middleware import SignatureMiddleware

@router.post("/secure", dependencies=[Depends(SignatureMiddleware())])
async def secure_endpoint():
    return {"message": "Signature verified"}
```

## 📝 Adding New Features

### New API Endpoint
1. Create schema in `app/schemas/YourSchema.py`
2. Create service in `app/services/YourService.py`
3. Create controller in `app/controllers/YourController.py`
4. Add route in `routes/api/v1.py`

### New Database Model
1. Create model in `app/models/YourModel.py` (extend `Base` from `config.postgreDb`)
2. Run `invoke migrate:build --msg "add your_model table"`
3. Run `invoke migrate:upgrade`

### New Cron Job
```python
# routes/cron.py
@scheduled_task("0 */6 * * *")  # Every 6 hours
async def my_periodic_task():
    print("Running periodic task...")
```

### New Custom Command
Create `app/command/your_command.py`:
```python
"""Description of your command."""
def run():
    print("Running custom command...")

if __name__ == "__main__":
    run()
```
Run with: `uv run invoke command:your_command`
