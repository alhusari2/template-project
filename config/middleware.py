from starlette.middleware.cors import CORSMiddleware
from .setting import env

origins = env.ALLOWED_ORIGINS.split(",")

def setup_middleware(app):
    app.add_middleware(
        CORSMiddleware, 
        allow_origins=origins, 
        allow_credentials=True, 
        allow_headers=["*"],
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        max_age=600,
    )
    
    # === Elastic APM Middleware (Optional) ===
    # from elasticapm.contrib.starlette import ElasticAPM
    # from .logger import apm
    # app.add_middleware(ElasticAPM, client=apm)