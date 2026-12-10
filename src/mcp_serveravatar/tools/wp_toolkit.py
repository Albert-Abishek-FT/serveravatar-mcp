from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _wptk_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/wordpress-toolkit"


def register(mcp: FastMCP) -> None:

    # -- Plugins ----------------------------------------------------------

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_toolkit_list_plugins(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List WordPress plugins installed on an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_wptk_path(organization_id, server_id, application_id)}/plugins/list"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_install_plugin(
        organization_id: int,
        server_id: int,
        application_id: int,
        plugin: str,
    ) -> dict:
        """Install a WordPress plugin by slug.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            plugin: Plugin slug from wordpress.org (e.g. 'woocommerce', 'yoast-seo').
        """
        return await api_client.post(
            f"{_wptk_path(organization_id, server_id, application_id)}/plugins/install",
            data={"plugin": plugin},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_activate_plugin(
        organization_id: int,
        server_id: int,
        application_id: int,
        plugin: str,
    ) -> dict:
        """Activate a WordPress plugin.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            plugin: Plugin slug.
        """
        return await api_client.patch(
            f"{_wptk_path(organization_id, server_id, application_id)}/plugins/toggle",
            data={"plugin": plugin, "action": "activate"},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_deactivate_plugin(
        organization_id: int,
        server_id: int,
        application_id: int,
        plugin: str,
    ) -> dict:
        """Deactivate a WordPress plugin.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            plugin: Plugin slug.
        """
        return await api_client.patch(
            f"{_wptk_path(organization_id, server_id, application_id)}/plugins/toggle",
            data={"plugin": plugin, "action": "deactivate"},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_update_plugin(
        organization_id: int,
        server_id: int,
        application_id: int,
        plugin: str,
        version: str = "",
    ) -> dict:
        """Update a WordPress plugin to a specific or latest version.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            plugin: Plugin slug.
            version: Target version (empty for latest).
        """
        payload: dict[str, Any] = {"plugin": plugin}
        if version:
            payload["version"] = version
        return await api_client.patch(
            f"{_wptk_path(organization_id, server_id, application_id)}/plugins/update",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_wp_toolkit_delete_plugin(
        organization_id: int,
        server_id: int,
        application_id: int,
        plugin: str,
    ) -> dict:
        """Uninstall a WordPress plugin. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            plugin: Plugin slug to uninstall.
        """
        return await api_client.delete(
            f"{_wptk_path(organization_id, server_id, application_id)}/plugins/uninstall",
            data={"plugin": plugin},
        )

    # -- Themes -----------------------------------------------------------

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_toolkit_list_themes(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List WordPress themes installed on an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_wptk_path(organization_id, server_id, application_id)}/themes/list"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_install_theme(
        organization_id: int,
        server_id: int,
        application_id: int,
        theme: str,
    ) -> dict:
        """Install a WordPress theme by slug.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            theme: Theme slug from wordpress.org.
        """
        return await api_client.post(
            f"{_wptk_path(organization_id, server_id, application_id)}/themes/install",
            data={"theme": theme},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_activate_theme(
        organization_id: int,
        server_id: int,
        application_id: int,
        theme: str,
    ) -> dict:
        """Activate a WordPress theme.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            theme: Theme slug.
        """
        return await api_client.patch(
            f"{_wptk_path(organization_id, server_id, application_id)}/themes/activate",
            data={"theme": theme},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_wp_toolkit_delete_theme(
        organization_id: int,
        server_id: int,
        application_id: int,
        theme: str,
    ) -> dict:
        """Uninstall a WordPress theme. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            theme: Theme slug to uninstall.
        """
        return await api_client.delete(
            f"{_wptk_path(organization_id, server_id, application_id)}/themes/uninstall",
            data={"theme": theme},
        )

    # -- Core Updates -----------------------------------------------------

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_core_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        version: str = "",
    ) -> dict:
        """Update WordPress core to a specific or latest version.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            version: Target version (empty for latest).
        """
        payload: dict[str, Any] = {}
        if version:
            payload["version"] = version
        return await api_client.patch(
            f"{_wptk_path(organization_id, server_id, application_id)}/core-update",
            data=payload or None,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_database_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        dry_run: bool = True,
    ) -> dict:
        """Update WordPress database schema (run dbDelta).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            dry_run: True to preview changes, False to apply.
        """
        return await api_client.patch(
            f"{_wptk_path(organization_id, server_id, application_id)}/database/update",
            data={"dry_run": str(dry_run).lower()},
        )

    # -- WP Admins (via application endpoint, not toolkit) ----------------

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_toolkit_list_admins(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List WordPress administrator users.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/wordpress/admins"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_toolkit_create_magic_link(
        organization_id: int,
        server_id: int,
        application_id: int,
        username: str,
    ) -> dict:
        """Create a magic login link for a WordPress admin user.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            username: WordPress admin username.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/wordpress/admins/{username}/create-magic-link"
        )
