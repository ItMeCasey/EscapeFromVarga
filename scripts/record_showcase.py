# Copyright (c) 2026 ItMeCasey Studios. All rights reserved.
"""
Escape from Varga — Scripted In-Game Showcase Video Director & Assembler.

Reads JSON storyboards describing camera paths, actions, overlays, and audio
cues for in-game capture runs (e.g., via an isolated OT/Varga capture client),
and assembles captured PNG frames into crisp 1080p MP4 videos with ffmpeg.

Usage:
  python record_showcase.py --list
  python record_showcase.py --plan scripts/storyboards/02_downtown_firefight.json
  python record_showcase.py --assemble <frames_dir> --storyboard <json> --out <out.mp4> [--audio <file.ogg>] [--fps 30]
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
STORYBOARD_DIR = Path(__file__).resolve().parent / "storyboards"


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def interpolate_camera(shot: dict[str, Any], fps: int) -> list[dict[str, float]]:
    """Expand a shot's start/end camera pose into per-frame samples."""
    duration = float(shot.get("duration_sec", 4.0))
    frames = max(1, int(round(duration * fps)))
    start = shot.get("from", {})
    end = shot.get("to", start)
    use_ease = shot.get("ease", "smooth") == "smooth"
    samples: list[dict[str, float]] = []
    for i in range(frames):
        raw_t = 0.0 if frames == 1 else i / (frames - 1)
        t = ease_in_out(raw_t) if use_ease else raw_t
        samples.append({
            "x": lerp(float(start.get("x", 0)), float(end.get("x", 0)), t),
            "y": lerp(float(start.get("y", 64)), float(end.get("y", 64)), t),
            "z": lerp(float(start.get("z", 0)), float(end.get("z", 0)), t),
            "yaw": lerp(float(start.get("yaw", 0)), float(end.get("yaw", 0)), t),
            "pitch": lerp(float(start.get("pitch", 0)), float(end.get("pitch", 0)), t),
            "fov": lerp(float(start.get("fov", 70)), float(end.get("fov", 70)), t),
        })
    return samples


def list_storyboards() -> None:
    if not STORYBOARD_DIR.exists():
        print("No storyboards directory found:", STORYBOARD_DIR)
        return
    files = sorted(STORYBOARD_DIR.glob("*.json"))
    if not files:
        print("No storyboards found in:", STORYBOARD_DIR)
        return
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        total = sum(float(s.get("duration_sec", 0)) for s in data.get("shots", []))
        print(f"- {path.name}: {data.get('title', path.stem)} ({len(data.get('shots', []))} shots, ~{total:.1f}s)")


def print_plan(path: Path, fps_override: int | None) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    fps = fps_override or int(data.get("fps", 30))
    print(f"Storyboard: {data.get('title', path.stem)}")
    print(f"Resolution: {data.get('width', 1920)}x{data.get('height', 1080)} @ {fps} fps (GUI scale {data.get('gui_scale', 3)})")
    if data.get("music"):
        print(f"Audio bed:  {data['music']}")
    total_frames = 0
    total_sec = 0.0
    print("\nShots:")
    for idx, shot in enumerate(data.get("shots", []), start=1):
        dur = float(shot.get("duration_sec", 4.0))
        frames = max(1, int(round(dur * fps)))
        total_frames += frames
        total_sec += dur
        hud = "HUD on" if shot.get("hud", False) else "HUD off"
        actions = ", ".join(shot.get("actions", [])) or "camera only"
        print(
            f"  {idx:02d}. [{shot.get('id', f'shot_{idx}')}] {shot.get('map', 'safehouse')} "
            f"({shot.get('time', 'DAY')}) — {dur:.1f}s / {frames}f — {hud} — {actions}"
        )
        if shot.get("caption"):
            print(f"      caption: \"{shot['caption']}\"")
    print(f"\nTotal: {len(data.get('shots', []))} shots, {total_sec:.1f}s, {total_frames} frames")


def find_ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError("ffmpeg not found on PATH.")
    return exe


def assemble_video(
    frames_dir: Path,
    storyboard_path: Path | None,
    out_path: Path,
    fps_override: int | None,
    audio_path: Path | None,
    pattern: str,
) -> None:
    ffmpeg = find_ffmpeg()
    data: dict[str, Any] = {}
    if storyboard_path and storyboard_path.exists():
        data = json.loads(storyboard_path.read_text(encoding="utf-8"))

    fps = fps_override or int(data.get("fps", 30))
    width = int(data.get("width", 1920))
    height = int(data.get("height", 1080))
    out_path.parent.mkdir(parents=True, exist_ok=True)

    frames = sorted(frames_dir.glob("*.png"))
    if not frames:
        raise FileNotFoundError(f"No PNG frames found in {frames_dir}")

    cmd = [
        ffmpeg,
        "-y",
        "-framerate", str(fps),
        "-i", str(frames_dir / pattern),
    ]

    if audio_path and audio_path.exists():
        cmd.extend(["-i", str(audio_path), "-shortest"])

    vf_parts = [f"scale={width}:{height}:flags=lanczos", "format=yuv420p"]
    cmd.extend([
        "-vf", ",".join(vf_parts),
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        "-movflags", "+faststart",
    ])

    if audio_path and audio_path.exists():
        cmd.extend(["-c:a", "aac", "-b:a", "192k"])

    cmd.append(str(out_path))
    print("Running:", " ".join(f'"{c}"' if " " in c else c for c in cmd))
    subprocess.run(cmd, check=True)
    print(f"Wrote {out_path} ({out_path.stat().st_size:,} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Escape from Varga scripted showcase video tool")
    parser.add_argument("--list", action="store_true", help="List available storyboards")
    parser.add_argument("--plan", type=Path, help="Validate and print a storyboard shot plan")
    parser.add_argument("--assemble", type=Path, help="Directory containing sequential PNG frames")
    parser.add_argument("--storyboard", type=Path, help="Optional storyboard JSON matching the frames")
    parser.add_argument("--out", type=Path, default=ROOT / "build" / "videos" / "showcase.mp4", help="Output MP4 path")
    parser.add_argument("--audio", type=Path, help="Optional audio/music file to mux into the video")
    parser.add_argument("--fps", type=int, help="Override storyboard FPS")
    parser.add_argument("--pattern", default="%05d.png", help="Frame filename pattern (default: %%05d.png)")
    args = parser.parse_args()

    if args.list:
        list_storyboards()
        return 0
    if args.plan:
        print_plan(args.plan, args.fps)
        return 0
    if args.assemble:
        assemble_video(args.assemble, args.storyboard, args.out, args.fps, args.audio, args.pattern)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
