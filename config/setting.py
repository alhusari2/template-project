from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # App Info
    APP_ENV: str = "development"
    APP_NAME: str = "my-app"
    APP_VERSION: str = "1.0.0"
    
    # App Config
    SCHEDULER_TIMEZONE: str = "Asia/Jakarta"
    LIMIT_ALEMBIC_SCOPE: int = 0
    ENABLE_CRONJOB: int = 0
    
    # Docker
    DOCKER_CONTAINER_NAME: str = "app-container"
    DOCKER_PORTS: str = "8000"
    DOCKER_WORKER_COUNT: int = 1

    # Security
    JWT_HS_SECRET: str = ""
    JWT_RS_PRIVATE_KEY: str = ""
    JWT_RS_PUBLIC_KEY: str = ""
    SIGNATURE_SECRET: str = ""
    SIGNATURE_TIMEOUT: int = 300
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    JWT_ROLES_INDEX: str = "roles"
    
    # Redis (General & Ratelimit)
    REDIS_RATELIMIT_HOST: str = "localhost"
    REDIS_RATELIMIT_PORT: int = 6379
    REDIS_RATELIMIT_DB: int = 1
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: str = ""
    REDIS_USERNAME: str = ""
    REDIS_EXPIRES_SEC: int = 300
    
    # Postgres
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "postgres"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "app_db"

    # -- MongoDB Config (Optional) ---
    # MONGODB_HOST: str = "localhost"
    # MONGODB_PORT: int = 27017
    # MONGODB_USERNAME: str = ""
    # MONGODB_PASSWORD: str = ""
    # MONGODB_DB_NAME: str = ""
    # MONGO_COLLECTION_NAME: str = ""

    # APM (Optional - uncomment if using Elastic APM)
    APM_SERVER_URL: str = ""
    APM_SERVICE_NAME: str = ""
    
    # -- Generative AI Config (Optional) ---
    # GEMINI_REGULAR_MODEL: str = None
    # GEMINI_MINI_MODEL: str = None
    # GEMINI_THINKING_MODEL: str = None
    # OPENAI_REGULAR_MODEL: str = None
    # OPENAI_MINI_MODEL: str = None
    # OPENAI_THINKING_MODEL: str = None
    # GOOGLE_PROJECT_NAME: str = ""
    # SERVICE_ACCOUNT_FILE: str = ""

    # -- Langsmith (Optional) ---
    # langsmith_tracing: str = "false"
    # langsmith_api_key: str = ""
    # langsmith_project: str = ""
    # langsmith_endpoint: str = ""
     
    model_config = SettingsConfigDict(env_file=".env")

env = Settings()

def reload():
    env.__init__()