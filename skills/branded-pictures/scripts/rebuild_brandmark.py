#!/usr/bin/env python3
"""Rebuild brandmark-corner-clean.png cleanly from scratch.

The original asset has two defects:
- Black/dark speckles scattered inside the navy fill near the corner curve
- A jagged 1-bit alpha mask along the curve

This rebuild:
1. Generates a fresh navy background of the right size.
2. Extracts ONLY the white aircraft artwork from the original (which is clean) and
   pastes it on top of the fresh navy.
3. Applies a precise antialiased mask: full square with a quarter-circle cutout in
   the top-right corner, drawn at 8x supersampling for smooth edges.
4. Sets RGB of transparent pixels to brand navy so any halo from JPEG/video
   compression blends invisibly.
"""
from PIL import Image, ImageDraw
import numpy as np
from pathlib import Path
import tempfile

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
SRC = ASSETS / 'brandmark-corner.png'
DST = ASSETS / 'brandmark-corner-clean.png'

SIZE = 251
CORNER_RADIUS = 65   # slightly larger than the original ~50
BRAND_NAVY = (8, 30, 79)
SUPERSAMPLE = 8

# 1. Fresh navy background
out_rgb = np.full((SIZE, SIZE, 3), BRAND_NAVY, dtype=np.uint8)

# 2. Extract the aircraft artwork from the original.
#    The aircraft is white-ish on navy. Pull pixels that are LIGHTER than the navy
#    background (i.e. the aircraft). Threshold on luminance.
src = np.array(Image.open(SRC).convert("RGBA"))
src_rgb = src[:, :, :3]
src_alpha = src[:, :, 3]

# Anywhere the original was opaque AND noticeably brighter than navy, it's aircraft.
# Compute brightness; aircraft is near-white, navy background is dark.
brightness = src_rgb.mean(axis=2)
is_aircraft = (src_alpha == 255) & (brightness > 80)

# Copy aircraft pixels onto the fresh navy
out_rgb[is_aircraft] = src_rgb[is_aircraft]

# 3. Build precise antialiased mask at 8x then downsample.
hi = SIZE * SUPERSAMPLE
hi_r = CORNER_RADIUS * SUPERSAMPLE
mask_hi = Image.new('L', (hi, hi), 0)
draw = ImageDraw.Draw(mask_hi)

# Full opaque square
draw.rectangle([0, 0, hi - 1, hi - 1], fill=255)
# Carve top-right corner: black out a square of side hi_r
draw.rectangle([hi - hi_r, 0, hi - 1, hi_r - 1], fill=0)
# Add the quarter-disc back: ellipse centered at (hi - hi_r, hi_r) with radius hi_r
cx, cy = hi - hi_r, hi_r
draw.ellipse([cx - hi_r, cy - hi_r, cx + hi_r, cy + hi_r], fill=255)

mask = mask_hi.resize((SIZE, SIZE), Image.LANCZOS)
mask_arr = np.array(mask)

# 4. Compose RGBA. RGB everywhere is navy + aircraft. Alpha from the mask.
out = np.zeros((SIZE, SIZE, 4), dtype=np.uint8)
out[:, :, :3] = out_rgb
out[:, :, 3] = mask_arr

# RGB of fully-transparent pixels already navy (no special case needed).

Image.fromarray(out, mode='RGBA').save(DST, optimize=True)
print(f"Wrote {DST}")

# Verify and dump zoom
check = np.array(Image.open(DST))
alpha = check[:, :, 3]
print(f"Alpha unique values: {len(np.unique(alpha))} (smooth = good)")
print(f"Alpha range: {alpha.min()}..{alpha.max()}")

# Check that no near-black pixels remain in the navy interior
interior_mask = alpha == 255
interior_rgb = check[interior_mask][:, :3]
darkest = interior_rgb.min(axis=1)
print(f"Darkest pixel brightness in opaque interior: {darkest.min()} (navy is ~{min(BRAND_NAVY)})")

# Visual check
zoom_area = check[0:60, 191:251, :]
Image.fromarray(zoom_area).resize((600, 600), Image.NEAREST).save(str(Path(tempfile.gettempdir()) / 'corner-zoom-v3.png'))

# Also do a full-size preview composited on white so I can see the whole thing
preview = Image.new('RGB', (SIZE, SIZE), (255, 255, 255))
preview.paste(Image.fromarray(out), mask=Image.fromarray(alpha))
preview.save(str(Path(tempfile.gettempdir()) / 'brandmark-on-white.png'))
print("Saved /tmp/corner-zoom-v3.png and /tmp/brandmark-on-white.png")
