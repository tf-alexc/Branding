#!/usr/bin/env python3
"""
Stage an Outlook attachment for branding.

The Outlook connector saves each attachment it reads to a temporary file with a
generated name (e.g. ".../tool-results/...-blob-1791820894194-7aeapg.jpg").
This copies that file into the staging folder under the attachment's real
filename, so the usual output naming convention still applies. Emails sent from
phones often carry several photos with the same name, so a clash gets -2, -3,
and so on instead of overwriting the earlier file.

Usage:
    python stage_attachment.py <saved_file> "<attachment name>" <staging_dir>

Prints the staged path on success.
"""
import argparse
import shutil
import sys
from pathlib import Path

MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".mp4", ".mov", ".webm", ".m4v"}


def unique_path(folder: Path, name: str) -> Path:
    candidate = folder / name
    stem, suffix = candidate.stem, candidate.suffix
    n = 2
    while candidate.exists():
        candidate = folder / f"{stem}-{n}{suffix}"
        n += 1
    return candidate


def main():
    p = argparse.ArgumentParser(description="Copy a downloaded Outlook attachment into the staging folder under its real name.")
    p.add_argument("saved_file", type=Path, help="Path the connector saved the attachment to")
    p.add_argument("name", help="Attachment filename as listed on the email")
    p.add_argument("staging_dir", type=Path, help="Folder to stage media in before branding")
    args = p.parse_args()

    if not args.saved_file.is_file():
        sys.exit(f"Saved attachment not found: {args.saved_file}")

    # Keep only the filename part, in case the name carries a path.
    name = Path(args.name).name or args.saved_file.name
    if Path(name).suffix.lower() not in MEDIA_EXTS:
        # Fall back to the extension the connector saved it with.
        name = Path(name).stem + args.saved_file.suffix.lower()
    if Path(name).suffix.lower() not in MEDIA_EXTS:
        sys.exit(f"Not a supported image or video: {args.name}")

    args.staging_dir.mkdir(parents=True, exist_ok=True)
    dest = unique_path(args.staging_dir, name)
    shutil.copy2(args.saved_file, dest)
    print(dest)


if __name__ == "__main__":
    main()
