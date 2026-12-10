from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_cronjob_list(
        organization_id: int, server_id: int
    ) -> dict:
        """List all cronjobs on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/cronjobs"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cronjob_create(
        organization_id: int,
        server_id: int,
        command: str,
        user: str = "root",
        frequency: str = "",
        minute: str = "*",
        hour: str = "*",
        day: str = "*",
        month: str = "*",
        weekday: str = "*",
    ) -> dict:
        """Create a new cronjob.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            command: Command to execute.
            user: System user to run the command as.
            frequency: Shortcut frequency ('everyMinute', 'hourly', 'daily', 'weekly', 'monthly', 'custom').
            minute: Cron minute field (0-59, * for every).
            hour: Cron hour field (0-23).
            day: Cron day field (1-31).
            month: Cron month field (1-12).
            weekday: Cron weekday field (0-7, 0 and 7 are Sunday).
        """
        payload = {
            "command": command,
            "user": user,
            "minute": minute,
            "hour": hour,
            "day": day,
            "month": month,
            "weekday": weekday,
        }
        if frequency:
            payload["frequency"] = frequency
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/cronjobs",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_cronjob_update(
        organization_id: int,
        server_id: int,
        cronjob_id: int,
        command: str = "",
        user: str = "",
        minute: str = "",
        hour: str = "",
        day: str = "",
        month: str = "",
        weekday: str = "",
    ) -> dict:
        """Update an existing cronjob.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            cronjob_id: The cronjob ID.
            command: Updated command.
            user: Updated system user.
            minute: Updated cron minute.
            hour: Updated cron hour.
            day: Updated cron day.
            month: Updated cron month.
            weekday: Updated cron weekday.
        """
        payload = {}
        for key, val in [
            ("command", command), ("user", user), ("minute", minute),
            ("hour", hour), ("day", day), ("month", month), ("weekday", weekday),
        ]:
            if val:
                payload[key] = val
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/cronjobs/{cronjob_id}",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_cronjob_destroy(
        organization_id: int,
        server_id: int,
        cronjob_id: int,
    ) -> dict:
        """Delete a cronjob. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            cronjob_id: The cronjob ID to delete.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/cronjobs/{cronjob_id}"
        )
