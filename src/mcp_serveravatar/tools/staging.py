from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _app_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}"


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_staging_detail(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get staging area details for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_app_path(organization_id, server_id, application_id)}/staging-area-detail"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_staging_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        staging_area_name: str,
        migration_server_id: int,
        database_id: int,
        temp_domain: bool = True,
        temp_sub_domain_name: str = "",
        hostname: str = "",
        wordpressUrlType: bool = True,
    ) -> dict:
        """Create a staging area for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            staging_area_name: Name for the staging area (letters, numbers, hyphens, underscores).
            migration_server_id: Server ID where the staging app will be created.
            database_id: Database ID for the staging area.
            temp_domain: True to use a ServerAvatar temp domain, False for custom hostname.
            temp_sub_domain_name: Subdomain name (required if temp_domain is True).
            hostname: Custom domain (required if temp_domain is False).
            wordpressUrlType: True for HTTPS URLs, False for HTTP.
        """
        payload = {
            "staging_area_name": staging_area_name,
            "migration_server_id": migration_server_id,
            "database_id": database_id,
            "temp_domain": temp_domain,
            "wordpressUrlType": wordpressUrlType,
        }
        if temp_domain and temp_sub_domain_name:
            payload["temp_sub_domain_name"] = temp_sub_domain_name
        if not temp_domain and hostname:
            payload["hostname"] = hostname
        return await api_client.post(
            f"{_app_path(organization_id, server_id, application_id)}/staging-area",
            data=payload,
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_staging_sync_status(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get staging area sync/migration status.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The staging application ID.
        """
        return await api_client.get(
            f"{_app_path(organization_id, server_id, application_id)}/status"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_staging_sync(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Sync staging area (pull latest from production).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The staging application ID.
        """
        return await api_client.get(
            f"{_app_path(organization_id, server_id, application_id)}/sync"
        )
