from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_blueprint_list(
        organization_id: int = 0, per_page: int = 10
    ) -> dict:
        """List WordPress blueprints. If organization_id is provided, lists org blueprints; otherwise lists account blueprints.

        Args:
            organization_id: The organization ID (0 for account-level listing).
            per_page: Number of results per page.
        """
        if organization_id:
            return await api_client.get(
                f"/organizations/{organization_id}/wordpress-blueprints"
            )
        return await api_client.get(
            "/wordpress-blueprints", params={"per_page": per_page}
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_blueprint_show(blueprint_id: int) -> dict:
        """Get details of a WordPress blueprint.

        Args:
            blueprint_id: The blueprint ID.
        """
        return await api_client.get(f"/wordpress-blueprints/{blueprint_id}")

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_wp_blueprint_create(
        name: str,
        selectedPlugins: list[dict[str, Any]] | None = None,
        selectedThemes: list[dict[str, Any]] | None = None,
        language: str = "en_US",
        timezone: str = "UTC",
        dateFormat: str = "F j, Y",
        timeFormat: str = "g:i a",
        removeHelloWorld: bool = True,
        removeSamplePage: bool = True,
        deleteAllThemes: bool = False,
        deleteAllPlugins: bool = False,
        deleteUnneededCoreFile: bool = False,
        SEIndexingDisable: bool = False,
        organizeUploadFolders: bool = True,
    ) -> dict:
        """Create a new WordPress blueprint (preset of plugins, themes, settings).

        Args:
            name: Blueprint name (max 80 chars).
            selectedPlugins: List of plugin objects with name, slug, activate, icon_url.
            selectedThemes: List of theme objects with name, slug, activate, screenshot_url.
            language: WordPress language code.
            timezone: Timezone string.
            dateFormat: PHP date format.
            timeFormat: PHP time format.
            removeHelloWorld: Remove Hello World post.
            removeSamplePage: Remove sample page.
            deleteAllThemes: Delete all default themes.
            deleteAllPlugins: Delete all default plugins.
            deleteUnneededCoreFile: Delete unneeded core files.
            SEIndexingDisable: Disable search engine indexing.
            organizeUploadFolders: Organize uploads by year/month.
        """
        payload: dict[str, Any] = {
            "name": name,
            "selectedPlugins": selectedPlugins or [],
            "selectedThemes": selectedThemes or [],
            "language": language,
            "timezone": timezone,
            "dateFormat": dateFormat,
            "timeFormat": timeFormat,
            "removeHelloWorld": removeHelloWorld,
            "removeSamplePage": removeSamplePage,
            "deleteAllThemes": deleteAllThemes,
            "deleteAllPlugins": deleteAllPlugins,
            "deleteUnneededCoreFile": deleteUnneededCoreFile,
            "SEIndexingDisable": SEIndexingDisable,
            "organizeUploadFolders": organizeUploadFolders,
        }
        return await api_client.post("/wordpress-blueprints", data=payload)

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_blueprint_browse_themes(
        search: str = "",
        browse: str = "popular",
        page: int = 1,
        per_page: int = 20,
    ) -> dict:
        """Browse public WordPress themes available for blueprints.

        Args:
            search: Search query (max 120 chars).
            browse: Browse category: 'featured', 'popular', 'new', or 'updated'.
            page: Page number (min 1).
            per_page: Results per page (1-100, default 20).
        """
        params: dict[str, Any] = {"browse": browse, "page": page, "per_page": per_page}
        if search:
            params["search"] = search
        return await api_client.get("/wordpress-blueprints/themes", params=params)

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_wp_blueprint_browse_plugins(
        search: str = "",
        browse: str = "popular",
        page: int = 1,
        per_page: int = 20,
    ) -> dict:
        """Browse public WordPress plugins available for blueprints.

        Args:
            search: Search query (max 120 chars).
            browse: Browse category: 'featured', 'popular', 'new', 'updated', or 'beta'.
            page: Page number (min 1).
            per_page: Results per page (1-100, default 20).
        """
        params: dict[str, Any] = {"browse": browse, "page": page, "per_page": per_page}
        if search:
            params["search"] = search
        return await api_client.get("/wordpress-blueprints/plugins", params=params)

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_wp_blueprint_delete(blueprint_id: int) -> dict:
        """Delete a WordPress blueprint. DESTRUCTIVE.

        Args:
            blueprint_id: The blueprint ID to delete.
        """
        return await api_client.delete(f"/wordpress-blueprints/{blueprint_id}")
