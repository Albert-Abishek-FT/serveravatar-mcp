from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _git_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/git"


def register(mcp: FastMCP) -> None:

    # ── Deployment Script ───────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_deploy_script_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get deployment script for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_git_path(organization_id, server_id, application_id)}/script"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_git_deploy_script_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        script: str,
    ) -> dict:
        """Create/update the deployment script for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            script: Deployment script content (commands separated by newlines).
        """
        return await api_client.post(
            f"{_git_path(organization_id, server_id, application_id)}/script",
            data={"script": script},
        )

    # ── Deployment Script Log ───────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_deploy_script_log(
        organization_id: int,
        server_id: int,
        application_id: int,
        git_deployment_script_id: int,
    ) -> dict:
        """Get deployment script execution log/output.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            git_deployment_script_id: The deployment script ID.
        """
        return await api_client.get(
            f"{_git_path(organization_id, server_id, application_id)}/deployment-script/{git_deployment_script_id}/output"
        )

    # ── Commit Record ───────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_deploy_commit_record(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get webhook/deployment commit history (paginated).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"{_git_path(organization_id, server_id, application_id)}/commit-record"
        )

    # ── Deployment Key ──────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_deploy_key(
        organization_id: int, server_id: int
    ) -> dict:
        """Get the server's git deployment SSH key.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/git/key"
        )

    # ── Repositories (from git provider) ────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_deploy_repositories(
        organization_id: int,
        git_provider_id: int,
    ) -> dict:
        """List repositories from a connected git provider.

        Args:
            organization_id: The organization ID.
            git_provider_id: The git provider ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/git-providers/{git_provider_id}/repositories"
        )

    # ── Branches ────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_git_deploy_branches(
        organization_id: int,
        git_provider_id: int,
        provider: str,
        username: str = "",
        repository_name: str = "",
        workspace_slug: str = "",
        repository_slug: str = "",
        project_id: str = "",
    ) -> dict:
        """List branches for a repository from a git provider.

        Args:
            organization_id: The organization ID.
            git_provider_id: The git provider ID.
            provider: Provider type: 'github', 'bitbucket', or 'gitlab'.
            username: GitHub username (required for github).
            repository_name: GitHub repository name (required for github).
            workspace_slug: Bitbucket workspace slug (required for bitbucket).
            repository_slug: Bitbucket repository slug (required for bitbucket).
            project_id: GitLab project ID (required for gitlab).
        """
        payload: dict[str, Any] = {"provider": provider}
        if provider == "github":
            payload["username"] = username
            payload["repository_name"] = repository_name
        elif provider == "bitbucket":
            payload["workspace_slug"] = workspace_slug
            payload["repository_slug"] = repository_slug
        elif provider == "gitlab":
            payload["project_id"] = project_id
        return await api_client.post(
            f"/organizations/{organization_id}/git-providers/{git_provider_id}/branches",
            data=payload,
        )

    # ── Auto-pull (Webhook) ─────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_git_deploy_webhook_toggle(
        organization_id: int,
        server_id: int,
        application_id: int,
        enable: bool = True,
    ) -> dict:
        """Enable or disable git webhook (auto-pull) for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            enable: True to enable, False to disable.
        """
        status = "true" if enable else "false"
        return await api_client.patch(
            f"{_git_path(organization_id, server_id, application_id)}/webhook/{status}"
        )

    # ── Checkout Branch ──────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_git_deploy_checkout(
        organization_id: int,
        server_id: int,
        application_id: int,
        branch: str,
    ) -> dict:
        """Checkout/switch to a different branch on the deployed application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            branch: Branch name to checkout.
        """
        return await api_client.post(
            f"{_git_path(organization_id, server_id, application_id)}/checkout",
            data={"branch": branch},
        )
