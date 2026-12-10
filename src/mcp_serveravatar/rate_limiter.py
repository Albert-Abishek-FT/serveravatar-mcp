from __future__ import annotations

import asyncio
import time


class RateLimiter:
    """Token-bucket rate limiter matching ServerAvatar plan limits."""

    def __init__(self, requests_per_minute: int = 150):
        self.rpm = requests_per_minute
        self.tokens = float(requests_per_minute)
        self.last_refill = time.monotonic()
        self._lock = asyncio.Lock()

    async def acquire(self) -> None:
        async with self._lock:
            now = time.monotonic()
            elapsed = now - self.last_refill
            self.tokens = min(self.rpm, self.tokens + elapsed * (self.rpm / 60.0))
            self.last_refill = now

            if self.tokens < 1.0:
                wait = (1.0 - self.tokens) / (self.rpm / 60.0)
                await asyncio.sleep(wait)
                self.tokens = 0.0
                self.last_refill = time.monotonic()
            else:
                self.tokens -= 1.0
