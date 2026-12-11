from __future__ import annotations

from typing import Any

from mcp.server import MCPServer

from ..client import api_client
from ..permissions import require_permission


def _node_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/node-deployment"


def register(mcp: MCPServer) -> None:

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

    def _mask_value(value: str) -> str:
        """Mask sensitive env var values, showing only the first 4 characters."""
        if len(value) <= 4:
            return "****"
        return value[:4] + "****"

    def _extract_env_vars(response: dict) -> list[dict[str, str]]:
        """Extract environment_variable list from any nesting level in the API response."""
        if not isinstance(response, dict):
            return []
        for key, val in response.items():
            if key == "environment_variable" and isinstance(val, list):
                return val
            if isinstance(val, dict):
                result = _extract_env_vars(val)
                if result:
                    return result
        return []

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_node_env_list(
        organization_id: int,
        server_id: int,
        application_id: int,
        show_values: bool = False,
    ) -> dict:
        """List environment variables for a Node.js application.

        Values are masked by default to prevent accidental credential exposure.
        Set show_values=True only when you need the actual values (e.g. before updating).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            show_values: If False (default), masks env var values to prevent credential leaks.
        """
        result = await api_client.get(
            _node_path(organization_id, server_id, application_id)
        )
        if not show_values and isinstance(result, dict):
            def _find_and_mask(obj: dict) -> bool:
                """Recursively find and mask environment_variable lists."""
                found = False
                for key, val in obj.items():
                    if key == "environment_variable" and isinstance(val, list):
                        obj[key] = [
                            {**v, "variable_value": _mask_value(str(v["variable_value"]))}
                            if isinstance(v, dict) and "variable_value" in v
                            else v
                            for v in val
                        ]
                        found = True
                    elif isinstance(val, dict):
                        found = _find_and_mask(val) or found
                return found
            if _find_and_mask(result):
                result["_note"] = "Values are masked. Use show_values=True to see actual values."
        return result

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_env_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        environment_variable: list[dict[str, str]] | None = None,
    ) -> dict:
        """Replace ALL environment variables for a Node.js application.

        WARNING: This replaces the entire env var list. Use serveravatar_node_env_add
        or serveravatar_node_env_remove for safe single-variable operations.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            environment_variable: Full list of dicts with 'variable_name' and 'variable_value' keys.
        """
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/environment-variable",
            data={"environment_variable": environment_variable or []},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_env_add(
        organization_id: int,
        server_id: int,
        application_id: int,
        variable_name: str,
        variable_value: str,
    ) -> dict:
        """Add or update a single environment variable without affecting others.

        Fetches the current list, adds/updates the variable, and sends the full list back.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            variable_name: The env var name to add or update.
            variable_value: The value to set.
        """
        current = await api_client.get(
            _node_path(organization_id, server_id, application_id)
        )
        env_vars = _extract_env_vars(current) if isinstance(current, dict) else []
        found = False
        for var in env_vars:
            if isinstance(var, dict) and var.get("variable_name") == variable_name:
                var["variable_value"] = variable_value
                found = True
                break
        if not found:
            env_vars.append({"variable_name": variable_name, "variable_value": variable_value})
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/environment-variable",
            data={"environment_variable": env_vars},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_node_env_remove(
        organization_id: int,
        server_id: int,
        application_id: int,
        variable_name: str,
    ) -> dict:
        """Remove a single environment variable without affecting others.

        Fetches the current list, removes the named variable, and sends the updated list back.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            variable_name: The env var name to remove.
        """
        current = await api_client.get(
            _node_path(organization_id, server_id, application_id)
        )
        env_vars = _extract_env_vars(current) if isinstance(current, dict) else []
        original_count = len(env_vars)
        env_vars = [v for v in env_vars if not (isinstance(v, dict) and v.get("variable_name") == variable_name)]
        if len(env_vars) == original_count:
            return {"error": f"Variable '{variable_name}' not found in current environment variables."}
        return await api_client.patch(
            f"{_node_path(organization_id, server_id, application_id)}/environment-variable",
            data={"environment_variable": env_vars},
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
