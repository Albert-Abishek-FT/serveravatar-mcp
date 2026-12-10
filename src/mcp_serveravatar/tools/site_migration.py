from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_site_migration_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List all site migrations for a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/site-migrations"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_site_migration_status(
        organization_id: int,
        server_id: int,
        migration_id: int,
    ) -> dict:
        """Get migration status.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            migration_id: The migration ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/migrations/{migration_id}"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_site_migration_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        target_server_id: int,
        target_application_id: int = 0,
    ) -> dict:
        """Create a site migration (move site between servers). DESTRUCTIVE — requires admin.

        Args:
            organization_id: The organization ID.
            server_id: Source server ID.
            application_id: Source application ID.
            target_server_id: Destination server ID.
            target_application_id: Destination application ID (0 = create new).
        """
        payload = {
            "application_id": application_id,
            "target_server_id": target_server_id,
            "site_type": "migration",
        }
        if target_application_id:
            payload["target_application_id"] = target_application_id
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/site-migrations",
            data=payload,
        )
