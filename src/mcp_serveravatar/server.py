"""MCP Server for ServerAvatar — registers all tool modules and runs via stdio or HTTP."""

from __future__ import annotations

import sys

from mcp.server.fastmcp import FastMCP

from .config import settings
from .client import api_client
from .permissions import BLOCKED_OPERATIONS, LEVELS

from .tools import (
    organization,
    server_provider,
    git_provider,
    storage_provider,
    server,
    firewall,
    fail2ban,
    cronjob,
    database,
    database_user,
    application_user,
    application,
    eight_g_firewall,
    wp_blueprint,
    wp_toolkit,
    app_domain,
    git_deploy,
    node,
    cloudflare,
    ssl,
    backup,
    file_manager,
    site_migration,
    site_clone,
    staging,
    disk_cleaner,
    supervisor,
    whitelabel,
)

ALL_MODULES = [
    organization,
    server_provider,
    git_provider,
    storage_provider,
    server,
    firewall,
    fail2ban,
    cronjob,
    database,
    database_user,
    application_user,
    application,
    eight_g_firewall,
    wp_blueprint,
    wp_toolkit,
    app_domain,
    git_deploy,
    node,
    cloudflare,
    ssl,
    backup,
    file_manager,
    site_migration,
    site_clone,
    staging,
    disk_cleaner,
    supervisor,
    whitelabel,
]


def create_server() -> FastMCP:
    mcp = FastMCP("serveravatar-mcp")

    for module in ALL_MODULES:
        module.register(mcp)

    @mcp.tool()
    async def serveravatar_list_permissions() -> dict:
        """List the current permission level and all blocked operations."""
        return {
            "current_permission_level": settings.sa_permission_level,
            "permission_levels": LEVELS,
            "blocked_operations": BLOCKED_OPERATIONS,
            "rate_limit_rpm": settings.sa_rate_limit,
            "default_org_id": settings.serveravatar_default_org_id or "(not set)",
        }

    @mcp.tool()
    async def serveravatar_health_check() -> dict:
        """Check connectivity to the ServerAvatar API and return account info."""
        result = await api_client.get("/organizations")
        if "error" in result:
            return {"status": "error", "detail": result["error"]}
        return {
            "status": "ok",
            "api_connected": True,
            "permission_level": settings.sa_permission_level,
            "rate_limit_rpm": settings.sa_rate_limit,
            "organizations": result,
        }

    return mcp


def main() -> None:
    """Entry point — run the MCP server over stdio."""
    import asyncio

    settings.validate_api_key()
    mcp = create_server()
    asyncio.run(mcp.run_stdio_async())


def main_sse() -> None:
    """Entry point — run the MCP server over SSE (HTTP) for remote access."""
    import uvicorn
    from starlette.middleware import Middleware
    from starlette.requests import Request
    from starlette.responses import JSONResponse
    from starlette.middleware.base import BaseHTTPMiddleware

    settings.validate_api_key()

    if not settings.sa_auth_token:
        print(
            "ERROR: SA_AUTH_TOKEN is not set. "
            "An auth token is required for SSE transport to prevent unauthorized access.",
            file=sys.stderr,
        )
        sys.exit(1)

    mcp = create_server()
    app = mcp.sse_app()

    class BearerAuthMiddleware(BaseHTTPMiddleware):
        async def dispatch(self, request: Request, call_next):
            auth = request.headers.get("authorization", "")
            if not auth.startswith("Bearer ") or auth[7:] != settings.sa_auth_token:
                return JSONResponse(
                    {"error": "Unauthorized"}, status_code=401
                )
            return await call_next(request)

    app.add_middleware(BearerAuthMiddleware)
    uvicorn.run(app, host=settings.sa_host, port=settings.sa_port)


if __name__ == "__main__":
    main()
