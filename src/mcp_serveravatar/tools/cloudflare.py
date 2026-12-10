from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _cf_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/dns-manager"


def register(mcp: FastMCP) -> None:

    # ── Settings (Connect / Show / Disconnect) ──────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_status(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Cloudflare DNS manager status for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            _cf_path(organization_id, server_id, application_id)
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_connect(
        organization_id: int,
        server_id: int,
        application_id: int,
        bearerToken: str,
        domainId: str,
    ) -> dict:
        """Connect Cloudflare to an application (update DNS manager settings).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            bearerToken: Cloudflare bearer token.
            domainId: Cloudflare zone ID.
        """
        return await api_client.patch(
            _cf_path(organization_id, server_id, application_id),
            data={"bearerToken": bearerToken, "domainId": domainId},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_cloudflare_disconnect(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Disconnect Cloudflare from an application. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.delete(
            _cf_path(organization_id, server_id, application_id)
        )

    # ── DNS Records ──────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_dns_list(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List Cloudflare DNS records for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/dns-records"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_dns_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        name: str,
        type: str,
        content: str,
        proxied: bool,
        ttl: str,
        priority: int | None = None,
    ) -> dict:
        """Create a Cloudflare DNS record.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            name: Record name.
            type: Record type ('A', 'CNAME', 'TXT', 'MX').
            content: Record content/value.
            proxied: Whether to proxy through Cloudflare.
            ttl: Record TTL.
            priority: MX priority (0-65535, required when type is MX).
        """
        payload: dict[str, Any] = {
            "name": name,
            "type": type,
            "content": content,
            "proxied": proxied,
            "ttl": ttl,
        }
        if priority is not None:
            payload["priority"] = priority
        return await api_client.post(
            f"{_cf_path(organization_id, server_id, application_id)}/dns-records",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_dns_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        record_id: str,
        name: str,
        type: str,
        content: str,
        proxied: bool,
        ttl: str,
        priority: int | None = None,
    ) -> dict:
        """Update a Cloudflare DNS record.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            record_id: The DNS record ID.
            name: Record name.
            type: Record type ('A', 'CNAME', 'TXT', 'MX').
            content: Record content/value.
            proxied: Whether to proxy through Cloudflare.
            ttl: Record TTL.
            priority: MX priority (0-65535, required when type is MX).
        """
        payload: dict[str, Any] = {
            "name": name,
            "type": type,
            "content": content,
            "proxied": proxied,
            "ttl": ttl,
        }
        if priority is not None:
            payload["priority"] = priority
        return await api_client.patch(
            f"{_cf_path(organization_id, server_id, application_id)}/dns-records/{record_id}",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_cloudflare_dns_delete(
        organization_id: int,
        server_id: int,
        application_id: int,
        record_id: str,
    ) -> dict:
        """Delete a Cloudflare DNS record. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            record_id: The DNS record ID to delete.
        """
        return await api_client.delete(
            f"{_cf_path(organization_id, server_id, application_id)}/dns-records/{record_id}"
        )

    # ── SSL/TLS Encryption Mode ─────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_ssl_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Cloudflare SSL/TLS encryption mode.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_ssl_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        value: str,
    ) -> dict:
        """Set Cloudflare SSL/TLS encryption mode.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            value: SSL mode ('off', 'flexible', 'full', 'strict').
        """
        return await api_client.patch(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/{value}"
        )

    # ── Edge Certificates ────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_edge_certs_list(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List Cloudflare edge certificates.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/edge-certificate"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_edge_cert_show(
        organization_id: int,
        server_id: int,
        application_id: int,
        certificate_id: str,
    ) -> dict:
        """Get details of a specific Cloudflare edge certificate.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            certificate_id: The certificate ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/edge-certificate/{certificate_id}"
        )

    # ── HTTPS Redirect ──────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_https_redirect_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Cloudflare HTTPS redirect (Always Use HTTPS) status.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/https-redirect"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_https_redirect_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        value: str,
    ) -> dict:
        """Enable or disable Cloudflare HTTPS redirect.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            value: 'on' to enable, 'off' to disable.
        """
        return await api_client.patch(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/https-redirect/{value}"
        )

    # ── TLS 1.3 ─────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_tls13_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Cloudflare TLS 1.3 setting.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/tls-13"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_tls13_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        value: str,
    ) -> dict:
        """Enable or disable Cloudflare TLS 1.3.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            value: 'on' to enable, 'off' to disable.
        """
        return await api_client.patch(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/tls-13/{value}"
        )

    # ── HTTPS Rewrite ───────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_https_rewrite_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Cloudflare Automatic HTTPS Rewrite setting.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/https-rewrite"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_https_rewrite_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        value: str,
    ) -> dict:
        """Enable or disable Cloudflare Automatic HTTPS Rewrite.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            value: 'on' to enable, 'off' to disable.
        """
        return await api_client.patch(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/https-rewrite/{value}"
        )

    # ── TLS Minimum Version ─────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cloudflare_tls_version_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Cloudflare minimum TLS version setting.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/tls-version"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cloudflare_tls_version_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        version: str,
    ) -> dict:
        """Set Cloudflare minimum TLS version.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            version: Minimum TLS version ('1.0', '1.1', '1.2', '1.3').
        """
        return await api_client.patch(
            f"{_cf_path(organization_id, server_id, application_id)}/ssl/tls-version/{version}"
        )
