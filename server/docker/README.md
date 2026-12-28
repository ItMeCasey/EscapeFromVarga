# Escape from Varga — Docker Server Template

Ready-to-run Docker Compose setup for hosting a dedicated **Escape from Varga** server (Minecraft `26.3`, NeoForge `26.3.0.119`, Java `25`).

## Quick Start

1. Copy `.env.example` to `.env` and set `EULA=true` (and adjust RAM/ports if needed):
   ```bash
   cp .env.example .env
   ```
2. Download the **Server Pack** (`EscapeFromVarga-2026.12.1-server.zip`, CurseForge file `10677474`):
   <https://www.curseforge.com/minecraft/modpacks/escape-from-varga/files/10677474>
3. Extract the server pack into `./data/`:
   ```bash
   mkdir -p data
   unzip EscapeFromVarga-2026.12.1-server.zip -d data
   ```
4. Build and start the server:
   ```bash
   docker compose up -d --build
   docker compose logs -f
   ```

## Console & Configuration

- Attach to the live console: `docker compose attach varga` *(detach with `Ctrl+P`, `Ctrl+Q`)*
- Directory & visibility config: edit `./data/config/varga-server-host.json`
- Server commands:
  - `/vargaserver status`
  - `/vargaserver public "Server Name"`
  - `/vargaserver private <password>`
  - `/vargaserver list on | off`

## Ports

- `TCP 25565` — Minecraft game traffic (`GAME_PORT`)
- `UDP 24454` — Simple Voice Chat proximity audio (`VOICE_PORT`)

> Simple Voice Chat will refuse to start if its UDP port is already bound. When running multiple servers on one host, give each folder its own `.env` with unique `CONTAINER_NAME`, `GAME_PORT`, and `VOICE_PORT`, and match `port=` inside `./data/config/voicechat/voicechat-server.properties`.

Full hosting guide: <https://itmecasey.com/efv/host>
