"""MCP Server for ServerAvatar — registers all tool modules and runs via stdio or HTTP."""

from __future__ import annotations

import sys
from contextlib import asynccontextmanager

from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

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


def create_server() -> MCPServer:
    mcp = MCPServer("serveravatar-mcp")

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


def _require_auth_token() -> None:
    if not settings.sa_auth_token:
        print(
            "ERROR: SA_AUTH_TOKEN is not set. "
            "An auth token is required for HTTP transport to prevent unauthorized access.",
            file=sys.stderr,
        )
        sys.exit(1)


class BearerAuthMiddleware:
    """Raw ASGI middleware — compatible with SSE/Streamable HTTP streaming."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope.get("headers", []))
            auth = headers.get(b"authorization", b"").decode()
            if not auth.startswith("Bearer ") or auth[7:] != settings.sa_auth_token:
                body = b'{"error":"Unauthorized"}'
                await send({
                    "type": "http.response.start",
                    "status": 401,
                    "headers": [
                        [b"content-type", b"application/json"],
                        [b"content-length", str(len(body)).encode()],
                    ],
                })
                await send({"type": "http.response.body", "body": body})
                return
        await self.app(scope, receive, send)


def main_http() -> None:
    """Entry point — run the MCP server over Streamable HTTP for remote access."""
    import uvicorn
    from starlette.applications import Starlette
    from starlette.routing import Mount

    settings.validate_api_key()
    _require_auth_token()

    mcp = create_server()

    transport_security = TransportSecuritySettings(
        allowed_hosts=[
            "serveravatar-mcp.thisthatthose.com",
            "serveravatar-mcp.thisthatthose.com:443",
            "localhost",
            "localhost:8000",
            "127.0.0.1:8000",
        ],
        allowed_origins=[
            "https://claude.ai",
            "https://app.claude.ai",
            "https://serveravatar-mcp.thisthatthose.com",
        ],
    )

    http_app = mcp.streamable_http_app(
        transport_security=transport_security,
    )

    @asynccontextmanager
    async def lifespan(app):
        async with mcp.session_manager.run():
            yield

    combined = Starlette(
        routes=[
            Mount("/", app=http_app),
        ],
        lifespan=lifespan,
    )

    authed_app = BearerAuthMiddleware(combined)
    uvicorn.run(
        authed_app,
        host=settings.sa_host,
        port=settings.sa_port,
        proxy_headers=True,
        forwarded_allow_ips="*",
    )


if __name__ == "__main__":
    main()
