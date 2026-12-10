from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_user_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List all system/application users on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/system-users",
            params={"pagination": 1},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_user_show(
        organization_id: int, server_id: int, user_id: int
    ) -> dict:
        """Get details of a system user.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            user_id: The system user ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/system-users/{user_id}"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_user_create(
        organization_id: int,
        server_id: int,
        username: str,
        password: str,
        public_key: str = "",
    ) -> dict:
        """Create a new system/application user.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            username: System username (alphanumeric, min 5 chars).
            password: Password (min 8 chars).
            public_key: Optional SSH public key.
        """
        payload: dict = {
            "username": username,
            "password": password,
            "password_confirmation": password,
        }
        if public_key:
            payload["public_key"] = public_key
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/system-users",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_user_update(
        organization_id: int,
        server_id: int,
        user_id: int,
        update_type: str = "password",
        password: str = "",
        public_key: str = "",
    ) -> dict:
        """Update a system user's password or SSH key.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            user_id: The system user ID.
            update_type: What to update ('password' or 'key').
            password: New password (when update_type is 'password', min 8 chars).
            public_key: SSH public key (when update_type is 'key').
        """
        payload: dict = {"type": update_type}
        if update_type == "password" and password:
            payload["password"] = password
            payload["password_confirmation"] = password
        if update_type == "key" and public_key:
            payload["public_key"] = public_key
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/system-users/{user_id}",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_application_user_destroy(
        organization_id: int,
        server_id: int,
        user_id: int,
    ) -> dict:
        """Delete a system user. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            user_id: The user ID to delete.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/system-users/delete",
            data={"ids": [user_id]},
        )
