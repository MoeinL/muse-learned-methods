#!/usr/bin/env python3
"""Extract evenly spaced frames from a video for visual self-check.

Usage: extract_frames.py <video> [count] [outdir]
Only calls local ffprobe/ffmpeg. No network, no credentials.
"""
import subprocess
import sys
from pathlib import Path


def duration(path: str) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    )
    return float(out.strip())


def main() -> None:
    video = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    outdir = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(video).with_suffix("").parent / "frames"
    outdir.mkdir(parents=True, exist_ok=True)
    total = duration(video)
    stem = Path(video).stem
    for i in range(count):
        t = total * (i + 0.5) / count
        out = outdir / f"{stem}-frame{i + 1}.png"
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}",
             "-i", video, "-frames:v", "1", str(out)],
            check=True,
        )
        print(out)


if __name__ == "__main__":
    main()
