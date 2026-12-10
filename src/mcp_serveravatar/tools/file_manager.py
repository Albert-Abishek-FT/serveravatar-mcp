from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def _fm_path(org: int, srv: int, app: int) -> str:
    return f"/organizations/{org}/servers/{srv}/applications/{app}/file-managers"


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_file_manager_list(
        organization_id: int,
        server_id: int,
        application_id: int,
        path: str = "/",
    ) -> dict:
        """List files and directories in an application's file system.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            path: Directory path to list (relative to app root).
        """
        return await api_client.get(
            _fm_path(organization_id, server_id, application_id),
            params={"path": path},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_file_manager_read(
        organization_id: int,
        server_id: int,
        application_id: int,
        path: str,
        filename: str,
    ) -> dict:
        """Read the contents of a file.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            path: Directory path containing the file (e.g. 'public_html').
            filename: Name of the file to read (e.g. 'index.html').
        """
        return await api_client.get(
            f"{_fm_path(organization_id, server_id, application_id)}/file",
            params={"path": path, "filename": filename},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        name: str,
        type: str = "file",
        path: str = "/",
    ) -> dict:
        """Create a file or directory.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            name: Name of the new file or folder (e.g. 'api.php').
            type: 'file' or 'folder'.
            path: Parent directory path (e.g. '/public_html').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file/create",
            data={"name": name, "path": path, "type": type},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        filename: str,
        body: str,
        path: str = "/",
    ) -> dict:
        """Update file content.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            filename: Name of the file to update (e.g. 'api.php').
            body: New file content.
            path: Directory containing the file (e.g. '/public_html').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file",
            data={"filename": filename, "body": body, "path": path},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_file_manager_delete(
        organization_id: int,
        server_id: int,
        application_id: int,
        selected_files: list[str],
        path: str = "/",
    ) -> dict:
        """Delete files or directories. DESTRUCTIVE — cannot be undone.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            selected_files: List of file/folder names to delete (e.g. ['test.php', 'old_folder']).
            path: Directory containing the files (e.g. '/public_html').
        """
        return await api_client.delete(
            f"{_fm_path(organization_id, server_id, application_id)}/file/delete",
            data={"selected_files": selected_files, "path": path},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_permissions(
        organization_id: int,
        server_id: int,
        application_id: int,
        selected_files: list[str],
        user_read: str = "r",
        user_write: str = "w",
        user_execute: str = "",
        group_read: str = "r",
        group_write: str = "",
        group_execute: str = "",
        other_read: str = "r",
        other_write: str = "",
        other_execute: str = "",
        path: str = "/",
    ) -> dict:
        """Update file/directory permissions.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            selected_files: List of file/folder names (e.g. ['api.php']).
            user_read: 'r' or '' for user read.
            user_write: 'w' or '' for user write.
            user_execute: 'x' or '' for user execute.
            group_read: 'r' or '' for group read.
            group_write: 'w' or '' for group write.
            group_execute: 'x' or '' for group execute.
            other_read: 'r' or '' for other read.
            other_write: 'w' or '' for other write.
            other_execute: 'x' or '' for other execute.
            path: Directory containing the files (e.g. '/public_html').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/permission-update",
            data={
                "selected_files": selected_files,
                "path": path,
                "user": {"read": user_read, "write": user_write, "execute": user_execute},
                "group": {"read": group_read, "write": group_write, "execute": group_execute},
                "other": {"read": other_read, "write": other_write, "execute": other_execute},
            },
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_rename(
        organization_id: int,
        server_id: int,
        application_id: int,
        file_name: str,
        file_rename: str,
        path: str = "/",
    ) -> dict:
        """Rename a file or directory.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            file_name: Current name of the file/folder (e.g. 'api.php').
            file_rename: New name (e.g. 'test.php').
            path: Directory containing the file (e.g. '/public_html').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file/rename",
            data={"file_name": file_name, "file_rename": file_rename, "path": path},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_move(
        organization_id: int,
        server_id: int,
        application_id: int,
        selected_files: list[str],
        path: str = "",
        destination: str = "",
    ) -> dict:
        """Move files/folders to another directory.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            selected_files: List of file/folder names to move (e.g. ['api.php']).
            path: Source directory (e.g. 'public_html').
            destination: Destination directory (e.g. 'public_html/archive').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file/move",
            data={"selected_files": selected_files, "path": path, "destination": destination},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_copy(
        organization_id: int,
        server_id: int,
        application_id: int,
        selected_files: list[str],
        path: str = "",
        destination: str = "",
    ) -> dict:
        """Copy files/folders to another directory.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            selected_files: List of file/folder names to copy (e.g. ['api.php']).
            path: Source directory (e.g. 'public_html').
            destination: Destination directory (e.g. 'public_html/backup').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file/copy",
            data={"selected_files": selected_files, "path": path, "destination": destination},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_compress(
        organization_id: int,
        server_id: int,
        application_id: int,
        name: str,
        selected_files: list[str],
        type: str = ".zip",
        path: str = "/",
    ) -> dict:
        """Compress files/folders into an archive.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            name: Archive name (without extension, e.g. 'backup').
            selected_files: List of file/folder names to compress.
            type: Archive type: '.zip', '.tar', '.tar.gz', or '.tar.bz2'.
            path: Directory containing the files (e.g. '/public_html').
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file/compress",
            data={"name": name, "selected_files": selected_files, "type": type, "path": path},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_file_manager_uncompress(
        organization_id: int,
        server_id: int,
        application_id: int,
        name: str,
        path: str = "/",
        destination: str = "",
    ) -> dict:
        """Extract/uncompress an archive file.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            name: Archive filename (e.g. 'backup.zip').
            path: Directory containing the archive (e.g. '/public_html').
            destination: Extraction destination directory (empty = same directory).
        """
        return await api_client.patch(
            f"{_fm_path(organization_id, server_id, application_id)}/file/uncompress",
            data={"name": name, "path": path, "destination": destination},
        )
