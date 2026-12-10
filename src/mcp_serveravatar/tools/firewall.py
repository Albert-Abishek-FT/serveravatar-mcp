from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_firewall_status(
        organization_id: int, server_id: int
    ) -> dict:
        """Get firewall status (enabled/disabled) for a server.

        Reads the firewall field from the server show endpoint.
        The GET /firewall endpoint is a toggle and must NOT be used for status checks.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        result = await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}"
        )
        if isinstance(result, dict) and "server" in result:
            srv = result["server"]
            return {"firewall": srv.get("firewall", 0), "enabled": bool(srv.get("firewall", 0))}
        return result

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_firewall_toggle(
        organization_id: int, server_id: int
    ) -> dict:
        """Toggle firewall on/off for a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/firewall"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_firewall_list_rules(
        organization_id: int, server_id: int
    ) -> dict:
        """List all firewall rules on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/firewall-rules"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_firewall_create_rule(
        organization_id: int,
        server_id: int,
        start_port: int,
        protocol: str = "tcp",
        traffic: str = "allow",
        end_port: int = 0,
        ip: str = "",
        description: str = "",
    ) -> dict:
        """Create a firewall rule.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            start_port: Start port number (1-65534).
            protocol: Protocol ('all', 'tcp', 'udp'). Ranges need 'tcp' or 'udp'.
            traffic: Traffic policy ('allow' or 'deny').
            end_port: End port for a range (must be higher than start_port). 0 = single port.
            ip: IPv4 address to restrict the rule to (empty = any).
            description: Optional description.
        """
        payload: dict = {"start_port": start_port, "protocol": protocol, "traffic": traffic}
        if end_port:
            payload["end_port"] = str(end_port)
        if ip:
            payload["ip"] = ip
        if description:
            payload["description"] = description
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/firewall-rules",
            data=payload,
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_firewall_destroy_rule(
        organization_id: int,
        server_id: int,
        rule_id: int,
    ) -> dict:
        """Delete a firewall rule. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            rule_id: The firewall rule ID to delete.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/firewall-rules/{rule_id}"
        )
