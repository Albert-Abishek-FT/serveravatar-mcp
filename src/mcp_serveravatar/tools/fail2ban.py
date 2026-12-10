from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_fail2ban_banned_ips(
        organization_id: int, server_id: int, fail2ban_id: int
    ) -> dict:
        """List all banned IPs for a Fail2ban jail.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            fail2ban_id: The Fail2ban jail ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban/{fail2ban_id}/ban/ips"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_fail2ban_ban_ip(
        organization_id: int,
        server_id: int,
        fail2ban_id: int,
        ip: str,
    ) -> dict:
        """Ban an IP address via Fail2ban.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            fail2ban_id: The Fail2ban jail ID.
            ip: IP address to ban (IPv4 or IPv6).
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban/{fail2ban_id}/ban-ip",
            data={"ip": ip},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_fail2ban_unban_ip(
        organization_id: int,
        server_id: int,
        fail2ban_id: int,
        ip: str,
    ) -> dict:
        """Unban an IP address from Fail2ban.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            fail2ban_id: The Fail2ban jail ID.
            ip: IP address to unban.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban/{fail2ban_id}/unban-ip",
            data={"ip": ip},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_fail2ban_ignored_ips(
        organization_id: int, server_id: int, fail2ban_id: int
    ) -> dict:
        """List ignored (whitelisted) IPs for a Fail2ban jail.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            fail2ban_id: The Fail2ban jail ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban/{fail2ban_id}/ignore/ips"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_fail2ban_ignore_ip(
        organization_id: int,
        server_id: int,
        fail2ban_id: int,
        ip: str,
    ) -> dict:
        """Add an IP to the Fail2ban ignore (whitelist) list.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            fail2ban_id: The Fail2ban jail ID.
            ip: IP address to whitelist.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban/{fail2ban_id}/ignore-ip",
            data={"ip": ip},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_fail2ban_remove_ignored_ip(
        organization_id: int,
        server_id: int,
        fail2ban_id: int,
        ip: str,
    ) -> dict:
        """Remove an IP from the Fail2ban ignore list.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            fail2ban_id: The Fail2ban jail ID.
            ip: IP address to remove from whitelist.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban/{fail2ban_id}/remove-ignore-ip",
            data={"ip": ip},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_fail2ban_create_jail(
        organization_id: int,
        server_id: int,
        application_id: int,
        jail_config_content: str,
        filter_config_content: str,
    ) -> dict:
        """Create or update a custom Fail2ban jail for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            jail_config_content: Jail configuration content.
            filter_config_content: Filter configuration content.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/fail2ban/",
            data={
                "jail_config_content": jail_config_content,
                "filter_config_content": filter_config_content,
            },
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_fail2ban_ssh_toggle(
        organization_id: int, server_id: int
    ) -> dict:
        """Enable or disable SSH Fail2ban protection.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_fail2ban_ssh_settings(
        organization_id: int, server_id: int
    ) -> dict:
        """Get SSH Fail2ban settings.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/fail2ban"
        )
