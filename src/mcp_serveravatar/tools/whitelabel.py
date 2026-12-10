from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_hosting_user_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List hosting users (whitelabel accounts) on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/hosting-user"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_hosting_user_update(
        organization_id: int,
        server_id: int,
        hosting_user_id: int,
        username: str = "",
        password: str = "",
        allowed_applications: list[int] | None = None,
        allowed_databases: list[int] | None = None,
    ) -> dict:
        """Update a hosting user (whitelabel account).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            hosting_user_id: The hosting user ID.
            username: Updated username.
            password: Updated password.
            allowed_applications: List of application IDs this user can access.
            allowed_databases: List of database IDs this user can access.
        """
        payload: dict[str, Any] = {}
        if username:
            payload["username"] = username
        if password:
            payload["password"] = password
        if allowed_applications is not None:
            payload["allowed_applications"] = allowed_applications
        if allowed_databases is not None:
            payload["allowed_databases"] = allowed_databases
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/hosting-user/{hosting_user_id}",
            data=payload,
        )
