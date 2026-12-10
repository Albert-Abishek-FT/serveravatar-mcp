from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_organization_list() -> dict:
        """List all organizations in your ServerAvatar account."""
        return await api_client.get("/organizations")

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_organization_show(organization_id: int) -> dict:
        """Get details of a specific organization.

        Args:
            organization_id: The organization ID.
        """
        return await api_client.get(f"/organizations/{organization_id}")

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_organization_create(
        name: str,
    ) -> dict:
        """Create a new organization.

        Args:
            name: Name for the new organization.
        """
        return await api_client.post("/organizations", data={"name": name})

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_organization_update(
        organization_id: int,
        name: str,
    ) -> dict:
        """Update an existing organization.

        Args:
            organization_id: The organization ID.
            name: New name for the organization.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}", data={"name": name}
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_organization_delete(organization_id: int) -> dict:
        """Delete an organization. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID to delete.
        """
        return await api_client.delete(f"/organizations/{organization_id}")

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_organization_members(organization_id: int) -> dict:
        """List members of an organization.

        Args:
            organization_id: The organization ID.
        """
        return await api_client.get(f"/organizations/{organization_id}/members")

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_organization_invite_member(
        organization_id: int,
        email: str,
        role: str = "member",
    ) -> dict:
        """Invite a member to an organization.

        Args:
            organization_id: The organization ID.
            email: Email address of the person to invite.
            role: Role for the member (e.g. 'member', 'admin').
        """
        return await api_client.post(
            f"/organizations/{organization_id}/members",
            data={"email": email, "role": role},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_organization_remove_member(
        organization_id: int,
        member_id: int,
    ) -> dict:
        """Remove a member from an organization.

        Args:
            organization_id: The organization ID.
            member_id: The member ID to remove.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/members/{member_id}"
        )
