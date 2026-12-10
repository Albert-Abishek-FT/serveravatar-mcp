# ServerAvatar API Reference (Scraped from docs 2026-12-10)

Base URL: `https://api.serveravatar.com`
Auth: `Authorization: Bearer <API_TOKEN>`

## Organization
- GET /organizations — list orgs
- POST /organizations — create org (name, description)
- GET /organizations/{organization} — show org
- GET /organizations/{organization}/members?query=&page=1 — list members

## Server Provider (note: path is `cloud-server-providers`)
- GET /organizations/{organization}/cloud-server-providers?pagination=1&provider=&search= — list
- GET /organizations/{organization}/cloud-server-providers/{cloudServerProvider}/regions — regions
- GET /organizations/{organization}/cloud-server-providers/{cloudServerProvider}/sizes?region= — sizes/plans

## Git Provider
- GET /organizations/{organization}/git-providers?type=&search= — list
- DELETE /organizations/{organization}/git-providers/{provider_id} — disconnect

## Storage Provider (no docs found — 404 on all pages)

## Server
- GET /organizations/{organization}/servers?pagination=1 — list
- POST /organizations/{organization}/direct-installation/generate-command — create (direct install)
- POST /organizations/{organization}/servers — create (cloud provider)
- GET /organizations/{organization}/servers/{server}/status — install status
- GET /organizations/{organization}/servers/{server} — show
- POST /organizations/{organization}/servers/{server}/settings/general — update general
- POST /organizations/{organization}/servers/{server}/settings/security — update security
- DELETE /organizations/{organization}/servers/{server}?deleteFromProvider=1 — destroy
- GET /organizations/{organization}/servers/{server}/restart — restart (GET!)
- GET /organizations/{organization}/servers/{server}/usage — resource usage
- GET /organizations/{organization}/servers/{server}/summary — summary
- GET /organizations/{organization}/servers/{server}/logs — list log files
- POST /organizations/{organization}/servers/{server}/logs — fetch log content
- GET /organizations/{organization}/servers/{server}/services — list services
- POST /organizations/{organization}/servers/{server}/services — service action (start/stop/restart/reload)
- POST /organizations/{organization}/servers/{server}/services/php-fpm — get PHP-FPM config
- PATCH /organizations/{organization}/servers/{server}/services/php-fpm — update PHP-FPM config
- PATCH /organizations/{organization}/servers/{server}/services/install-php-version — install PHP
- GET /organizations/{organization}/servers/{server}/alert — list alerts
- POST /organizations/{organization}/servers/{server}/alert — update alerts
- GET /organizations/{organization}/servers/{server}/web-page — get default page
- POST /organizations/{organization}/servers/{server}/web-page — update default page
- GET /organizations/{organization}/servers/{server}/web-page?disabled=true — get disabled page
- POST /organizations/{organization}/servers/{server}/web-page?disabled=true — update disabled page
- PATCH /organizations/{organization}/servers/{server}/restart-server — restart schedule
- PATCH /organizations/{organization}/servers/{server}/change-root-password — change root DB password
- PATCH /organizations/{organization}/servers/{server}/tags — update tags
- DELETE /organizations/{organization}/servers/{server}/tags — delete tags

## Firewall
- GET /organizations/{organization}/servers/{server}/firewall — toggle firewall (GET!)
- POST /organizations/{organization}/servers/{server}/firewall-rules — create rule
- DELETE /organizations/{organization}/servers/{server}/firewall-rules/{firewall} — delete rule

## Fail2ban
- PATCH /organizations/{organization}/servers/{server}/fail2ban — SSH enable/disable
- POST .../fail2ban/{fail2ban}/ban-ip — ban IP
- POST .../fail2ban/{fail2ban}/unban-ip — unban IP
- GET .../fail2ban/{fail2ban}/{type}/ips — list IPs (type: ban or ignore)
- POST .../fail2ban/{fail2ban}/ignore-ip — add ignored IP
- POST .../fail2ban/{fail2ban}/remove-ignore-ip — remove ignored IP
- POST .../applications/{application}/fail2ban/ — create/update custom jail

## Cronjob
- GET /organizations/{organization}/servers/{server}/cronjobs?pagination=1 — list
- POST .../cronjobs — create
- PATCH .../cronjobs/{cronjob} — update
- DELETE .../cronjobs/{cronjob} — delete

## Database
- GET .../servers/{server}/databases?pagination=1&search= — list (server)
- GET /organizations/{organization}/databases?pagination=1&search= — list (org)
- POST .../servers/{server}/databases — create
- POST .../servers/{server}/phpmyadmin/login — phpMyAdmin login
- DELETE .../servers/{server}/databases/{database} — destroy

## Database User
- GET .../databases/{database}/database-users?pagination=1 — list
- POST .../databases/{database}/database-users — create
- POST .../databases/{database}/database-users/delete — destroy (POST with ids array!)

## Application User (API path: system-users)
- GET .../servers/{server}/system-users?pagination=1 — list
- POST .../servers/{server}/system-users — create
- GET .../servers/{server}/system-users/{system_user} — show
- PATCH .../servers/{server}/system-users/{system_user} — update
- POST .../servers/{server}/system-users/delete — destroy (POST with ids array!)
- GET .../servers/{server}/system-users/{system_user}/ssh-key-remove — remove SSH key

## Application
- GET .../servers/{server}/applications — list (server)
- GET /organizations/{organization}/applications — list (org)
- POST .../servers/{server}/applications — create
- GET .../servers/{server}/applications/{application} — show
- DELETE .../servers/{server}/applications/{application} — destroy
- GET .../applications/{application}/toggle — toggle enable/disable (GET!)
- POST .../applications/{application}/add-database — add database
- POST .../applications/{application}/remove-database — remove database
- GET .../applications/{application}/wordpress/admins — list WP admins
- GET .../applications/{application}/wordpress/admins/{username}/create-magic-link — WP magic login
- GET .../applications/{application}/log-sizes — log file sizes
- PATCH .../applications/{application}/logs — fetch log tail
- PATCH .../applications/{application}/truncate-logs — truncate log
- PATCH .../applications/{application}/advance-logs — advanced log fetch
- PATCH .../applications/{application}/php-settings — update PHP settings
- GET .../applications/{application}/sftp — email SFTP credentials (GET!)
- GET .../applications/{application}/basic-authentication — get basic auth
- POST .../applications/{application}/basic-authentication — create basic auth
- PATCH .../applications/{application}/basic-authentication/{id} — disable basic auth
- PATCH .../applications/{application}/tags — update tags
- DELETE .../applications/{application}/tags — delete tags

## 8G Firewall
- POST .../applications/{application}/firewall/8g/toggle — toggle (body: enabled boolean)

## WordPress Blueprint (account-level, not under org/server)
- GET /wordpress-blueprints?per_page= — list (account)
- GET /organizations/{organization}/wordpress-blueprints — list (org)
- GET /wordpress-blueprints/themes?search=&page=&per_page=&browse= — browse themes
- GET /wordpress-blueprints/plugins?search=&page=&per_page=&browse= — browse plugins
- POST /wordpress-blueprints — create
- POST /wordpress-blueprints/custom-theme-plugin/upload — upload custom ZIP
- GET /wordpress-blueprints/{wordpressBlueprint} — show
- DELETE /wordpress-blueprints/{wordpressBlueprint} — delete

## WordPress Toolkit (under .../applications/{application}/wordpress-toolkit)
- GET .../wordpress-toolkit/plugins/list — list plugins
- POST .../wordpress-toolkit/plugins/install — install plugin
- PATCH .../wordpress-toolkit/plugins/update — update plugin
- PATCH .../wordpress-toolkit/plugins/update-all — update all plugins
- PATCH .../wordpress-toolkit/plugins/toggle — activate/deactivate plugin
- DELETE .../wordpress-toolkit/plugins/uninstall — delete plugin
- GET .../wordpress-toolkit/themes/list — list themes
- POST .../wordpress-toolkit/themes/install — install theme
- PATCH .../wordpress-toolkit/themes/update — update theme
- PATCH .../wordpress-toolkit/themes/update-all — update all themes
- PATCH .../wordpress-toolkit/themes/activate — activate theme
- DELETE .../wordpress-toolkit/themes/uninstall — delete theme
- PATCH .../wordpress-toolkit/core-update — update WP core
- PATCH .../wordpress-toolkit/database/update — update WP database

## Application Domain
- GET .../application-domains — list
- POST .../application-domains — add domain
- DELETE .../application-domains/{application_domain} — remove
- PATCH .../application-domains/{application_domain} — change primary
- GET .../application-domains/{application_domain}/edit — toggle temp domain

## Git Deployment (all doc pages 404 — cannot verify)

## Node
- GET .../applications/{application}/node-deployment — show config
- PATCH .../node-deployment/nginx-conf — update nginx
- PATCH .../node-deployment/environment-variable — update env vars
- PATCH .../node-deployment/command — update deploy commands
- PATCH .../node-deployment/ssr-port — update SSR port

## Cloudflare (all doc pages 404 — cannot verify)

## SSL
- POST .../applications/{application}/ssl — install SSL
- DELETE .../applications/{application}/ssl — remove SSL

## Backup
- GET /organizations/{organization}/backups — list
- POST .../servers/{server}/backups — create
- GET .../backups/{backupId}/{type}/download — download (type: filesystem/database)
- GET .../backups/{backupId}/restore — restore same server
- POST .../backups/{backup}/restore-to-another-server — restore to another
- GET /organizations/{organization}/cloud-storage-providers?pagination=1 — list storage providers

## File Manager (under .../applications/{application}/file-managers)
- GET .../file-managers?path= — list files
- PATCH .../file-managers/file/create — create file/folder
- PATCH .../file-managers/file — update file content
- DELETE .../file-managers/file/delete — delete files
- PATCH .../file-managers/file/rename — rename

## Site Migration
- GET .../servers/{server}/site-migrations — list
- POST .../servers/{server}/site-migrations — create (site_type: "migration")

## Site Clone
- GET .../applications/{application}/site-clone — list/status
- POST .../servers/{server}/site-migrations — create (site_type: "clone", reuses migration URL!)

## Staging (all doc pages 404 — cannot verify)

## Disk Cleaner
- GET .../servers/{server}/disk-cleaner — status/config

## Supervisor
- GET .../applications/{application}/supervisors — list
- POST .../supervisors — create
- GET .../supervisors/{supervisor} — show
- POST/PATCH .../supervisors/{supervisor} — update
- (destroy, start, stop, restart, logs — doc pages 404)

## Whitelabel (API path: hosting-user)
- GET .../servers/{server}/hosting-user — show
- PATCH .../servers/{server}/hosting-user/{hosting_user} — update

## Utility endpoints (from application create page)
- GET /wp/languages — list WordPress languages
- GET /timezone — list timezones
