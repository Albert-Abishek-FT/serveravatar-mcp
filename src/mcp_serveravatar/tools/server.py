from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    # ── List / Show ──────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_list(organization_id: int, page: int = 1) -> dict:
        """List all servers in an organization.

        Args:
            organization_id: The organization ID.
            page: Page number for pagination.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers",
            params={"page": page},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_show(
        organization_id: int, server_id: int
    ) -> dict:
        """Get detailed information about a specific server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_status(
        organization_id: int, server_id: int
    ) -> dict:
        """Get server installation/provisioning status.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/status"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_summary(
        organization_id: int, server_id: int
    ) -> dict:
        """Get server summary (overview dashboard data).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/summary"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_resources_usage(
        organization_id: int, server_id: int
    ) -> dict:
        """Get server resource usage (CPU, RAM, disk).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/usage"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_logs(
        organization_id: int, server_id: int
    ) -> dict:
        """Get server logs.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/logs"
        )

    # ── Create / Update ──────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_create(
        organization_id: int,
        name: str,
        web_server: str = "nginx",
        database_type: str = "mysql",
        nodejs: bool = False,
        provider: str = "",
        cloud_server_provider_id: int = 0,
        version: int = 22,
        region: str = "",
        sizeSlug: str = "",
        ssh_key: bool = False,
        public_key: str = "",
        yarn: bool = False,
        availability_zone: str = "",
        linode_root_password: str = "",
        root_password_available: bool = False,
        ip: str = "",
        ssh_port: int = 22,
        root_password: str = "",
        force_cleanup: bool = False,
    ) -> dict:
        """Create a new server. Two modes: provider-based (set provider + cloud_server_provider_id) or direct installation (set root_password_available=True + ip).

        Args:
            organization_id: The organization ID.
            name: Hostname for the server.
            web_server: Web server type ('nginx', 'apache2', 'openlitespeed', 'mern').
            database_type: Database type ('mysql', 'mariadb', 'mongodb').
            nodejs: Install Node.js on the server.
            provider: Cloud provider slug ('vultr', 'digitalocean', 'linode', 'hetzner', 'lightsail'). Required for provider-based creation.
            cloud_server_provider_id: Provider account ID. Required for provider-based creation.
            version: Ubuntu version (20, 22, or 24). Required for provider-based creation.
            region: Region slug. Required for provider-based creation.
            sizeSlug: Plan/size slug. Required for provider-based creation.
            ssh_key: True if providing your own SSH key.
            public_key: SSH public key string. Required if ssh_key is True.
            yarn: Install Yarn (only for mern web server).
            availability_zone: Required if provider is lightsail.
            linode_root_password: Required if provider is linode (must include upper, lower, number, special char).
            root_password_available: True for direct installation with root password.
            ip: Server IP. Required for direct installation.
            ssh_port: SSH port (default 22). For direct installation.
            root_password: Root password. Required for direct installation.
            force_cleanup: Clean up server before installation.
        """
        payload: dict[str, Any] = {
            "name": name,
            "web_server": web_server,
            "database_type": database_type,
            "nodejs": nodejs,
        }
        if provider:
            payload["provider"] = provider
            payload["cloud_server_provider_id"] = cloud_server_provider_id
            payload["version"] = version
            payload["region"] = region
            payload["sizeSlug"] = sizeSlug
            payload["ssh_key"] = ssh_key
            if public_key:
                payload["public_key"] = public_key
            if availability_zone:
                payload["availabilityZone"] = availability_zone
            if linode_root_password:
                payload["linode_root_password"] = linode_root_password
            if yarn:
                payload["yarn"] = yarn
            return await api_client.post(
                f"/organizations/{organization_id}/servers", data=payload
            )
        else:
            payload["root_password_available"] = root_password_available
            if ip:
                payload["ip"] = ip
            if ssh_port != 22:
                payload["ssh_port"] = ssh_port
            if root_password:
                payload["root_password"] = root_password
            if force_cleanup:
                payload["forceCleanup"] = force_cleanup
            return await api_client.post(
                f"/organizations/{organization_id}/direct-installation/generate-command",
                data=payload,
            )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_update(
        organization_id: int,
        server_id: int,
        name: str = "",
        timezone: str = "",
    ) -> dict:
        """Update server settings.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            name: New hostname.
            timezone: Server timezone (e.g. 'UTC', 'America/New_York').
        """
        payload: dict[str, Any] = {}
        if name:
            payload["name"] = name
        if timezone:
            payload["timezone"] = timezone
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/settings/general",
            data=payload,
        )

    # ── Actions ──────────────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_restart(
        organization_id: int, server_id: int
    ) -> dict:
        """Restart a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/restart"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_server_destroy(
        organization_id: int, server_id: int
    ) -> dict:
        """Destroy/delete a server. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID to destroy.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_server_change_root_password(
        organization_id: int,
        server_id: int,
        password: str,
    ) -> dict:
        """Change root password of a server. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            password: New root password.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/change-root-password",
            data={"password": password, "password_confirmation": password},
        )

    # ── Services ─────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_services_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List all services on a server (nginx, apache, mysql, php-fpm, etc.).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/services"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_service_action(
        organization_id: int,
        server_id: int,
        service: str,
        action: str,
    ) -> dict:
        """Perform an action on a server service (start, stop, restart, reload).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            service: Service name (e.g. 'nginx', 'apache2', 'mysql', 'php8.2-fpm', 'redis', 'memcached').
            action: Action to perform ('start', 'stop', 'restart', 'reload').
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/services",
            data={"service": service, "action": action},
        )

    # ── Alerts ───────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_alerts_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List server alerts configuration (server_load, memory_usage, disk_usage thresholds).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/alert"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_alerts_update(
        organization_id: int,
        server_id: int,
        server_load: float = 0,
        memory_usage: int = 0,
        disk_usage: int = 0,
    ) -> dict:
        """Update server alert thresholds.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            server_load: CPU load threshold (e.g. 2.0).
            memory_usage: Memory usage threshold percentage (e.g. 80).
            disk_usage: Disk usage threshold percentage (e.g. 90).
        """
        payload: dict[str, Any] = {}
        if server_load:
            payload["server_load"] = server_load
        if memory_usage:
            payload["memory_usage"] = memory_usage
        if disk_usage:
            payload["disk_usage"] = disk_usage
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/alert",
            data=payload,
        )

    # ── Default / Disable Page ───────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_default_page(
        organization_id: int, server_id: int
    ) -> dict:
        """Get the server default page configuration.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/web-page"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_default_page_update(
        organization_id: int,
        server_id: int,
        body: str = "",
    ) -> dict:
        """Update the server default page content.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            body: HTML content for the default page.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/web-page",
            data={"body": body},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_disable_page(
        organization_id: int, server_id: int
    ) -> dict:
        """Get the server disable page configuration.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/web-page",
            params={"disabled": "true"},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_disable_page_update(
        organization_id: int,
        server_id: int,
        body: str = "",
    ) -> dict:
        """Update the server disable page content.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            body: HTML content for the disable page.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/web-page",
            params={"disabled": "true"},
            data={"body": body},
        )

    # ── Restart Schedule ─────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_restart_schedule_update(
        organization_id: int,
        server_id: int,
        restart_schedule: str = "",
        restart_hour: int = 0,
    ) -> dict:
        """Configure automatic server restart schedule.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            restart_schedule: Schedule type ('daily', 'weekly', 'monthly', 'specific_hour', or empty to disable).
            restart_hour: UTC hour (0-23) for specific_hour schedule.
        """
        payload: dict[str, Any] = {}
        if restart_schedule:
            payload["restart_schedule"] = restart_schedule
        if restart_hour:
            payload["restart_hour"] = restart_hour
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/restart-server",
            data=payload,
        )

    # ── Tags ─────────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_tags_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List tags on a server (reads from server details since GET /tags is not available).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        result = await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}"
        )
        if isinstance(result, dict) and "server" in result:
            return {"tags": result["server"].get("tags", [])}
        return result

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_tags_update(
        organization_id: int,
        server_id: int,
        tags: list[str] | None = None,
    ) -> dict:
        """Update tags on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            tags: List of tag strings to set on the server.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/tags",
            data={"tags": tags or []},
        )

    # ── PHP / Services ──────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_php_install(
        organization_id: int,
        server_id: int,
        version: str,
    ) -> dict:
        """Install an additional PHP version on the server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            version: PHP version to install (e.g. '8.3', '8.2', '8.1', '7.4').
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/services/install-php-version",
            data={"service": version},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_server_php_fpm_get(
        organization_id: int,
        server_id: int,
        service: str,
    ) -> dict:
        """Get PHP-FPM configuration content.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            service: PHP-FPM service name (e.g. 'php8.2-fpm', 'php8.1-fpm').
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/services/php-fpm",
            data={"service": service},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_server_php_fpm_update(
        organization_id: int,
        server_id: int,
        service: str,
        content: str,
    ) -> dict:
        """Update PHP-FPM configuration content.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            service: PHP-FPM service name (e.g. 'php8.2-fpm', 'php8.1-fpm').
            content: Updated content for the PHP-FPM INI file.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/services/php-fpm",
            data={"service": service, "content": content},
        )
