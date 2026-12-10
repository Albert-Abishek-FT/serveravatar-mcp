from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_provider_list(organization_id: int) -> dict:
        """List all connected cloud server providers (AWS, DigitalOcean, Vultr, Linode, Hetzner, etc.).

        Args:
            organization_id: The organization ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/cloud-server-providers"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_provider_connect(
        organization_id: int,
        provider: str,
        api_token: str,
        name: str = "",
    ) -> dict:
        """Connect a cloud server provider account.

        Args:
            organization_id: The organization ID.
            provider: Provider slug (e.g. 'vultr', 'digitalocean', 'aws', 'linode', 'hetzner').
            api_token: API token/key for the provider.
            name: Optional display name for this connection.
        """
        payload: dict = {"provider": provider, "api_token": api_token}
        if name:
            payload["name"] = name
        return await api_client.post(
            f"/organizations/{organization_id}/cloud-server-providers", data=payload
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_server_provider_disconnect(
        organization_id: int, provider_id: int
    ) -> dict:
        """Disconnect a server provider. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            provider_id: The server provider ID to disconnect.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/cloud-server-providers/{provider_id}"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_provider_regions(
        organization_id: int, provider_id: int
    ) -> dict:
        """List available regions for a server provider.

        Args:
            organization_id: The organization ID.
            provider_id: The server provider ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/cloud-server-providers/{provider_id}/regions"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_provider_plans(
        organization_id: int, provider_id: int, region: str
    ) -> dict:
        """List available plans/sizes for a server provider in a region.

        Args:
            organization_id: The organization ID.
            provider_id: The server provider ID.
            region: Region slug (required, e.g. 'sgp', 'ewr', 'lhr'). Get from server_provider_regions.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/cloud-server-providers/{provider_id}/sizes",
            params={"region": region},
        )
