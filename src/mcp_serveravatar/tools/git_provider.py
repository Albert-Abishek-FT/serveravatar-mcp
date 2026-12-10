from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_provider_list(organization_id: int) -> dict:
        """List all connected git providers (GitHub, GitLab, Bitbucket).

        Args:
            organization_id: The organization ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/git-providers"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_provider_show(
        organization_id: int, git_provider_id: int
    ) -> dict:
        """Get details of a specific git provider connection.

        Args:
            organization_id: The organization ID.
            git_provider_id: The git provider ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/git-providers/{git_provider_id}"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_git_provider_connect(
        organization_id: int,
        provider: str,
        access_token: str,
        name: str = "",
    ) -> dict:
        """Connect a git provider account.

        Args:
            organization_id: The organization ID.
            provider: Provider slug ('github', 'gitlab', 'bitbucket').
            access_token: Personal access token or OAuth token.
            name: Optional display name.
        """
        payload: dict = {"provider": provider, "access_token": access_token}
        if name:
            payload["name"] = name
        return await api_client.post(
            f"/organizations/{organization_id}/git-providers", data=payload
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_git_provider_disconnect(
        organization_id: int, git_provider_id: int
    ) -> dict:
        """Disconnect a git provider.

        Args:
            organization_id: The organization ID.
            git_provider_id: The git provider ID to disconnect.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/git-providers/{git_provider_id}"
        )
