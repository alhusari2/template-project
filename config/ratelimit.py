from math import ceil
from fastapi import HTTPException, Request, Response
from fastapi import status
import redis.asyncio as redis
from config.setting import env

redis_connection = redis.Redis(
    host=env.REDIS_RATELIMIT_HOST, 
    port=env.REDIS_RATELIMIT_PORT, 
    db=env.REDIS_RATELIMIT_DB, 
    username=env.REDIS_USERNAME,
    password=env.REDIS_PASSWORD,
    encoding="utf-8", 
    decode_responses=True
) 

async def service_name_identifier(request: Request):
    return request.client.host

async def custom_callback(request: Request, response: Response, pexpire: int):
    expire = ceil(pexpire / 1000)
    raise HTTPException(
        status.HTTP_429_TOO_MANY_REQUESTS,
        {
            "msg": "Too many requests",
            "data": None
        },
        headers={"Retry-After": str(expire)},
    )