from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_site_clone_status(
        organization_id: int,
        server_id: int,
        application_id: int,
    ) -> dict:
        """Get clone status/capability for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/site-clone"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_site_clone_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        name: str,
        domain: str,
    ) -> dict:
        """Clone/duplicate an application on the same server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The source application ID.
            name: Name for the cloned application.
            domain: Domain for the cloned application.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/site-migrations",
            data={"application_id": application_id, "name": name, "domain": domain, "site_type": "clone"},
        )
