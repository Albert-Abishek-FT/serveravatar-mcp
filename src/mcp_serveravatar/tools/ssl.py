from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_ssl_status(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get SSL certificate status for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/ssl"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_ssl_install(
        organization_id: int,
        server_id: int,
        application_id: int,
        ssl_type: str = "automatic",
        force_https: bool = True,
        ssl_certificate: str = "",
        private_key: str = "",
        chain_file: str = "",
    ) -> dict:
        """Install an SSL certificate (automatic Let's Encrypt or custom).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            ssl_type: SSL type ('automatic' for Let's Encrypt, 'custom' for manual).
            force_https: Redirect HTTP to HTTPS.
            ssl_certificate: Custom SSL certificate content (required if ssl_type='custom').
            private_key: Private key content (required if ssl_type='custom').
            chain_file: CA chain/bundle content (optional for custom).
        """
        payload: dict[str, Any] = {
            "ssl_type": ssl_type,
            "force_https": force_https,
        }
        if ssl_certificate:
            payload["ssl_certificate"] = ssl_certificate
        if private_key:
            payload["private_key"] = private_key
        if chain_file:
            payload["chain_file"] = chain_file
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/ssl",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_ssl_remove(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Remove SSL certificate from an application. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/ssl"
        )
