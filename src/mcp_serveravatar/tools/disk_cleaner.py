from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_disk_cleaner_status(
        organization_id: int, server_id: int
    ) -> dict:
        """Get disk cleaner status and configuration.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/disk-cleaner"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_disk_cleaner_run(
        organization_id: int, server_id: int
    ) -> dict:
        """Run disk cleanup. DESTRUCTIVE — removes temporary files. Requires admin.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/disk-cleaner"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_disk_cleaner_configure(
        organization_id: int,
        server_id: int,
        auto_clean: bool = False,
        threshold: int = 90,
    ) -> dict:
        """Configure automatic disk cleaning.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            auto_clean: Enable automatic cleaning when threshold is reached.
            threshold: Disk usage percentage threshold to trigger cleaning.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/disk-cleaner",
            data={"auto_clean": auto_clean, "threshold": threshold},
        )
