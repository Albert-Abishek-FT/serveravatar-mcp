# ServerAvatar MCP Server

A comprehensive MCP (Model Context Protocol) server wrapping **every** ServerAvatar API endpoint — 200+ tools across 28 categories.

## Features

- **200+ tools** covering all ServerAvatar API endpoints
- **Three-tier permissions** (read / write / admin)
- **Rate limiting** matching ServerAvatar plan limits (150/180/210 rpm)
- **Delete protection** — destructive operations require admin permission
- **Async HTTP client** with retry logic and timeout handling
- **Stdio transport** for Claude Code Desktop / CLI

## Categories (28 modules)

| # | Category | Tools | Description |
|---|----------|-------|-------------|
| 1 | Organization | 8 | CRUD + members |
| 2 | Server Provider | 6 | Cloud providers (AWS, Vultr, DO, etc.) |
| 3 | Git Provider | 4 | GitHub, GitLab, Bitbucket |
| 4 | Storage Provider | 4 | S3, Spaces, Wasabi |
| 5 | Server | 30 | Full server lifecycle, services, PHP, SSH keys |
| 6 | Firewall | 5 | UFW rules |
| 7 | Fail2ban | 10 | Bans, jails, SSH config |
| 8 | Cronjob | 4 | Cron management |
| 9 | Database | 5 | MySQL/MariaDB/PostgreSQL |
| 10 | Database User | 7 | User management + grants |
| 11 | Application User | 5 | System users |
| 12 | Application | 18 | Full app lifecycle, logs, auth, nginx |
| 13 | 8G Firewall | 2 | WAF toggle |
| 14 | WP Blueprint | 5 | WordPress blueprints |
| 15 | WP Toolkit | 30 | Plugins, themes, core, debug, cron, etc. |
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

**Total: ~210+ tools**

## Quick Start

### 1. Install

```bash
cd mcp-serveravatar
pip install -e .
```

### 2. Configure

```bash
cp .env.example .env
# Edit .env with your ServerAvatar API key
```

### 3. Run (stdio mode for Claude)

```bash
mcp-serveravatar
```

### 4. Connect to Claude Code Desktop

Add to your Claude MCP config:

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

## Permission Levels

| Level | Access |
|-------|--------|
| `read` | All GET endpoints (list, show, status, logs) |
| `write` | GET + POST/PATCH (create, update, configure) |
| `admin` | Full access including DELETE operations |

## Blocked Operations (require admin)

All destructive/irreversible operations:
- Server destroy, application destroy, database destroy
- Backup restore, backup delete
- File delete, cronjob delete
- WordPress search & replace
- Site migration, disk cleaner run
- Change root password

## Deployment (Vultr VPS + Caddy)

```bash
# Build and run
docker build -t mcp-serveravatar .
docker run -d --name sa-mcp -p 8000:8000 --env-file .env mcp-serveravatar

# Caddy reverse proxy (auto-TLS)
sudo caddy run --config Caddyfile
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `SERVERAVATAR_API_KEY` | (required) | Your ServerAvatar API key |
| `SERVERAVATAR_DEFAULT_ORG_ID` | — | Default organization ID |
| `SA_PERMISSION_LEVEL` | `write` | Permission tier |
| `SA_RATE_LIMIT` | `150` | Requests per minute |
| `SA_HOST` | `127.0.0.1` | Server bind host (`0.0.0.0` for Docker) |
| `SA_PORT` | `8000` | Server bind port |

## License

MIT
