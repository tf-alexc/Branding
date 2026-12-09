#!/usr/bin/env python3
"""
Brand an image by overlaying the TrustFlight brandmark in the bottom-left corner.

The brandmark is sized as a percentage of the input image's width (default 15%)
and placed flush against the bottom-left edge (no margin), so the rounded
top-right corner of the brandmark blends into the image.

Works on Python 3.8+ with Pillow. Colour handling, so results match on every
machine:
- EXIF orientation is applied, so phone portraits stay portrait.
- Embedded colour profiles (iPhone Display P3, Adobe RGB, CMYK) are converted
  to sRGB before compositing, and the output is tagged sRGB. Without this,
  phone photos come out dull or shifted and CMYK files come out pink.
- HEIC/HEIF photos are read with pillow-heif when installed, or converted with
  macOS `sips` when it is available.

Usage:
    python3 brand_image.py <input_image> <output_image> [--brandmark PATH] [--width-pct FLOAT]
"""
from __future__ import annotations

import argparse
import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

HEIF_EXTS = {".heic", ".heif"}


def _open_heif(path: Path) -> Image.Image:
    try:
        import pillow_heif  # type: ignore

        pillow_heif.register_heif_opener()
        return Image.open(path)
    except ImportError:
        pass
    if shutil.which("sips"):
        tmp = Path(tempfile.mkdtemp()) / (path.stem + ".jpg")
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "100", str(path), "--out", str(tmp)],
                       check=True, capture_output=True)
        return Image.open(tmp)
    sys.exit(f"Cannot read HEIC file {path.name}: install pillow-heif (pip install pillow-heif) "
             "or ask the user to send it as JPG.")


def open_image(path: Path) -> Image.Image:
    if path.suffix.lower() in HEIF_EXTS:
        return _open_heif(path)
    return Image.open(path)


def to_srgb(img: Image.Image) -> Image.Image:
    """Return an RGB or RGBA image in sRGB, converting from any embedded profile."""
    has_alpha = img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info)
    icc = img.info.get("icc_profile")
    if img.mode == "P":
        img = img.convert("RGBA" if has_alpha else "RGB")
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            dst = ImageCms.createProfile("sRGB")
            out_mode = "RGBA" if has_alpha and img.mode in ("RGBA", "LA") else "RGB"
            if img.mode == "LA":
                img = img.convert("RGBA")
            if img.mode == "L":
                img = img.convert("RGB")
                return img  # greyscale: no hue to shift
            return ImageCms.profileToProfile(img, src, dst, renderingIntent=0, outputMode=out_mode)
        except Exception:
            pass  # unreadable profile: fall through to a plain conversion
    if img.mode == "CMYK":
        # Untagged CMYK (Pillow already undoes Adobe's inverted storage on load).
        return img.convert("RGB")
    return img.convert("RGBA" if has_alpha else "RGB")


def brand_image(input_path: Path, output_path: Path, brandmark_path: Path, width_pct: float = 0.15) -> Path:
    img = open_image(input_path)
    exif = img.getexif()
    img = ImageOps.exif_transpose(img)
    img = to_srgb(img).convert("RGBA")

    brandmark = Image.open(brandmark_path).convert("RGBA")
    target_w = max(1, int(round(img.width * width_pct)))
    target_h = max(1, int(round(brandmark.height * target_w / brandmark.width)))
    bm = brandmark.resize((target_w, target_h), Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS)

    # Flush in the bottom-left corner: no margin.
    img.alpha_composite(bm, dest=(0, img.height - target_h))

    srgb_icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    if 0x0112 in exif:
        del exif[0x0112]  # orientation already applied to the pixels
    suffix = output_path.suffix.lower()
    if suffix in (".jpg", ".jpeg"):
        img.convert("RGB").save(output_path, quality=92, optimize=True, subsampling=0,
                                icc_profile=srgb_icc, exif=exif.tobytes())
    elif suffix == ".png":
        img.save(output_path, optimize=True, icc_profile=srgb_icc)
    elif suffix == ".webp":
        img.save(output_path, quality=92, icc_profile=srgb_icc)
    else:
        output_path = output_path.with_suffix(".jpg")
        img.convert("RGB").save(output_path, quality=92, optimize=True, subsampling=0, icc_profile=srgb_icc)
    print(f"Branded: {output_path}")
    return output_path


def main():
    here = Path(__file__).resolve().parent
    default_brandmark = here.parent / "assets" / "brandmark-corner-clean.png"

    p = argparse.ArgumentParser(description="Brand an image with the TrustFlight bottom-left brandmark.")
    p.add_argument("input", type=Path, help="Path to input image")
    p.add_argument("output", type=Path, help="Path to output image")
    p.add_argument("--brandmark", type=Path, default=default_brandmark, help="Path to brandmark PNG")
    p.add_argument("--width-pct", type=float, default=0.15,
                   help="Brandmark width as fraction of image width (default 0.15)")
    args = p.parse_args()

    if not args.input.exists():
        sys.exit(f"Error: input not found: {args.input}")
    if not args.brandmark.exists():
        sys.exit(f"Error: brandmark not found: {args.brandmark}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    brand_image(args.input, args.output, args.brandmark, args.width_pct)


if __name__ == "__main__":
    main()
