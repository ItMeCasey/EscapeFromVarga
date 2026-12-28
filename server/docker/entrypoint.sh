#!/usr/bin/env bash
set -euo pipefail

cd "${SERVER_DIR:-/data}"

# Link NeoForge libraries from the image if not already present in /data
if [ ! -e "libraries" ]; then
  ln -s /opt/neoforge/libraries libraries
fi

# Verify EULA acceptance
if [ "${EULA,,}" = "true" ]; then
  echo "eula=true" > eula.txt
elif [ ! -f eula.txt ] || ! grep -qi "^eula=true" eula.txt; then
  echo "ERROR: You must accept the Minecraft EULA before starting the server."
  echo "Set EULA=true in .env (or write eula=true to ./data/eula.txt)."
  exit 1
fi

# Ensure server pack has been extracted into ./data
if [ ! -d "mods" ] || [ -z "$(ls -A mods 2>/dev/null || true)" ]; then
  echo "ERROR: ./data/mods/ is empty."
  echo "Download EscapeFromVarga-2026.12.1-server.zip from CurseForge (file 10677474)"
  echo "and extract it into ./data/ before starting this container."
  exit 1
fi

# Default server.properties if missing
if [ ! -f server.properties ]; then
  cat > server.properties <<'EOF'
level-type=ot\:raid
gamemode=adventure
difficulty=normal
pvp=true
spawn-protection=0
motd=Escape from Varga
EOF
fi

ARGS_FILE="libraries/net/neoforged/neoforge/${NEOFORGE_VERSION}/unix_args.txt"
if [ ! -f "${ARGS_FILE}" ]; then
  echo "ERROR: NeoForge args file not found at ${ARGS_FILE}"
  exit 1
fi

exec java -Xms"${MEMORY_MIN:-4G}" -Xmx"${MEMORY_MAX:-8G}" "@${ARGS_FILE}" nogui
