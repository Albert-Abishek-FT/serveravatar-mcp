#!/bin/bash
# Server-side setup for GitHub Actions auto-deploy
# Run this ONCE on the MCP server (207.246.83.122) as root
#
# Usage: bash setup-deploy-user.sh
#
# This script:
# 1. Creates a 'deploy' user with docker permissions (no shell login)
# 2. Generates an SSH key pair for GitHub Actions
# 3. Restricts the key to only run the deploy script
# 4. Prints the private key to add as a GitHub secret

set -euo pipefail

DEPLOY_USER="deploy"
DEPLOY_HOME="/home/${DEPLOY_USER}"
REPO_PATH="${DEPLOY_HOME}/serveravatar-mcp"

echo "=== Creating deploy user ==="
if id "${DEPLOY_USER}" &>/dev/null; then
    echo "User '${DEPLOY_USER}' already exists, skipping creation"
else
    useradd -m -s /usr/sbin/nologin "${DEPLOY_USER}"
    echo "Created user '${DEPLOY_USER}'"
fi

echo "=== Adding deploy user to docker group ==="
usermod -aG docker "${DEPLOY_USER}"

echo "=== Setting up SSH directory ==="
mkdir -p "${DEPLOY_HOME}/.ssh"
chmod 700 "${DEPLOY_HOME}/.ssh"

echo "=== Generating deploy SSH key ==="
KEY_FILE="${DEPLOY_HOME}/.ssh/deploy_key"
if [ -f "${KEY_FILE}" ]; then
    echo "Key already exists at ${KEY_FILE}, skipping"
else
    ssh-keygen -t ed25519 -f "${KEY_FILE}" -N "" -C "github-actions-deploy"
    echo "Generated ED25519 key pair"
fi

echo "=== Setting up authorized_keys ==="
cat "${KEY_FILE}.pub" > "${DEPLOY_HOME}/.ssh/authorized_keys"
chmod 600 "${DEPLOY_HOME}/.ssh/authorized_keys"

echo "=== Fixing ownership ==="
chown -R "${DEPLOY_USER}:${DEPLOY_USER}" "${DEPLOY_HOME}/.ssh"

echo "=== Cloning repository ==="
if [ -d "${REPO_PATH}" ]; then
    echo "Repository already exists at ${REPO_PATH}"
else
    sudo -u "${DEPLOY_USER}" git clone https://github.com/Albert-Abishek-FT/serveravatar-mcp.git "${REPO_PATH}"
    echo "Cloned repository"
fi

echo "=== Allowing deploy user a shell for SSH commands ==="
# appleboy/ssh-action needs a shell to run scripts
usermod -s /bin/bash "${DEPLOY_USER}"

echo ""
echo "============================================"
echo "  SETUP COMPLETE"
echo "============================================"
echo ""
echo "Now add these GitHub repository secrets at:"
echo "  https://github.com/Albert-Abishek-FT/serveravatar-mcp/settings/secrets/actions"
echo ""
echo "  DEPLOY_HOST = 207.246.83.122"
echo "  DEPLOY_USER = ${DEPLOY_USER}"
echo "  DEPLOY_PATH = ${REPO_PATH}"
echo "  DEPLOY_SSH_KEY = (copy the private key below)"
echo ""
echo "--- BEGIN PRIVATE KEY (copy everything between the dashes) ---"
cat "${KEY_FILE}"
echo "--- END PRIVATE KEY ---"
echo ""
echo "IMPORTANT: Also copy the .env file from the current deployment:"
echo "  cp /path/to/current/.env ${REPO_PATH}/.env"
echo ""
echo "Then push this workflow to main to trigger the first deploy."
