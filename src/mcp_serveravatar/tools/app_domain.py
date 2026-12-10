from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_app_domain_list(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List all domains for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/application-domains"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_app_domain_add(
        organization_id: int,
        server_id: int,
        application_id: int,
        domain: str,
    ) -> dict:
        """Add a domain to an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            domain: Domain name to add (e.g. 'www.example.com').
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/application-domains",
            data={"domain": domain},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_app_domain_remove(
        organization_id: int,
        server_id: int,
        application_id: int,
        domain_id: int,
    ) -> dict:
        """Remove a domain from an application. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            domain_id: The domain ID to remove.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/application-domains/{domain_id}"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_app_domain_set_primary(
        organization_id: int,
        server_id: int,
        application_id: int,
        domain_id: int,
        is_wordpress_url_update: bool = False,
        forceHttps: bool = False,
    ) -> dict:
        """Set a domain as the primary domain for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            domain_id: The domain ID to make primary.
            is_wordpress_url_update: True if this is a WordPress app (updates WP site URL).
            forceHttps: Force HTTPS redirect.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/application-domains/{domain_id}",
            data={
                "is_wordpress_url_update": is_wordpress_url_update,
                "forceHttps": forceHttps,
            },
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_app_domain_toggle_temp(
        organization_id: int,
        server_id: int,
        application_id: int,
        domain_id: int,
    ) -> dict:
        """Toggle a temporary domain on/off for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            domain_id: The domain ID to toggle.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/application-domains/{domain_id}/edit"
        )
