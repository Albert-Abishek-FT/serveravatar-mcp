from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from ..client import api_client
from ..permissions import require_permission


def register(mcp: FastMCP) -> None:

    # ── List / Show ──────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_list(
        organization_id: int, server_id: int, page: int = 1
    ) -> dict:
        """List all applications on a server.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            page: Page number for pagination.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications",
            params={"page": page},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_list_org(
        organization_id: int, page: int = 1
    ) -> dict:
        """List all applications across the organization.

        Args:
            organization_id: The organization ID.
            page: Page number for pagination.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/applications",
            params={"page": page},
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_show(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get detailed information about an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}"
        )

    # ── Create ───────────────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_create(
        organization_id: int,
        server_id: int,
        name: str,
        method: str = "custom",
        framework: str = "custom",
        temp_domain: bool = True,
        temp_sub_domain_name: str = "",
        hostname: str = "",
        systemUser: str = "new",
        systemUserId: int = 0,
        systemUserInfo_username: str = "",
        systemUserInfo_password: str = "",
        php_version: str = "8.2",
        webroot: str = "",
        www: bool = False,
        title: str = "",
        username: str = "",
        password: str = "",
        email: str = "",
        database_name: str = "",
        install_litespeed_cache_plugin: bool = False,
        timezone: str = "",
        site_language: str = "",
        db_prefix: str = "",
        wordpress_blueprint_id: int = 0,
        database_server: int = 0,
    ) -> dict:
        """Create an application (custom, WordPress, Mautic, or Moodle).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            name: Application name.
            method: 'custom' for custom apps, 'one_click' for WordPress/Mautic/Moodle.
            framework: 'custom', 'wordpress', 'mautic', or 'moodle'.
            temp_domain: True to use a ServerAvatar temporary domain.
            temp_sub_domain_name: Subdomain name (required if temp_domain=True).
            hostname: Custom hostname (required if temp_domain=False, e.g. 'example.com').
            systemUser: 'new' to create a new system user, 'existing' to use an existing one.
            systemUserId: System user ID (required if systemUser='existing').
            systemUserInfo_username: Username for new system user (required if systemUser='new').
            systemUserInfo_password: Password for new system user (required if systemUser='new').
            php_version: PHP version (7.2, 7.3, 7.4, 8.0, 8.1, 8.2, 8.3, 8.4, 8.5).
            webroot: Custom webroot path (optional).
            www: True to add www domain.
            title: WordPress site title (required for WordPress).
            username: WordPress admin username (required for WordPress).
            password: WordPress admin password (required for WordPress).
            email: WordPress admin email (optional for WordPress).
            database_name: Database name (required for WordPress).
            install_litespeed_cache_plugin: Install LiteSpeed Cache (required for WordPress).
            timezone: Timezone for WordPress site (optional).
            site_language: Language for WordPress site (optional).
            db_prefix: Database table prefix for WordPress (optional, e.g. 'wp_').
            wordpress_blueprint_id: Blueprint ID to apply after WP install (optional).
            database_server: Remote database server ID (optional for WordPress).
        """
        payload: dict[str, Any] = {
            "name": name,
            "method": method,
            "framework": framework,
            "temp_domain": temp_domain,
            "php_version": php_version,
            "www": www,
        }
        if temp_domain and temp_sub_domain_name:
            payload["temp_sub_domain_name"] = temp_sub_domain_name
        if not temp_domain and hostname:
            payload["hostname"] = hostname
        payload["systemUser"] = systemUser
        if systemUser == "existing" and systemUserId:
            payload["systemUserId"] = systemUserId
        if systemUser == "new":
            payload["systemUserInfo"] = {
                "username": systemUserInfo_username,
                "password": systemUserInfo_password,
            }
        if webroot:
            payload["webroot"] = webroot
        if framework == "wordpress":
            payload["title"] = title
            payload["username"] = username
            payload["password"] = password
            payload["database_name"] = database_name
            payload["install_litespeed_cache_plugin"] = install_litespeed_cache_plugin
            if email:
                payload["email"] = email
            if timezone:
                payload["timezone"] = timezone
            if site_language:
                payload["site_language"] = site_language
            if db_prefix:
                payload["db_prefix"] = db_prefix
            if wordpress_blueprint_id:
                payload["wordpress_blueprint_id"] = wordpress_blueprint_id
            if database_server:
                payload["database_server"] = database_server
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications",
            data=payload,
        )

    # ── Update / Toggle / Destroy ────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        php_version: str = "",
        webroot: str = "",
        name: str = "",
    ) -> dict:
        """Update application settings.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            php_version: New PHP version.
            webroot: New web root.
            name: New application name.
        """
        payload: dict[str, Any] = {}
        if php_version:
            payload["php_version"] = php_version
        if webroot:
            payload["webroot"] = webroot
        if name:
            payload["name"] = name
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_toggle(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Enable or disable an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/toggle"
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_application_destroy(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Delete an application. DESTRUCTIVE — requires admin permission.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID to delete.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}"
        )

    # ── Logs ─────────────────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_log_sizes(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get log file sizes for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/log-sizes"
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_logs(
        organization_id: int,
        server_id: int,
        application_id: int,
        log: str = "access.log",
        number_of_tail_lines: int = 100,
    ) -> dict:
        """Fetch tail of an application log file.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            log: Log file name ('access.log', 'error.log', 'error-ssl.log', 'access-ssl.log').
            number_of_tail_lines: Number of lines to fetch.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/logs",
            data={
                "log": log,
                "selectTailLines": True,
                "numberOfTailLines": number_of_tail_lines,
            },
        )

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_advance_logs(
        organization_id: int,
        server_id: int,
        application_id: int,
        log: str = "access.log",
        log_type: str = "fullLogs",
        number_of_tail_lines: int = 100,
        start_line: int = 0,
        end_line: int = 0,
        ip: str = "",
        status: str = "",
        method: str = "",
        time: str = "",
        bytes: int = 0,
        referer: str = "",
        url: str = "",
    ) -> dict:
        """Fetch advanced/filtered application logs.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            log: Log file: 'access.log', 'error.log', 'error-ssl.log', or 'access-ssl.log'.
            log_type: Filter type: 'fullLogs', 'selectTailLines', 'specificLines', or 'findLogs'.
            number_of_tail_lines: Lines for selectTailLines type.
            start_line: Start line for specificLines type.
            end_line: End line for specificLines type.
            ip: Filter by IP (for findLogs type).
            status: Filter by HTTP status code (for findLogs type).
            method: Filter by HTTP method (for findLogs type).
            time: Filter by date/time (for findLogs type).
            bytes: Filter by bytes (for findLogs type).
            referer: Filter by referer (for findLogs type).
            url: Filter by URL (for findLogs type).
        """
        payload: dict[str, Any] = {"log": log, "type": log_type}
        if log_type == "selectTailLines":
            payload["numberOfTailLines"] = number_of_tail_lines
        elif log_type == "specificLines":
            payload["startLine"] = start_line
            payload["endLine"] = end_line
        elif log_type == "findLogs":
            if ip:
                payload["ip"] = ip
            if status:
                payload["status"] = status
            if method:
                payload["method"] = method
            if time:
                payload["time"] = time
            if bytes:
                payload["bytes"] = bytes
            if referer:
                payload["referer"] = referer
            if url:
                payload["url"] = url
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/advance-logs",
            data=payload,
        )

    # ── SFTP Credentials ─────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_sftp_credentials(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get SFTP credentials for an application (or email them).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/sftp"
        )

    # ── Database linking ─────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_add_database(
        organization_id: int,
        server_id: int,
        application_id: int,
        database_id: int,
        database_server_id: int = 0,
    ) -> dict:
        """Link a database to an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            database_id: The database ID to link.
            database_server_id: The database server ID.
        """
        payload: dict = {"database_id": database_id}
        if database_server_id:
            payload["database_server_id"] = database_server_id
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/add-database",
            data=payload,
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_remove_database(
        organization_id: int,
        server_id: int,
        application_id: int,
        database_id: int,
    ) -> dict:
        """Remove a database link from an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            database_id: The database ID to unlink.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/remove-database",
            data={"database_id": database_id},
        )

    # ── Basic Authentication ─────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_basic_auth_get(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Get basic authentication status for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/basic-authentication"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_basic_auth_create(
        organization_id: int,
        server_id: int,
        application_id: int,
        username: str,
        password: str,
    ) -> dict:
        """Enable basic authentication on an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            username: Basic auth username.
            password: Basic auth password.
        """
        return await api_client.post(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/basic-authentication",
            data={"username": username, "password": password},
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_basic_auth_disable(
        organization_id: int,
        server_id: int,
        application_id: int,
        basic_authentication_id: int,
    ) -> dict:
        """Disable basic authentication on an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            basic_authentication_id: The basic authentication entry ID.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/basic-authentication/{basic_authentication_id}"
        )

    # ── Nginx Config (custom) ────────────────────────────────

    # ── Truncate Logs ───────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_truncate_logs(
        organization_id: int,
        server_id: int,
        application_id: int,
        log: str = "access.log",
    ) -> dict:
        """Truncate/erase an application log file.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            log: Log file name ('access.log', 'error.log', 'error-ssl.log', 'access-ssl.log').
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/truncate-logs",
            data={"log": log},
        )

    # ── PHP Settings ────────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_php_settings_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        php_version: str = "",
        max_execution_time: int = 0,
        max_input_time: int = 0,
        max_input_vars: int = 0,
        memory_limit: str = "",
        post_max_size: str = "",
        upload_max_filesize: str = "",
        disabled_functions: str = "",
        open_basedir: str = "",
        auto_prepend_file: str = "",
        php_timezone: str = "",
        pm_type: str = "",
        pm_max_children: int = 0,
        pm_max_requests: int = 0,
        pm_max_spare_servers: int = 0,
        pm_min_spare_servers: int = 0,
        pm_process_idle_timeout: int = 0,
        pm_start_servers: int = 0,
        pm_max_spawn_rate: int = 0,
    ) -> dict:
        """Update PHP settings for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            php_version: PHP version (7.2-8.5).
            max_execution_time: Max execution time in seconds.
            max_input_time: Max input time in seconds.
            max_input_vars: Max input variables.
            memory_limit: Memory limit (e.g. '256M').
            post_max_size: Max POST size (e.g. '128M').
            upload_max_filesize: Max upload file size (e.g. '128M').
            disabled_functions: Comma-separated list of disabled functions.
            open_basedir: open_basedir path.
            auto_prepend_file: Prepend file path.
            php_timezone: PHP timezone.
            pm_type: Process manager type ('ondemand', 'static', 'dynamic').
            pm_max_children: Max children processes.
            pm_max_requests: Max requests (for ondemand/dynamic).
            pm_max_spare_servers: Max spare servers (for dynamic).
            pm_min_spare_servers: Min spare servers (for dynamic).
            pm_process_idle_timeout: Idle timeout (for ondemand).
            pm_start_servers: Start servers (for dynamic).
            pm_max_spawn_rate: Max spawn rate (for dynamic, PHP 8.1+).
        """
        payload: dict[str, Any] = {}
        if php_version:
            payload["php_version"] = php_version
        if max_execution_time:
            payload["max_execution_time"] = max_execution_time
        if max_input_time:
            payload["max_input_time"] = max_input_time
        if max_input_vars:
            payload["max_input_vars"] = max_input_vars
        if memory_limit:
            payload["memory_limit"] = memory_limit
        if post_max_size:
            payload["post_max_size"] = post_max_size
        if upload_max_filesize:
            payload["upload_max_filesize"] = upload_max_filesize
        if disabled_functions:
            payload["disabled_functions"] = disabled_functions
        if open_basedir:
            payload["open_basedir"] = open_basedir
        if auto_prepend_file:
            payload["auto_prepend_file"] = auto_prepend_file
        if php_timezone:
            payload["php_timezone"] = php_timezone
        if pm_type:
            payload["pm_type"] = pm_type
        if pm_max_children:
            payload["pm_max_children"] = pm_max_children
        if pm_max_requests:
            payload["pm_max_requests"] = pm_max_requests
        if pm_max_spare_servers:
            payload["pm_max_spare_servers"] = pm_max_spare_servers
        if pm_min_spare_servers:
            payload["pm_min_spare_servers"] = pm_min_spare_servers
        if pm_process_idle_timeout:
            payload["pm_process_idle_timeout"] = pm_process_idle_timeout
        if pm_start_servers:
            payload["pm_start_servers"] = pm_start_servers
        if pm_max_spawn_rate:
            payload["pm_max_spawn_rate"] = pm_max_spawn_rate
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/php-settings",
            data=payload,
        )

    # ── Tags ────────────────────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_tags_update(
        organization_id: int,
        server_id: int,
        application_id: int,
        tags: list[str] = [],
    ) -> dict:
        """Update tags for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            tags: List of tag strings to assign.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/tags",
            data={"tags": tags},
        )

    @mcp.tool()
    @require_permission("admin")
    async def serveravatar_application_tags_delete(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """Delete all tags from an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.delete(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/tags"
        )

    # ── WordPress Login ─────────────────────────────────────

    @mcp.tool()
    @require_permission("read")
    async def serveravatar_application_wp_admins(
        organization_id: int, server_id: int, application_id: int
    ) -> dict:
        """List WordPress admin users for an application.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/wordpress/admins"
        )

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_wp_magic_link(
        organization_id: int,
        server_id: int,
        application_id: int,
        username: str,
    ) -> dict:
        """Create a magic login link for a WordPress admin user.

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
            username: The WordPress admin username.
        """
        return await api_client.get(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/wordpress/admins/{username}/create-magic-link"
        )

    # ── Proactive Monitoring ────────────────────────────────

    @mcp.tool()
    @require_permission("write")
    async def serveravatar_application_proactive_monitoring(
        organization_id: int,
        server_id: int,
        application_id: int,
    ) -> dict:
        """Toggle proactive monitoring for an application (requires premium subscription).

        Args:
            organization_id: The organization ID.
            server_id: The server ID.
            application_id: The application ID.
        """
        return await api_client.patch(
            f"/organizations/{organization_id}/servers/{server_id}/applications/{application_id}/proactive-monitoring",
        )
