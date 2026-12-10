from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_database_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List all databases on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/databases"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_database_list_org(organization_id: int) -> dict:
        """List all databases across the organization.

        Args:
            organization_id: The organization ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/databases"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_database_create(
        organization_id: int,
        server_id: int,
        name: str,
        database_user: str = "",
        database_user_password: str = "",
    ) -> dict:
        """Create a new database on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            name: Database name.
            database_user: Optional database user to create alongside.
            database_user_password: Password for the database user.
        """
        payload: dict = {"name": name}
        if database_user:
            payload["database_user"] = database_user
        if database_user_password:
            payload["database_user_password"] = database_user_password
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/databases",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_database_phpmyadmin_login(
        organization_id: int,
        server_id: int,
        database_user_id: int,
        application_id: int,
    ) -> dict:
        """Generate a one-click phpMyAdmin login URL (valid ~1 minute).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_user_id: The database user ID to log in as.
            application_id: The phpMyAdmin application ID on the server.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/phpmyadmin/login",
            data={
                "database_user_id": database_user_id,
                "application_id": application_id,
            },
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_database_destroy(
        organization_id: int,
        server_id: int,
        database_id: int,
    ) -> dict:
        """Delete a database. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            database_id: The database ID to delete.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/databases/{database_id}"
        )
