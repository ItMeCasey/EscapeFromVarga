# Escape from Varga: the instance

NeoForge 26.3.0.101, Minecraft 26.3. Nothing here has been launched in a game yet. Written 2026-12-25.

## Mods
Pins are in `mods.json`.

| Mod | Version | Side | Source |
|---|---|---|---|
| Operator's Armory, Exchange, Theater, Infirmary | 2026.12.1 | both | local builds (unreleased) |
| Barely Core | 2026.12.32 | both | CurseForge |
| Arc Effects | 2026.12.6 | both | CurseForge (Armory needs 2026.12.5 or newer) |
| BEI | 2026.12.9 | both | CurseForge |
| SMWTI | 2026.11.7 (newest 26.3 file on CurseForge) | both | CurseForge |
| ModJS | 2026.12.19 | both | CurseForge |
| Barely Heard | 2026.12.3, reverb and muffling on, ambient sounds off | both | CurseForge |
| Sodium | 0.9.4 | client | CurseForge |
| Lithium | 0.26.6 | both | CurseForge |
| Iris | 1.12.3, shaders off | client | CurseForge |
| Simple Voice Chat | 2.6.28, a beta file (26.3 has no release) | both | CurseForge |
| Not Enough Animations | 1.12.8 | client | CurseForge |

Not included: Barely Questing (tasks are Exchange's); Barely Sorts (Casey, 2026-12-25); FerriteCore (no 26.3 file); Entity Culling (would hide players whose laser is in sight, which Armory draws on purpose); ImmediatelyFast (not asked for, not checked).

## Performance
Sodium and Lithium (Casey, 2026-12-25). Anvil is Forge only, so it is not used.

## Conflicts to test (read from mixins, not seen in game)
| With | Our code | Risk |
|---|---|---|
| Sodium | Arc Effects `CloudRendererMixin` | Sodium also changes cloud drawing: storm clouds may draw twice, not at all, or fail at start |
| Sodium | Armory `LevelExtractorMixin` (laser of a hidden player) | the beam may vanish when its holder is out of sight |
| Iris with a shader pack | Armory lasers, Arc Effects own render types and cloud shader | shader packs do not know them: missing or wrong |
| Iris with a shader pack | Arc Effects `LightmapMixin`, `CloudOrderMixin` | storm darkness lost; effects behind clouds |
| Not Enough Animations | Armory's first-person gun and hands | swing and use animations may move a gun; drop the mod if so |
| Lithium | Theater's enemies | watch AI and collisions |

Shaders are off by default because of the Iris rows. Night vision and thermal were not checked against Sodium.

## Settings (`overrides/`)
One pack, two kinds of world (Casey, 2026-12-25), picked with World Type on the Create World screen.
- **Raid** (the default): `modjs/startup_scripts/raid_default.js` gives `minecraft:normal` the Raid overworld. **Survival** (`varga:survival`): vanilla's normal world with Armory. Server: `level-type=ot\:raid` or `level-type=varga\:survival`.
- SMWTI: off in Raid worlds, on in others (`modjs/client_scripts/smwti_raid.js`).
- Armory: no longer configured by the pack, so Survival keeps crafting and the inventory. Raid worlds lock the inventory themselves; **they do not yet turn gun crafting off (asked of Armory).**
- Iris: `enableShaders=false`.

## First start
- The player arrives in Theater's sealed room with the raid terminal, in adventure mode. **The Safehouse start is not in Theater's main branch** (branch `safehouse`, unmerged). No pack change is needed when it merges.
- Exchange gives a Trader Radio once; free kits from every trader, every 4 real hours.
- Theater asks for a faction. Armory gives its guide book once.
- Simple Voice Chat shows its own setup screen.
- A server needs UDP port 24454 open for voice.

## Keys
Defaults kept unless listed. Mod keys for Iris and Voice Chat are named from their sources and need one check in the Controls screen.

| Key | Goes to | Moved or unbound |
|---|---|---|
| V | Armory fire mode | Voice menu to `.` |
| M | Theater map | Mute to `,` |
| N | Armory goggles | Voice off unbound |
| G | Armory strike | Voice group to `'`; vanilla quick actions unbound |
| H | Armory headlamp switch | BEI project HUD, voice icons unbound |
| J | Armory headlamp | BEI open project unbound |
| K | Armory gear | Theater faction to `;`; Iris toggle unbound |
| (none) | Barely Heard screen is unbound (its K is Armory gear); it is in Sound Options | |
| O | Theater raid view | vanilla friends, Iris shader menu unbound |
| R | Armory reload | Iris reload, BEI set project (P) unbound |
| Left Alt | Armory melee | SMWTI hold unbound |
| X, C | Armory grenade, lean | vanilla saved toolbars unbound |
| Caps Lock | voice push to talk | |

## The CurseForge instance
`%USERPROFILE%\Twitch\Minecraft\Instances\Escape From Vargo` (NeoForge 26.3.0.119). Added by hand 2026-12-25: the four Operator's jars, `modjs/` (world types, main menu, SMWTI rule), the key changes in `options.txt` (old file kept as `options.txt.bak`), shaders off. **Still to add in the CurseForge app: BEI and SMWTI.** Do not run the build script with `--out` on this folder: it deletes `mods`.

Smoother Font 2026.12.3 is in the instance; font: Share Tech Mono (SIL OFL), in `config/smootherfont/`; ship its license text with a published pack. Main menu: `overrides/modjs/client_scripts/main_menu.js`. Art: `branding/`.

## Menu and GUI
- `overrides/modjs/client_scripts/main_menu.js`: wallpaper, a left column of buttons with Departures sprites (copied from Armory), amber title.
- Music: `overrides/modjs/assets/minecraft/sounds.json` replaces the menu music with `menu_long_1` (Casey's pick). Music volume 50%.
- Theme: `config/barelycore-gui.txt` is `departures` (ships in Armory); `barelycore-appearance.properties` turns Restyle Vanilla on. A pack update overwrites both, resetting a player's choice.

## Build a test instance
```
python scripts/build_instance.py
python scripts/build_instance.py --server
```
It lists what is missing and builds nothing until every jar is there. `--fetch` downloads the pinned CurseForge files into `jars/` (only after Casey agrees). It installs neither NeoForge nor a server. The four Operator's jars are whatever was last built; the script prints each build time.

## Open
- Theater: merge the Safehouse.

## Downloaded jars
The 8 third-party and library files are in `jars/` (from cursemaven.com, 2026-12-25). Both instances are built in `build/`, and every required dependency between the jars is satisfied. Exchange's and Theater's jars are older than their latest commits: rebuild them before testing.
