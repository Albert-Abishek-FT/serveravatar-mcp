from __future__ import annotations

from functools import wraps
from typing import Any, Callable

from .config import settings

LEVELS = {"read": 0, "write": 1, "admin": 2}


def has_permission(current: str, required: str) -> bool:
    return LEVELS.get(current, 0) >= LEVELS.get(required, 2)


def require_permission(level: str):
    """Decorator that enforces a permission level on an async tool function."""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            current = settings.sa_permission_level
            if not has_permission(current, level):
                return {
                    "error": f"Permission denied. Operation requires '{level}' but current level is '{current}'.",
                    "hint": "Set SA_PERMISSION_LEVEL environment variable to elevate permissions.",
                }
            return await func(*args, **kwargs)

        wrapper._permission_level = level  # type: ignore[attr-defined]
        return wrapper

    return decorator


BLOCKED_OPERATIONS = [
    "serveravatar_server_destroy",
    "serveravatar_application_destroy",
    "serveravatar_database_destroy",
    "serveravatar_database_user_destroy",
    "serveravatar_firewall_destroy_rule",
    "serveravatar_backup_delete",
    "serveravatar_backup_restore",
    "serveravatar_file_manager_delete",
    "serveravatar_cronjob_destroy",
    "serveravatar_application_user_destroy",
    "serveravatar_app_domain_remove",
    "serveravatar_node_env_delete",
    "serveravatar_cloudflare_dns_delete",
    "serveravatar_ssl_remove",
    "serveravatar_wp_blueprint_delete",
    "serveravatar_wp_toolkit_delete_plugin",
    "serveravatar_wp_toolkit_delete_theme",
    "serveravatar_wp_toolkit_search_replace",
    "serveravatar_supervisor_destroy",
    "serveravatar_site_migration_create",
    "serveravatar_server_change_root_password",
    "serveravatar_disk_cleaner_run",
    "serveravatar_organization_delete",
]
