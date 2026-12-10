from __future__ import annotations

import os
import sys
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    serveravatar_api_key: str = ""
    serveravatar_base_url: str = "https://api.serveravatar.com"
    serveravatar_default_org_id: str = ""

    sa_permission_level: str = "write"  # read | write | admin
    sa_rate_limit: int = 150  # requests per minute

    sa_host: str = "127.0.0.1"
    sa_port: int = 8000

    sa_oauth_client_id: str = ""
    sa_oauth_client_secret: str = ""
    sa_oauth_redirect_uri: str = ""

    sa_auth_token: str = ""  # Required for SSE — clients must send Bearer <token>

    sa_log_level: str = "warning"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    def validate_api_key(self) -> None:
        if not self.serveravatar_api_key:
            print(
                "ERROR: SERVERAVATAR_API_KEY is not set. "
                "Copy .env.example to .env and add your API key.",
                file=sys.stderr,
            )
            sys.exit(1)


settings = Settings()
