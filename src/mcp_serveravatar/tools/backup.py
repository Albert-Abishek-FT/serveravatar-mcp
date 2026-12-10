from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_backup_list(
        organization_id: int, page: int = 1
    ) -> dict:
        """List all backups across the organization.

        Args:
            organization_id: The organization ID.
            page: Page number for pagination.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/backups",
            params={"page": page},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_backup_create(
        organization_id: int,
        server_id: int,
        application_id: int = 0,
        type: str = "full",
        storage_provider_id: int = 0,
    ) -> dict:
        """Create a backup (full server or single application).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: Application ID for app-specific backup (0 = full server).
            type: Backup type ('full', 'files', 'database').
            storage_provider_id: Storage provider ID to store backup (0 = local).
        """
        payload: dict[str, Any] = {"type": type}
        if application_id:
            payload["application_id"] = application_id
        if storage_provider_id:
            payload["storage_provider_id"] = storage_provider_id
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/backups",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_backup_update_schedule(
        organization_id: int,
        server_id: int,
        frequency: str = "daily",
        time: str = "03:00",
        retention: int = 7,
        storage_provider_id: int = 0,
    ) -> dict:
        """Update the backup schedule.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            frequency: Schedule frequency ('hourly', 'daily', 'weekly', 'monthly').
            time: Time of day for backup (HH:MM, 24-hour format).
            retention: Number of backups to retain.
            storage_provider_id: Storage provider for scheduled backups.
        """
        payload: dict[str, Any] = {
            "frequency": frequency,
            "time": time,
            "retention": retention,
        }
        if storage_provider_id:
            payload["storage_provider_id"] = storage_provider_id
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/backups/schedule",
            data=payload,
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_backup_download(
        organization_id: int,
        backup_id: int,
        type: str = "filesystem",
    ) -> dict:
        """Get download URL for a backup.

        Args:
            organization_id: The organization ID.
            backup_id: The backup ID.
            type: Backup type to download ('filesystem' or 'database').
        """
        return await api_client.get(
            f"/organizations/{organization_id}/backups/{backup_id}/{type}/download"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_backup_restore(
        organization_id: int,
        server_id: int,
        backup_id: int,
    ) -> dict:
        """Restore a backup to the same server. DESTRUCTIVE — overwrites current data.

        Args:
            organization_id: The organization ID.
            server_id: The server ID where backup was created.
            backup_id: The backup ID to restore.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/backups/{backup_id}/restore"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_backup_restore_to_another(
        organization_id: int,
        server_id: int,
        backup_id: int,
        target_server_id: int,
    ) -> dict:
        """Restore a backup to a different server. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID where backup was created.
            backup_id: The backup ID to restore.
            target_server_id: Target server ID to restore to.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/backups/{backup_id}/restore-to-another-server",
            data={"target_server_id": target_server_id},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_backup_delete(
        organization_id: int,
        server_id: int,
        backup_id: int,
    ) -> dict:
        """Delete a backup. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            backup_id: The backup ID to delete.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/backups/{backup_id}"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_backup_archive(
        organization_id: int,
        server_id: int,
        backup_id: int,
        storage_provider_id: int,
    ) -> dict:
        """Archive a backup to an external storage provider.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            backup_id: The backup ID.
            storage_provider_id: Storage provider to archive to.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/backups/{backup_id}/archive",
            data={"storage_provider_id": storage_provider_id},
        )
