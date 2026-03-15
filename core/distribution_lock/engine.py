import time
import uuid
import logging
import asyncio
import redis.asyncio as redis
from config.setting import env

class LockError(Exception):
    """Custom exception for lock-related errors."""
    pass

class AsyncRedisDistributedLock:
    """
    A robust distributed lock implementation using Redis.
    
    Features:
    - Mutually Exclusive: Only one client can hold the lock at any time.
    - Deadlock-Free: Uses TTL so crashed clients auto-release.
    - Safe: Unique owner ID prevents releasing another client's lock.
    
    Example:
        async with AsyncRedisDistributedLock(redis_client, "my-resource", timeout_seconds=10):
            # critical section
            await do_something()
    """
    LUA_RELEASE_SCRIPT = """
    if redis.call("get", KEYS[1]) == ARGV[1] then
        return redis.call("del", KEYS[1])
    else
        return 0
    end
    """

    def __init__(self, redis_client: redis.Redis, lock_key: str, timeout_seconds: int = 5):
        if not isinstance(redis_client, redis.Redis):
            raise TypeError("redis_client must be a valid redis.Redis instance.")
        if not lock_key:
            raise ValueError("lock_key cannot be empty.")
        
        self.redis_client = redis_client
        self.lock_key = f"lock_{env.APP_NAME}:{lock_key}"
        self.timeout_ms = int(timeout_seconds * 1000)
        self.owner_id = uuid.uuid4().hex
        self._is_locked = False

    async def acquire(self, blocking: bool = True, blocking_timeout_seconds: int = -1) -> bool:
        """
        Try to acquire the lock.
        
        Args:
            blocking: If True, blocks until lock is acquired or timeout.
            blocking_timeout_seconds: Max wait time. -1 = indefinite.
        """
        start_time = time.monotonic()
        
        while True:
            if await self.redis_client.set(self.lock_key, self.owner_id, nx=True, px=self.timeout_ms):
                self._is_locked = True
                logging.info(f"Lock '{self.lock_key}' acquired.")
                return True

            if not blocking:
                return False

            elapsed = time.monotonic() - start_time
            if blocking_timeout_seconds != -1 and elapsed >= blocking_timeout_seconds:
                logging.warning(f"Failed to acquire lock '{self.lock_key}' within {blocking_timeout_seconds}s.")
                return False

            await asyncio.sleep(0.1)

    async def release(self) -> bool:
        """Release the lock using a safe Lua script."""
        if not self._is_locked:
            return False
        try:
            result = await self.redis_client.eval(self.LUA_RELEASE_SCRIPT, 1, self.lock_key, self.owner_id)
            if result == 1:
                self._is_locked = False
                return True
            else:
                self._is_locked = False
                return False
        except redis.exceptions.RedisError:
            self._is_locked = False
            return False

    async def __aenter__(self):
        if not await self.acquire(blocking=True):
            raise LockError(f"Failed to acquire lock: {self.lock_key}")
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.release()