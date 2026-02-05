#!/usr/bin/env zsh
set -euo pipefail

# ----------------------------------
# Config
# ----------------------------------
WORKSPACE_HOST="$(pwd)"

echo "📁 Workspace: $WORKSPACE_HOST"

# ----------------------------------
# Sanity checks
# ----------------------------------
command -v node >/dev/null 2>&1 || {
  echo "❌ Node.js not found"
  exit 1
}

command -v npm >/dev/null 2>&1 || {
  echo "❌ npm not found"
  exit 1
}

echo "✅ Node $(node -v) detected"

# ----------------------------------
# Install MCP server if missing
# ----------------------------------
if ! command -v mcp-server-filesystem >/dev/null 2>&1; then
  echo "📦 Installing Filesystem MCP server"
  npm install -g @modelcontextprotocol/server-filesystem
else
  echo "ℹ️ Filesystem MCP already installed"
fi

# ----------------------------------
# Start MCP (stdio)
# ----------------------------------
echo ""
echo "🚀 Starting Filesystem MCP (stdio mode)"
echo "📂 Allowed root:"
echo "   - $WORKSPACE_HOST"
echo ""
echo "⚠️ Keep this terminal open while your AI connects"
echo ""

mcp-server-filesystem "$WORKSPACE_HOST"
