from config.setting import env
from routes.api import v1 as api_v1
from app.middleware import CorsMiddleware
from fastapi_limiter.depends import RateLimiter
from fastapi import Depends, Security

def setup_routes(app):
    root = [
        Depends(RateLimiter(times=60, seconds=60)),
        Security(CorsMiddleware())
    ]

    app.include_router(
        api_v1.router,
        prefix="/api/v1",
        tags=["api_v1"],
        dependencies=root
    )

    @app.get("/health-check", dependencies=[Depends(RateLimiter(times=60, seconds=60))])
    async def read_health():
        return {"status": "OK"}
        
    @app.get("/", dependencies=[Depends(RateLimiter(times=60, seconds=60))])
    async def read_root():
        return {
            "app_env": env.APP_ENV,
            "app_name": env.APP_NAME,
            "app_version": env.APP_VERSION,
        }