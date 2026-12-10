from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_storage_provider_list(organization_id: int) -> dict:
        """List all connected storage providers (for backups — S3, Spaces, etc.).

        Args:
            organization_id: The organization ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/cloud-storage-providers"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_storage_provider_connect(
        organization_id: int,
        provider: str,
        access_key: str,
        secret_key: str,
        region: str = "",
        bucket: str = "",
        name: str = "",
    ) -> dict:
        """Connect a storage provider for backups.

        Args:
            organization_id: The organization ID.
            provider: Provider slug (e.g. 'aws_s3', 'digitalocean_spaces', 'wasabi', 'backblaze', 'custom_s3').
            access_key: Access key / API key.
            secret_key: Secret key.
            region: Storage region (e.g. 'us-east-1').
            bucket: Bucket name.
            name: Optional display name.
        """
        payload: dict = {
            "provider": provider,
            "access_key": access_key,
            "secret_key": secret_key,
        }
        if region:
            payload["region"] = region
        if bucket:
            payload["bucket"] = bucket
        if name:
            payload["name"] = name
        return await api_client.post(
            f"/organizations/{organization_id}/cloud-storage-providers", data=payload
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_storage_provider_disconnect(
        organization_id: int, storage_provider_id: int
    ) -> dict:
        """Disconnect a storage provider.

        Args:
            organization_id: The organization ID.
            storage_provider_id: The storage provider ID to disconnect.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/cloud-storage-providers/{storage_provider_id}"
        )
