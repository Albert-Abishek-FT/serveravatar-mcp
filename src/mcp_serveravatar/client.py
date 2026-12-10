from __future__ import annotations

import httpx
from typing import Any

from .config import settings
from .rate_limiter import RateLimiter


class ServerAvatarClient:
    """Async HTTP client wrapper for the ServerAvatar API."""

    def __init__(self) -> None:
        self.base_url = settings.serveravatar_base_url.rstrip("/")
        self.api_key = settings.serveravatar_api_key
        self.rate_limiter = RateLimiter(settings.sa_rate_limit)
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(
                base_url=self.base_url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                timeout=60.0,
            )
        return self._client

    async def _request(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        await self.rate_limiter.acquire()
        client = await self._get_client()
        try:
            response = await client.request(
                method, path, params=params, json=data
            )
            if response.status_code == 429:
                return {
                    "error": "Rate limit exceeded (HTTP 429). Please wait and retry.",
                    "status_code": 429,
                }
            if response.status_code == 404:
                return {
                    "error": "Resource not found (HTTP 404).",
                    "status_code": 404,
                }
            if response.status_code >= 500:
                return {
                    "error": f"Server error (HTTP {response.status_code}).",
                    "status_code": response.status_code,
                }
            try:
                return response.json()
            except Exception:
                return {
                    "status_code": response.status_code,
                    "body": response.text,
                }
        except httpx.TimeoutException:
            return {"error": "Request timed out after 60 seconds."}
        except httpx.RequestError:
            return {"error": "Request failed. Check network connectivity."}

    async def get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        return await self._request("GET", path, params=params)

    async def post(self, path: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        return await self._request("POST", path, data=data)

    async def patch(self, path: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        return await self._request("PATCH", path, data=data)

    async def put(self, path: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        return await self._request("PUT", path, data=data)

    async def delete(self, path: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        return await self._request("DELETE", path, data=data)

    async def close(self) -> None:
        if self._client and not self._client.is_closed:
            await self._client.aclose()


api_client = ServerAvatarClient()
