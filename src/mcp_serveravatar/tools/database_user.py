from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_database_user_list(
        organization_id: int, server_id: int, database_id: int
    ) -> dict:
        """List all database users for a specific database.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_id: The database ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/databases/{database_id}/database-users"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_database_user_create(
        organization_id: int,
        server_id: int,
        database_id: int,
        username: str,
        password: str,
        connection_preference: str = "localhost",
        hostname: list[str] | None = None,
    ) -> dict:
        """Create a new database user for a specific database.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_id: The database ID to create the user for.
            username: Username (alphanumeric, min 5 chars).
            password: Password (min 8 chars).
            connection_preference: 'localhost', 'everywhere', or 'specific_ip_addresses'.
            hostname: List of IP addresses (required when connection_preference is 'specific_ip_addresses').
        """
        payload: dict = {"username": username, "password": password}
        if connection_preference != "localhost":
            payload["connection_preference"] = connection_preference
        if hostname:
            payload["hostname"] = hostname
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/databases/{database_id}/database-users",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_database_user_update_password(
        organization_id: int,
        server_id: int,
        database_user_id: int,
        password: str,
    ) -> dict:
        """Update a database user's password.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_user_id: The database user ID.
            password: New password.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/database-users/{database_user_id}",
            data={"password": password},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_database_user_grant_access(
        organization_id: int,
        server_id: int,
        database_user_id: int,
        database_id: int,
    ) -> dict:
        """Grant a database user access to a specific database.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_user_id: The database user ID.
            database_id: The database ID to grant access to.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/database-users/{database_user_id}/grant",
            data={"database_id": database_id},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_database_user_revoke_access(
        organization_id: int,
        server_id: int,
        database_user_id: int,
        database_id: int,
    ) -> dict:
        """Revoke a database user's access to a specific database.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_user_id: The database user ID.
            database_id: The database ID to revoke access from.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/database-users/{database_user_id}/revoke",
            data={"database_id": database_id},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_database_user_destroy(
        organization_id: int,
        server_id: int,
        database_id: int,
        database_user_ids: list[int] | None = None,
    ) -> dict:
        """Delete database users. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_id: The database ID.
            database_user_ids: List of database user IDs to delete.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/databases/{database_id}/database-users/delete",
            data={"ids": database_user_ids or []},
        )
