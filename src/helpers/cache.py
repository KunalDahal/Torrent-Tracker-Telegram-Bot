import time
import asyncio


class AsyncTTLCache:
    def __init__(self, ttl=300):
        self.ttl = ttl  # seconds
        self.store = {}
        self.lock = asyncio.Lock()

    async def get(self, key):
        async with self.lock:
            item = self.store.get(key)
            if not item:
                return None

            value, expire = item
            if time.time() > expire:
                del self.store[key]
                return None

            return value

    async def set(self, key, value):
        async with self.lock:
            self.store[key] = (value, time.time() + self.ttl)


# Global cache instance (5 minutes TTL)
search_cache = AsyncTTLCache(ttl=300)