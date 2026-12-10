from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_8g_firewall_status(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get 8G WAF (Web Application Firewall) status for an application.

        Returns the application details including the 8g_firewall field.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        result = await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}"
        )
        if isinstance(result, dict) and "application" in result:
            app = result["application"]
            return {"8g_firewall": app.get("8g_firewall", False)}
        return result

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_8g_firewall_toggle(
        organization_id: int,
        server_id: int,
        application_id: int,
        enabled: bool = True,
    ) -> dict:
        """Toggle 8G WAF (Web Application Firewall) for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            enabled: True to enable, False to disable the 8G WAF.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/firewall/8g/toggle",
            data={"enabled": enabled},
        )
