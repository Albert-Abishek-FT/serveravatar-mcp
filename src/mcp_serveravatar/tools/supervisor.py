from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _sup_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/supervisors"


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_supervisor_list(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List all supervisor processes for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            _sup_path(organization_id, server_id, application_id)
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_supervisor_show(
        organization_id: int, server_id: int, application_id: int, supervisor_id: int
    ) -> dict:
        """Get details of a supervisor process.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID.
        """
        return await api_client.get(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_supervisor_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        name: str,
        command: str,
        user: str = "root",
        directory: str = "",
        numprocs: int = 1,
        autostart: bool = True,
        autorestart: bool = True,
    ) -> dict:
        """Create a new supervisor process.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            name: Process name.
            command: Command to run.
            user: System user to run as.
            directory: Working directory.
            numprocs: Number of process instances.
            autostart: Start automatically on boot.
            autorestart: Restart on crash.
        """
        payload: dict[str, Any] = {
            "name": name,
            "command": command,
            "user": user,
            "numprocs": numprocs,
            "autostart": autostart,
            "autorestart": autorestart,
        }
        if directory:
            payload["directory"] = directory
        return await api_client.post(
            _sup_path(organization_id, server_id, application_id),
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_supervisor_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        supervisor_id: int,
        command: str = "",
        user: str = "",
        directory: str = "",
        numprocs: int = 0,
        autostart: bool | None = None,
        autorestart: bool | None = None,
    ) -> dict:
        """Update a supervisor process configuration.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID.
            command: Updated command.
            user: Updated system user.
            directory: Updated working directory.
            numprocs: Updated number of instances.
            autostart: Updated autostart setting.
            autorestart: Updated autorestart setting.
        """
        payload: dict[str, Any] = {}
        if command:
            payload["command"] = command
        if user:
            payload["user"] = user
        if directory:
            payload["directory"] = directory
        if numprocs:
            payload["numprocs"] = numprocs
        if autostart is not None:
            payload["autostart"] = autostart
        if autorestart is not None:
            payload["autorestart"] = autorestart
        return await api_client.patch(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_supervisor_destroy(
        organization_id: int,
        server_id: int,
        application_id: int,
        supervisor_id: int,
    ) -> dict:
        """Delete a supervisor process. DESTRUCTIVE.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID to delete.
        """
        return await api_client.delete(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_supervisor_start(
        organization_id: int,
        server_id: int,
        application_id: int,
        supervisor_id: int,
    ) -> dict:
        """Start a supervisor process.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID.
        """
        return await api_client.post(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}/start"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_supervisor_stop(
        organization_id: int,
        server_id: int,
        application_id: int,
        supervisor_id: int,
    ) -> dict:
        """Stop a supervisor process.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID.
        """
        return await api_client.post(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}/stop"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_supervisor_restart(
        organization_id: int,
        server_id: int,
        application_id: int,
        supervisor_id: int,
    ) -> dict:
        """Restart a supervisor process.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID.
        """
        return await api_client.post(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}/restart"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_supervisor_logs(
        organization_id: int,
        server_id: int,
        application_id: int,
        supervisor_id: int,
    ) -> dict:
        """Get logs for a supervisor process.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            supervisor_id: The supervisor process ID.
        """
        return await api_client.get(
            f"{_sup_path(organization_id, server_id, application_id)}/{supervisor_id}/logs"
        )
