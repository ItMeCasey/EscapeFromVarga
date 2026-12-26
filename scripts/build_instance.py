#!/usr/bin/env python3
# Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
"""Puts a test instance together from jars on this PC.

  python scripts/build_instance.py            client instance in build/client
  python scripts/build_instance.py --server   dedicated server folder in build/server
  --fetch   download the pinned CurseForge files that are not on this PC (ask Casey first)
  --out DIR build somewhere else

NeoForge itself is not installed. Downloaded jars are kept in jars/.
"""
import argparse, json, shutil, sys, time, urllib.request
from pathlib import Path

PACK = Path(__file__).resolve().parent.parent
PROJECTS = PACK.parent
JARS = PACK / "jars"
CACHE = Path.home() / ".gradle/caches/modules-2/files-2.1/com.itmecasey"


def find(mod):
    for folder in [JARS] + ([PROJECTS / mod["local"]] if "local" in mod else []):
        if (folder / mod["file"]).is_file():
            return folder / mod["file"]
    if "cache" in mod:
        return next(CACHE.rglob(mod["cache"]), None)
    return None


def fetch(mod):
    JARS.mkdir(exist_ok=True)
    slug, pid, fid = mod["slug"], mod["project"], mod["fileId"]
    url = f"https://cursemaven.com/curse/maven/{slug}-{pid}/{fid}/{slug}-{pid}-{fid}.jar"
    part = JARS / (mod["file"] + ".part")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pack-builder"})) as answer, part.open("wb") as out:
        shutil.copyfileobj(answer, out)
    return part.replace(JARS / mod["file"])


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--server", action="store_true")
    args.add_argument("--fetch", action="store_true")
    args.add_argument("--out", type=Path)
    a = args.parse_args()
    side = "server" if a.server else "client"
    out = a.out or PACK / "build" / side

    jars, missing = [], []
    for mod in json.loads((PACK / "mods.json").read_text(encoding="utf-8"))["mods"]:
        if a.server and mod["side"] == "client":
            continue
        jar = find(mod)
        if not jar and a.fetch and "fileId" in mod:
            jar = fetch(mod)
        if jar:
            jars.append(jar)
        else:
            missing.append(mod)
    if missing:
        for mod in missing:
            where = f"CurseForge file {mod['fileId']} of {mod['slug']}" if "fileId" in mod else f"build it in {mod['local']}"
            print(f"missing: {mod['file']} ({where})")
        sys.exit(f"{len(missing)} jars missing, nothing built")

    mods = out / "mods"
    if mods.exists():
        shutil.rmtree(mods)  # only the pack's own jars belong here
    mods.mkdir(parents=True)
    for jar in jars:
        shutil.copy2(jar, mods / jar.name)
        print(f"{jar.name}  built {time.strftime('%Y-%m-%d %H:%M', time.localtime(jar.stat().st_mtime))}")
    for name in ("config", "modjs"):
        shutil.copytree(PACK / "overrides" / name, out / name, dirs_exist_ok=True)
    extra = PACK / ("server/server.properties" if a.server else "overrides/options.txt")
    if not (out / extra.name).exists():  # keep what the game or the player has changed
        shutil.copy2(extra, out / extra.name)
    print(f"{len(jars)} mods in {out}")


if __name__ == "__main__":
    main()
