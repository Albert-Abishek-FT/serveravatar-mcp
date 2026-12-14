# ServerAvatar MCP Server

A comprehensive MCP (Model Context Protocol) server wrapping **every** ServerAvatar API endpoint — 210+ tools across 28 categories. Supports both **stdio** (local) and **Streamable HTTP** (remote) transports.

---
[![M8ven Score](https://m8ven.ai/badge/mcp/albert-abishek-ft-serveravatar-mcp-48kj39?v=d77c35f2b98fd30b488e0a043d085a0d)](https://m8ven.ai/mcp/albert-abishek-ft-serveravatar-mcp-48kj39?s=readme)

## Table of contents

- [Features](#features)
- [Tool categories](#tool-categories)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Setup guide](#setup-guide)
  - [Option A: Local (stdio) for Claude Code](#option-a-local-stdio-for-claude-code)
  - [Option B: Remote (Streamable HTTP) for Claude.ai and other clients](#option-b-remote-streamable-http-for-claudeai-and-other-clients)
- [Connect to AI clients](#connect-to-ai-clients)
  - [Claude.ai (connector)](#claudeai-connector)
  - [Claude Code Desktop / CLI](#claude-code-desktop--cli)
  - [Other MCP clients](#other-mcp-clients)
- [Environment variables](#environment-variables)
- [Permission levels](#permission-levels)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Features

- **210+ tools** covering all ServerAvatar API endpoints
- **Two transports** — stdio (local) and Streamable HTTP (remote)
- **Bearer token authentication** for remote access
- **Three-tier permissions** (read / write / admin)
- **Rate limiting** matching ServerAvatar plan limits (150/180/210 rpm)
- **Delete protection** — destructive operations blocked unless admin
- **Async HTTP client** with retry logic and timeout handling
- **Docker + Caddy deployment** with auto-TLS
- **MCP SDK v2** with Streamable HTTP (current MCP standard)

---

## Tool categories

| # | Category | Tools | Description |
|---|----------|-------|-------------|
| 1 | Organization | 8 | CRUD + members |
| 2 | Server Provider | 6 | Cloud providers (AWS, Vultr, DO, etc.) |
| 3 | Git Provider | 4 | GitHub, GitLab, Bitbucket |
| 4 | Storage Provider | 4 | S3, Spaces, Wasabi |
| 5 | Server | 30 | Full server lifecycle, services, PHP, SSH |
| 6 | Firewall | 5 | UFW rules |
| 7 | Fail2ban | 10 | Bans, jails, SSH config |
| 8 | Cronjob | 4 | Cron management |
| 9 | Database | 5 | MySQL/MariaDB/PostgreSQL |
| 10 | Database User | 7 | User management + grants |
| 11 | Application User | 5 | System users |
| 12 | Application | 18 | Full app lifecycle, logs, auth |
| 13 | 8G Firewall | 2 | WAF toggle |
| 14 | WP Blueprint | 5 | WordPress blueprints |
| 15 | WP Toolkit | 30 | Plugins, themes, core, debug, cron |
| 16 | App Domain | 5 | Domain management, DNS check |
| 17 | Git Deploy | 13 | Deployment scripts, auto-pull, branches |
| 18 | Node | 10 | Node.js apps: env vars, SSR, nginx |
| 19 | Cloudflare | 12 | DNS, TLS, edge certs |
| 20 | SSL | 3 | Let's Encrypt + custom SSL |
| 21 | Backup | 10 | Create, schedule, restore, archive |
| 22 | File Manager | 8 | CRUD files, permissions, rename |
| 23 | Site Migration | 3 | Server-to-server migration |
| 24 | Site Clone | 2 | Duplicate applications |
| 25 | Staging | 4 | Staging environments |
| 26 | Disk Cleaner | 3 | Cleanup + auto-clean |
| 27 | Supervisor | 9 | Process management |
| 28 | Whitelabel | 2 | Custom branding |
| — | Utility | 2 | Health check, list permissions |

---

## Architecture

```
┌──────────────────┐       ┌──────────────────┐       ┌──────────────────┐
│   AI Client      │       │  MCP Server      │       │  ServerAvatar    │
│  (Claude.ai,     │──────▶│  (this project)  │──────▶│  API             │
│   Claude Code,   │ MCP   │                  │ HTTPS │  api.server      │
│   other clients) │◀──────│  Streamable HTTP  │◀──────│  avatar.com      │
└──────────────────┘       │  or stdio        │       └──────────────────┘
                           └──────────────────┘
                                   │
                           ┌───────┴───────┐
                           │  Caddy        │
                           │  (reverse     │
                           │   proxy +     │
                           │   auto TLS)   │
                           └───────────────┘
```

**Transports:**
- **stdio** — for local use with Claude Code Desktop/CLI. The AI client spawns the server as a subprocess.
- **Streamable HTTP** — for remote use with Claude.ai connectors and other MCP clients. The server runs on a VPS behind a reverse proxy with HTTPS.

---

## Prerequisites

- **Python 3.11+**
- **ServerAvatar account** with an API key (Account Settings > API)
- For remote deployment: a **VPS** (Ubuntu 22.04/24.04) and a **domain name**
- **Docker** and **Docker Compose** (for remote deployment)

---

## Setup guide

### Option A: Local (stdio) for Claude Code

Use this when running Claude Code Desktop app or CLI on your machine.

#### Step 1: Clone and install

```bash
git clone https://github.com/Albert-Abishek-FT/serveravatar-mcp.git
cd serveravatar-mcp
pip install -e .
```

#### Step 2: Configure

```bash
cp .env.example .env
```

Edit `.env`:

```env
SERVERAVATAR_API_KEY=your_api_key_here
SA_PERMISSION_LEVEL=write
```

#### Step 3: Test

```bash
mcp-serveravatar
```

The server starts in stdio mode and waits for MCP messages on stdin.

#### Step 4: Add to Claude Code

Add to your Claude MCP settings (`~/.claude.json` on macOS/Linux, `%USERPROFILE%\.claude.json` on Windows):

```json
{
  "mcpServers": {
    "serveravatar": {
      "command": "mcp-serveravatar",
      "env": {
        "SERVERAVATAR_API_KEY": "your_api_key_here",
        "SA_PERMISSION_LEVEL": "write",
        "SA_RATE_LIMIT": "150"
      }
    }
  }
}
```

---

### Option B: Remote (Streamable HTTP) for Claude.ai and other clients

Use this to connect from Claude.ai connectors, ChatGPT custom actions, or any remote MCP client.

#### Step 1: Provision a VPS

Any VPS with Ubuntu 22.04/24.04. Minimum: 1 vCPU, 1 GB RAM. Open ports 22, 80, 443.

#### Step 2: Point your domain

Create an A record pointing your domain to the VPS IP:

```
mcp.yourdomain.com  →  A  →  YOUR_VPS_IP
```

#### Step 3: Install Docker and Caddy

```bash
# Docker
curl -fsSL https://get.docker.com | sh

# Docker Compose plugin
sudo apt install docker-compose-plugin

# Caddy
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
sudo apt update && sudo apt install caddy
```

#### Step 4: Clone the repo

```bash
git clone https://github.com/Albert-Abishek-FT/serveravatar-mcp.git
cd serveravatar-mcp
```

#### Step 5: Configure environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
# Your ServerAvatar API key (required)
SERVERAVATAR_API_KEY=your_api_key_here

# Default organization ID (find it via ServerAvatar dashboard)
SERVERAVATAR_DEFAULT_ORG_ID=12345

# Permission level
SA_PERMISSION_LEVEL=write

# Rate limit (Professional=150, Master=180, Business=210)
SA_RATE_LIMIT=150

# Generate a secure auth token (required for HTTP transport)
# Run: python3 -c "import secrets; print(secrets.token_urlsafe(32))"
SA_AUTH_TOKEN=your_generated_token_here

# Bind to 0.0.0.0 inside Docker
SA_HOST=0.0.0.0
SA_PORT=8000
```

#### Step 6: Update transport security (important)

Edit `src/mcp_serveravatar/server.py` and update the `allowed_hosts` and `allowed_origins` in the `main_http()` function to match your domain:

```python
transport_security = TransportSecuritySettings(
    allowed_hosts=[
        "mcp.yourdomain.com",
        "mcp.yourdomain.com:443",
        "localhost",
        "localhost:8000",
        "127.0.0.1:8000",
    ],
    allowed_origins=[
        "https://claude.ai",
        "https://app.claude.ai",
        "https://mcp.yourdomain.com",
    ],
)
```

#### Step 7: Configure Caddy

Create `/etc/caddy/Caddyfile`:

```
mcp.yourdomain.com {
    reverse_proxy localhost:8000
}
```

Reload Caddy:

```bash
sudo systemctl reload caddy
```

Caddy automatically provisions a TLS certificate via Let's Encrypt.

#### Step 8: Build and start

```bash
docker compose up -d --build
```

#### Step 9: Verify

```bash
# Check container is running
docker compose logs --tail=20

# Test the endpoint (replace with your domain and token)
curl -v -X POST https://mcp.yourdomain.com/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_generated_token_here" \
  -H "MCP-Protocol-Version: 2025-03-26" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"test","version":"1.0"}}}'
```

Expected: HTTP 200 with a JSON response containing `serverInfo`, `capabilities`, and `protocolVersion`.

---

## Connect to AI clients

### Claude.ai (connector)

1. Go to [claude.ai](https://claude.ai)
2. Click the **+** menu in the message composer
3. Select **Connectors** > **Add connector**
4. Fill in:
   - **Name:** ServerAvatar MCP
   - **URL:** `https://mcp.yourdomain.com/mcp`
   - **Authentication:** API Key
   - **Header name:** `Authorization`
   - **Header value:** `Bearer your_generated_token_here`
5. Click **Save**
6. Start a new conversation — the ServerAvatar tools will be available

### Claude Code Desktop / CLI

For **remote** connection (Streamable HTTP), add to your Claude MCP settings:

```json
{
  "mcpServers": {
    "serveravatar-mcp": {
      "type": "streamableHttp",
      "url": "https://mcp.yourdomain.com/mcp",
      "headers": {
        "Authorization": "Bearer your_generated_token_here"
      }
    }
  }
}
```

For **local** connection (stdio), see [Option A](#option-a-local-stdio-for-claude-code) above.

### Other MCP clients

Any MCP-compatible client can connect using the Streamable HTTP transport:

- **Endpoint:** `https://mcp.yourdomain.com/mcp`
- **Method:** POST
- **Protocol version:** `2025-03-26`
- **Authentication:** `Authorization: Bearer <token>`
- **Required headers:**
  - `Content-Type: application/json`
  - `MCP-Protocol-Version: 2025-03-26`
  - `Accept: application/json, text/event-stream`

**MCP message format** (JSON-RPC 2.0):

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-03-26",
    "capabilities": {},
    "clientInfo": {
      "name": "your-client",
      "version": "1.0"
    }
  }
}
```

After `initialize`, call `tools/list` to see all available tools, then `tools/call` to invoke them.

---

## Environment variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SERVERAVATAR_API_KEY` | Yes | — | Your ServerAvatar API key |
| `SERVERAVATAR_DEFAULT_ORG_ID` | No | — | Default organization ID |
| `SA_PERMISSION_LEVEL` | No | `write` | Permission tier: `read`, `write`, or `admin` |
| `SA_RATE_LIMIT` | No | `150` | Requests per minute (match your plan) |
| `SA_AUTH_TOKEN` | For HTTP | — | Bearer token for HTTP transport auth |
| `SA_HOST` | No | `127.0.0.1` | Bind host (`0.0.0.0` for Docker) |
| `SA_PORT` | No | `8000` | Bind port |
| `SA_LOG_LEVEL` | No | `warning` | Log level: `debug`, `info`, `warning`, `error` |

---

## Permission levels

| Level | Access | Use case |
|-------|--------|----------|
| `read` | All GET endpoints (list, show, status, logs) | Monitoring, auditing |
| `write` | GET + POST/PATCH (create, update, configure) | Day-to-day management |
| `admin` | Full access including DELETE operations | Full control |

### Blocked operations (require admin)

All destructive/irreversible operations are blocked at `read` and `write` levels:

- Server destroy, application destroy, database destroy
- Database user destroy, application user destroy
- Backup restore, backup delete
- File delete, cronjob delete, firewall rule delete
- Domain remove, SSL remove
- WordPress plugin/theme delete, search & replace
- Supervisor destroy, site migration
- Disk cleaner run, change root password
- Organization delete

---

## Security

### Authentication

Remote access requires a Bearer token (`SA_AUTH_TOKEN`). Generate a secure one:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

Every HTTP request must include:
```
Authorization: Bearer <your_token>
```

Unauthorized requests receive HTTP 401.

### Transport security

The server validates `Host` and `Origin` headers to prevent DNS rebinding attacks. Only hosts and origins listed in the `TransportSecuritySettings` are accepted. Update these in `server.py` to match your deployment domain.

### Docker security

The Docker container runs with:
- **Non-root user** (`mcp`)
- **Read-only filesystem** (`read_only: true`)
- **No new privileges** (`no-new-privileges:true`)
- **tmpfs for /tmp** (no persistent writable storage)
- **Localhost-only port binding** (`127.0.0.1:8000:8000`)

### Caddy TLS

Caddy automatically provisions and renews TLS certificates from Let's Encrypt. All traffic between clients and the server is encrypted.

---

## Troubleshooting

### "SSE error: Non-200 status code (404)"

This means the client is trying the deprecated SSE transport. This server uses **Streamable HTTP** (the current MCP standard). Make sure:
- The URL ends with `/mcp` (not `/sse`)
- The transport type is `streamableHttp` (not `sse`)

### HTTP 401 Unauthorized

- Check that the `Authorization` header is `Bearer <token>` (with the `Bearer ` prefix)
- Verify the token matches the `SA_AUTH_TOKEN` in your `.env`

### HTTP 403 / Host validation error

- Ensure your domain is listed in `allowed_hosts` in `server.py`
- Include both `yourdomain.com` and `yourdomain.com:443` variants

### Container won't start / port conflict

```bash
# Check what's using port 8000
ss -tlnp | grep 8000

# Stop conflicting service
sudo systemctl stop <service-name>

# Restart
docker compose down && docker compose up -d
```

### Tools not showing in Claude.ai

- Connectors load when a **new conversation** starts
- Check connector status in the **+** menu > **Connectors**
- Verify the endpoint returns a valid MCP response with the curl test above

---

## Development

### Project structure

```
serveravatar-mcp/
├── src/mcp_serveravatar/
│   ├── server.py          # MCP server (stdio + HTTP entry points)
│   ├── config.py          # Settings (pydantic-settings)
│   ├── client.py          # Async HTTP client for ServerAvatar API
│   ├── permissions.py     # Permission levels and blocked operations
│   └── tools/             # 28 tool modules (one per API category)
│       ├── organization.py
│       ├── server.py
│       ├── application.py
│       ├── ... (26 more)
│       └── __init__.py
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env.example
└── README.md
```

### Adding a new tool module

1. Create `src/mcp_serveravatar/tools/your_module.py`
2. Implement a `register(mcp: MCPServer)` function
3. Add the import and module to `ALL_MODULES` in `server.py`

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `mcp[server]` | >=2.0.0 | MCP SDK v2 (Streamable HTTP) |
| `httpx` | >=0.27.0 | Async HTTP client |
| `uvicorn` | >=0.30.0 | ASGI server |
| `starlette` | >=0.37.0 | ASGI framework |
| `pydantic` | >=2.0.0 | Data validation |
| `pydantic-settings` | >=2.0.0 | Environment config |
| `python-dotenv` | >=1.0.0 | .env file loading |

---

## License

MIT
