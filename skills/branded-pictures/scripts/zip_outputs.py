#!/usr/bin/env python3
"""
Bundle several branded files into one zip named "[Brand] - [Post subject] - [DD-MM-YYYY].zip".

Usage:
    python zip_outputs.py --brand "Redline" --subject "ICAO Delegates" --out-dir <dir> <file> [<file> ...]

The date defaults to today. Characters that are not allowed in filenames are
removed from the brand and subject. Prints the zip path on success.
"""
import argparse
import re
import sys
import zipfile
from datetime import date
from pathlib import Path


def clean(part: str) -> str:
    # Drop characters that break filenames on macOS/Windows, then tidy spaces.
    part = re.sub(r'[\\/:*?"<>|]+', " ", part)
    return re.sub(r"\s+", " ", part).strip(" .-")


def main():
    p = argparse.ArgumentParser(description="Zip branded outputs as '[Brand] - [Post subject] - [date].zip'.")
    p.add_argument("--brand", required=True, help="TrustFlight, Kenyon, Redline or Baines Simmons")
    p.add_argument("--subject", required=True, help="Short post subject, e.g. 'ICAO Delegates'")
    p.add_argument("--date", default=date.today().strftime("%d-%m-%Y"), help="Date in DD-MM-YYYY (default: today)")
    p.add_argument("--out-dir", type=Path, required=True, help="Folder to write the zip into")
    p.add_argument("files", nargs="+", type=Path, help="Branded files to include")
    args = p.parse_args()

    # Strip reply/forward prefixes carried over from the email subject.
    subject = re.sub(r"^\s*((re|fw|fwd)\s*:\s*)+", "", args.subject, flags=re.I)
    brand, subject = clean(args.brand), clean(subject)
    if not brand or not subject:
        sys.exit("Brand and subject must not be empty.")
    missing = [f for f in args.files if not f.is_file()]
    if missing:
        sys.exit("Missing files: " + ", ".join(map(str, missing)))

    args.out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = args.out_dir / f"{brand} - {subject} - {args.date}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in args.files:
            zf.write(f, arcname=f.name)
    print(zip_path)


if __name__ == "__main__":
    main()
