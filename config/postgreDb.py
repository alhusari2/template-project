from sqlalchemy import MetaData, create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from .setting import env
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker


def ensure_database_exists():
    """
    Ensures the target database exists. If not, creates it automatically
    via a connection to the default `postgres` database.
    """
    admin_url = (
        f"postgresql+psycopg2://{env.DB_USER}:{env.DB_PASSWORD}@"
        f"{env.DB_HOST}:{env.DB_PORT}/postgres"
    )
    try:
        admin_engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")
        with admin_engine.connect() as conn:
            exists = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :name"),
                {"name": env.DB_NAME},
            ).scalar()
            if not exists:
                conn.execute(text(f'CREATE DATABASE "{env.DB_NAME}"'))
    except Exception as e:
        print(f"Warning: auto-create database failed: {e}")
    finally:
        try:
            admin_engine.dispose()
        except Exception:
            pass

# --- Required for Alembic autogenerate support (metadata, Base and SYNC_DB_URL) --- 
metadata = MetaData()
Base = declarative_base(metadata=metadata)
SYNC_DB_URL = (
    f"postgresql+psycopg2://{env.DB_USER}:{env.DB_PASSWORD}@"
    f"{env.DB_HOST}:{env.DB_PORT}/{env.DB_NAME}"
)

# Ensure DB exists before creating engine
ensure_database_exists()

ASYNC_DB_URL = (
    f"postgresql+asyncpg://{env.DB_USER}:{env.DB_PASSWORD}@"
    f"{env.DB_HOST}:{env.DB_PORT}/{env.DB_NAME}"
)

sync_engine = create_engine(SYNC_DB_URL, echo=False)
async_engine = create_async_engine(ASYNC_DB_URL, echo=False)

async_session = sessionmaker(async_engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with async_session() as session:
        yield session