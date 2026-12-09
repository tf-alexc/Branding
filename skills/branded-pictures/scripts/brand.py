#!/usr/bin/env python3
"""
One entry point for the branded-pictures skill: brand every image and video given,
name the outputs, and (for two or more) zip them.

    python3 brand.py <file-or-folder> [...] --out-dir <dir> [--brand NAME --subject TEXT]

- Folders are searched (not recursively) for supported media; other files are skipped.
- Each output is named socials-<sanitised stem>-brandmark.<ext>, ext lowercased.
  HEIC/HEIF photos are saved as .jpg.
- With two or more outputs and --brand/--subject given, the zip
  "<Brand> - <Subject> - <DD-MM-YYYY>.zip" is written next to them.
- Prints one line per result and a final summary. Exits non-zero if any file failed,
  so a failure is never mistaken for success.

Works on Python 3.8+ with Pillow; videos also need ffmpeg (see brand_video.py).
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}
VIDEO_EXTS = {".mp4", ".mov", ".webm", ".m4v"}


def out_name(src: Path) -> str:
    stem = re.sub(r"[^A-Za-z0-9]+", "-", src.stem).strip("-") or "image"
    ext = src.suffix.lower()
    if ext in (".heic", ".heif"):
        ext = ".jpg"
    return f"socials-{stem}-brandmark{ext}"


def unique(path: Path, taken: set) -> Path:
    candidate, n = path, 2
    while candidate in taken:
        candidate = path.with_name(f"{path.stem}-{n}{path.suffix}")
        n += 1
    taken.add(candidate)
    return candidate


def collect(inputs) -> list:
    files = []
    for item in inputs:
        p = Path(item)
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.is_file() and f.suffix.lower() in IMAGE_EXTS | VIDEO_EXTS)
        elif p.is_file():
            files.append(p)
        else:
            print(f"Not found: {p}", file=sys.stderr)
    return files


def main():
    ap = argparse.ArgumentParser(description="Brand images and videos with the TrustFlight brandmark.")
    ap.add_argument("inputs", nargs="+", help="Files or folders")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--brand", help="TrustFlight, Kenyon, Redline or Baines Simmons (for the zip name)")
    ap.add_argument("--subject", help="Short post subject (for the zip name)")
    args = ap.parse_args()

    files = collect(args.inputs)
    if not files:
        sys.exit("No supported images or videos found.")
    args.out_dir.mkdir(parents=True, exist_ok=True)

    done, failed, taken = [], [], set()
    for f in files:
        ext = f.suffix.lower()
        if ext in IMAGE_EXTS:
            script = HERE / "brand_image.py"
        elif ext in VIDEO_EXTS:
            script = HERE / "brand_video.py"
        else:
            print(f"Skipped (not an image or video): {f.name}")
            continue
        out = unique(args.out_dir / out_name(f), taken)
        r = subprocess.run([sys.executable, str(script), str(f), str(out)], capture_output=True, text=True)
        if r.returncode == 0:
            done.append(out)
            print(f"OK      {f.name} -> {out.name}")
        else:
            failed.append(f)
            print(f"FAILED  {f.name}: {(r.stderr or r.stdout).strip()[-600:]}")

    if len(done) >= 2 and args.brand and args.subject:
        z = subprocess.run([sys.executable, str(HERE / "zip_outputs.py"), "--brand", args.brand, "--subject",
                            args.subject, "--out-dir", str(args.out_dir), *map(str, done)],
                           capture_output=True, text=True)
        print(("ZIP     " + z.stdout.strip()) if z.returncode == 0 else ("ZIP FAILED: " + z.stderr.strip()))

    print(f"{len(done)} branded, {len(failed)} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
