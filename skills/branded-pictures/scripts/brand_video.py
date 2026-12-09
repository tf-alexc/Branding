#!/usr/bin/env python3
"""
Brand a video clip by overlaying the TrustFlight brandmark in the bottom-left corner.

The brandmark sits flush against the bottom-left edge (no margin) for the full
clip. Default size is the brandmark's native 251x251 px; pass --width-pct only
when the user asks for a different size.

Works on Python 3.8+. Needs an ffmpeg binary, found in this order:
1. `ffmpeg` on PATH
2. the binary bundled with the `imageio-ffmpeg` package (pip install imageio-ffmpeg)
If neither exists the script stops with a clear message; never fall back to
another way of compositing the video.

Output codecs follow the container: H.264 + AAC for .mp4/.mov/.m4v,
VP9 + Opus for .webm. Audio is kept when the clip has it.

Usage:
    python3 brand_video.py <input_video> <output_video> [--brandmark PATH] [--width-pct FLOAT]
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Optional


def find_ffmpeg() -> Optional[str]:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def brand_video(input_path: Path, output_path: Path, brandmark_path: Path,
                width_pct: Optional[float] = None) -> Path:
    ffmpeg = find_ffmpeg()
    if not ffmpeg:
        sys.exit("ffmpeg is not available. Install it (brew install ffmpeg) or run "
                 "`python3 -m pip install imageio-ffmpeg`, then run this script again. "
                 "Do not brand the video any other way.")

    # The brandmark is a single still frame; overlay repeats it (eof_action=repeat)
    # for every frame of the clip; the output ends when the clip ends.
    ov = "overlay=0:main_h-overlay_h:format=auto:eof_action=repeat,format=yuv420p"
    if width_pct is None:
        graph = f"[0:v][1:v]{ov}[v]"
    else:
        graph = (f"[1:v][0:v]scale2ref=w=main_w*{width_pct}:h=ow/mdar[bm][base];"
                 f"[base][bm]{ov}[v]")

    if output_path.suffix.lower() == ".webm":
        codecs = ["-c:v", "libvpx-vp9", "-crf", "30", "-b:v", "0", "-c:a", "libopus"]
    else:
        codecs = ["-c:v", "libx264", "-preset", "medium", "-crf", "20",
                  "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]

    cmd = [ffmpeg, "-y", "-i", str(input_path), "-i", str(brandmark_path),
           "-filter_complex", graph, "-map", "[v]", "-map", "0:a?", *codecs, str(output_path)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"ffmpeg failed:\n{result.stderr[-3000:]}")
    print(f"Branded: {output_path}")
    return output_path


def main():
    here = Path(__file__).resolve().parent
    default_brandmark = here.parent / "assets" / "brandmark-corner-clean.png"

    p = argparse.ArgumentParser(description="Brand a video with the TrustFlight bottom-left brandmark.")
    p.add_argument("input", type=Path, help="Path to input video")
    p.add_argument("output", type=Path, help="Path to output video")
    p.add_argument("--brandmark", type=Path, default=default_brandmark, help="Path to brandmark PNG")
    p.add_argument("--width-pct", type=float, default=None,
                   help="Brandmark width as a fraction of video width. Omit for native size (default).")
    args = p.parse_args()

    if not args.input.exists():
        sys.exit(f"Error: input not found: {args.input}")
    if not args.brandmark.exists():
        sys.exit(f"Error: brandmark not found: {args.brandmark}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    brand_video(args.input, args.output, args.brandmark, args.width_pct)


if __name__ == "__main__":
    main()
