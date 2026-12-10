from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _node_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/node-deployment"


def register(mcp: FastMCP) -> None:

    # ── Deployment Commands ──────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_node_deploy_commands_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get Node.js deployment commands (build, install, start).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            _node_path(organization_id, server_id, application_id)
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_deploy_commands_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        rendering: str,
        build_command: list[str] | None = None,
        after_build_command: list[str] | None = None,
    ) -> dict:
        """Update Node.js deployment commands.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            rendering: Rendering type ('static', 'ssr', 'csr').
            build_command: Build commands as a list of strings.
            after_build_command: Commands to run after build (required for static/csr).
        """
        payload: dict[str, Any] = {"rendering": rendering}
        if build_command is not None:
            payload["build_command"] = build_command
        if after_build_command is not None:
            payload["after_build_command"] = after_build_command
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/command",
            data=payload,
        )

    # ── Environment Variables ────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_node_env_list(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List environment variables for a Node.js application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            _node_path(organization_id, server_id, application_id)
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_env_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        environment_variable: list[dict[str, str]] | None = None,
    ) -> dict:
        """Update environment variables for a Node.js application. Replaces the full list.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            environment_variable: List of dicts with 'variable_name' and 'variable_value' keys.
        """
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/environment-variable",
            data={"environment_variable": environment_variable or []},
        )

    # ── SSR Port ─────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_node_ssr_port_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get the SSR port for a Node.js application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_node_path(organization_id, server_id, application_id)}/ssr-port"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_ssr_port_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        port: int,
    ) -> dict:
        """Set/update the SSR port for a Node.js application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            port: Port number for SSR.
        """
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/ssr-port",
            data={"port": port},
        )

    # ── Nginx Config ─────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_node_nginx_config(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get custom Nginx configuration for a Node.js application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            _node_path(organization_id, server_id, application_id)
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_nginx_config_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        config_content: str,
    ) -> dict:
        """Update custom Nginx configuration for a Node.js application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            config_content: Nginx configuration content.
        """
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/nginx-conf",
            data={"config_content": config_content},
        )
