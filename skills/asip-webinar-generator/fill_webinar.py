"""
Fill the ASIP Webinar PDF template with an eyebrow/subtitle and title, then export as JPG.

The template covers two independent axes: brand (currently "trustflight" or "kenyon" —
"baines_simmons" and "redline" are expected to follow once their artwork is added) and,
for brands that offer it, style ("webinar" = purple, WEBINAR SERIES pill, REGISTER NOW
button; "blog" = green/brand-color, BLOG SERIES pill, READ THE FULL ARTICLE button).
Not every brand has every style yet — see BRAND_THEME_PAGE_INDEX for what actually
exists in the template right now. Only two fields are ever touched regardless of brand
or style: the eyebrow/subtitle line and the title block. Everything else (badge pills,
logo mark, CTA button, decorative graphics, gradient background) is left completely
untouched — redaction is scoped to text only (graphics/images are explicitly excluded)
so none of those elements can shift, disappear, or get painted over. The 1920x1080 size
has no CTA button at all in this version of the template, for any brand/style.

Fonts are fixed per the ASIP webinar template spec and are NOT the standard TrustFlight
Open Sans: eyebrow/subtitle is Titillium Web Bold in Electric (#03D4FF), the title is
Titillium Web Light in White. Both font files are bundled next to this script so the
skill works anywhere PyMuPDF is available, without depending on system fonts.

Optional background photo: the template's own artwork is exported as Illustrator layers
("BG" = the flat gradient wash, everything else = pills/button/logo/lines/text). When a
photo is requested, that layer split lets the photo replace the flat gradient while every
other design element is redrawn on top at full opacity, unaffected. The template's OCG
catalog holds multiple same-named "BG" layer sets (an artifact of combining every
brand/style artboard into one PDF) — most are inert, so the working one is detected per
page rather than assumed, see _find_bg_xref().

Layout rule: when the title wraps to a single row, the eyebrow+title block is shifted
down (by the same amount for both) so it doesn't sit too close to the badge pills above
it — see SINGLE_LINE_TITLE_SHIFT_FACTOR.
"""

import io
import json
import os
import re
import urllib.parse
import urllib.request

import fitz  # PyMuPDF
from PIL import Image, ImageFilter

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(SKILL_DIR, "Webinar - Template.pdf")
BOLD_FONT_PATH = os.path.join(SKILL_DIR, "TitilliumWeb-Bold.ttf")
LIGHT_FONT_PATH = os.path.join(SKILL_DIR, "TitilliumWeb-Light.ttf")

ELECTRIC = (0x03 / 255, 0xD4 / 255, 0xFF / 255)
WHITE = (1.0, 1.0, 1.0)

UNSPLASH_KEY_ENV = "UNSPLASH_ACCESS_KEY"
PEXELS_KEY_ENV = "PEXELS_API_KEY"
GRADIENT_OVERLAY_OPACITY = 0.10  # how much of the template's own gradient wash tints the photo
PHOTO_BLUR_FRACTION = 0.025  # Gaussian blur radius as a fraction of page width — always blurred

# Both Unsplash and Pexels sit behind Cloudflare, which blocks Python's default
# urllib User-Agent outright (HTTP 403 / Cloudflare error 1010) before the request
# ever reaches the API's own auth check — a browser-like UA is required.
HTTP_USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)

LINE_HEIGHT_RATIO = 0.915  # measured from the template: baseline-to-baseline gap / font size

# Geometry measured directly from the template's placeholder text (origin points, font
# sizes, and safe wrap widths already validated by the original design). "align" governs
# both wrapping and how the anchor x is interpreted (left edge vs. horizontal center).
# This geometry is identical across every brand/style for a given size — only the
# (untouched) pill/button labels, logo lockup, and gradient color differ between them.
# The 1920x1080 eyebrow/title sit lower than 1200x1200/1200x628's proportional position
# because that size has no CTA button — the text block was rebalanced to fill the space.
PAGE_SPECS = {
    "1920x1080": {
        "align": "left",
        "max_width": 1630.0,
        "redact_rect": fitz.Rect(90, 435, 1830, 850),
        "eyebrow": {"anchor": (118.86, 514.41), "fontsize": 51.45},
        "title": {"anchor": (118.86, 657.49), "fontsize": 138.57, "max_lines": 2},
    },
    "1200x1200": {
        "align": "center",
        "max_width": 1050.0,
        "redact_rect": fitz.Rect(50, 420, 1150, 840),
        "eyebrow": {"anchor": (600.0, 489.63), "fontsize": 46.09},
        "title": {"anchor": (600.0, 606.06), "fontsize": 105.80, "max_lines": 3},
    },
    "1200x628": {
        "align": "left",
        "max_width": 1000.0,
        "redact_rect": fitz.Rect(80, 180, 1120, 435),
        "eyebrow": {"anchor": (97.0, 231.28), "fontsize": 31.86},
        "title": {"anchor": (97.0, 319.87), "fontsize": 85.80, "max_lines": 2},
    },
}

# The template PDF has 9 pages, 3 per brand/style combination that currently exists.
# Indices below are 0-indexed (PyMuPDF convention) — in a PDF viewer (1-indexed) that's
# TrustFlight webinar (purple) on pages 1-3, TrustFlight blog (green) on pages 4-6, and
# Kenyon on pages 7-9. Kenyon only ships one style right now, its own brand-color look
# with the blog-style READ THE FULL ARTICLE CTA; it doesn't have a separate "webinar"
# artboard yet. Baines Simmons and Redline are expected to be added the same way later
# — add their entries here once their artwork exists in the template, don't guess ahead.
BRAND_THEME_PAGE_INDEX = {
    "trustflight": {
        "webinar": {"1920x1080": 0, "1200x1200": 1, "1200x628": 2},
        "blog": {"1920x1080": 3, "1200x1200": 4, "1200x628": 5},
    },
    "kenyon": {
        "blog": {"1920x1080": 6, "1200x1200": 7, "1200x628": 8},
    },
}
BRAND_LABELS = {"trustflight": "TrustFlight", "kenyon": "Kenyon"}
THEME_LABELS = {"webinar": "Webinar", "blog": "Blog"}

MIN_TITLE_SCALE = 0.5
MIN_EYEBROW_SCALE = 0.6
EYEBROW_TRACKING = 0.035  # extra letter-spacing on the eyebrow, as a fraction of fontsize

# When the title wraps to a single row, the block of eyebrow+title text is shorter than
# usual and looks stranded too close to the "WEBINAR SERIES" / "AEROSPACE SAFETY
# INTELLIGENCE PLATFORM" pills above it. In that case, shift both the eyebrow and the
# title down by the same amount (so the eyebrow-to-title gap itself is unchanged, only
# the pills-to-eyebrow gap grows) to rebalance the composition.
SINGLE_LINE_TITLE_SHIFT_FACTOR = 1.3  # multiplied by the eyebrow's nominal fontsize


def _tracked_width(font, text, fontsize, tracking):
    """Text width including extra letter-spacing inserted after every character."""
    if not text:
        return 0.0
    return font.text_length(text, fontsize) + tracking * fontsize * (len(text) - 1)


def _insert_text_tracked(page, origin, text, fontsize, fontname, font, color, tracking):
    """Insert text one glyph at a time, adding extra spacing between characters.

    PyMuPDF's insert_text has no built-in tracking/kerning control, so letter-spacing
    is achieved by placing each character and advancing the cursor by its natural glyph
    width plus the extra tracking amount.
    """
    x, y = origin
    for ch in text:
        page.insert_text((x, y), ch, fontsize=fontsize, fontname=fontname, color=color)
        x += font.text_length(ch, fontsize) + tracking * fontsize


def _rebalance_orphan_words(lines, font, fontsize, max_width):
    """
    Prevent a lone word from hanging alone on its own row. Whenever a line has exactly
    one word, borrow a word from a neighboring line — but only from a neighbor that can
    spare one without becoming an orphan itself (i.e. it has at least three words), and
    only if the merged line still fits the available width. A title genuinely too short
    to redistribute (e.g. 3 words wrapped into 2 lines, where one line must end up with
    just 1 word no matter how it's split) is left as-is — there's no valid fix.
    """
    lines = [list(words) for words in lines]
    for _ in range(len(lines) * 2):  # bounded: at most a couple of passes are ever needed
        fixed = False
        for i, words in enumerate(lines):
            if len(words) != 1:
                continue
            for donor_idx in (i - 1, i + 1):
                if not (0 <= donor_idx < len(lines)) or len(lines[donor_idx]) < 3:
                    continue
                donor = lines[donor_idx]
                if donor_idx == i - 1:
                    candidate, new_donor = [donor[-1]] + words, donor[:-1]
                else:
                    candidate, new_donor = words + [donor[0]], donor[1:]
                if font.text_length(" ".join(candidate), fontsize) <= max_width:
                    lines[donor_idx], lines[i] = new_donor, candidate
                    fixed = True
                    break
            if fixed:
                break
        if not fixed:
            break
    return lines


def _wrap_text(font, text, fontsize, max_width):
    words = text.split()
    lines = []
    current = []
    for word in words:
        trial = current + [word]
        if not current or font.text_length(" ".join(trial), fontsize) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = [word]
    if current:
        lines.append(current)
    lines = _rebalance_orphan_words(lines, font, fontsize, max_width)
    return [" ".join(words) for words in lines]


def _has_orphan_line(lines):
    word_counts = [len(line.split()) for line in lines]
    return sum(word_counts) > 1 and any(count == 1 for count in word_counts)


def _fit_title(font, text, fontsize, max_width, max_lines):
    """Shrink the title in steps until it wraps within max_lines with no orphan single-word
    row; ellipsize as a last resort."""
    size = fontsize
    min_size = fontsize * MIN_TITLE_SCALE
    while size >= min_size:
        lines = _wrap_text(font, text, size, max_width)
        if len(lines) <= max_lines and not _has_orphan_line(lines):
            return lines, size
        size -= 2
    lines = _wrap_text(font, text, min_size, max_width)
    if len(lines) > max_lines:
        kept = lines[:max_lines]
        last = kept[-1]
        while last and font.text_length(last + "…", min_size) > max_width:
            last = last[:-1].rstrip()
        kept[-1] = f"{last}…"
        lines = kept
    return lines, min_size


def _fit_eyebrow(font, text, fontsize, max_width, tracking):
    size = fontsize
    min_size = fontsize * MIN_EYEBROW_SCALE
    while size > min_size and _tracked_width(font, text, size, tracking) > max_width:
        size -= 1
    return size


def split_eyebrow_and_title(combined):
    """
    Split the ASIP webinar convention "Eyebrow/subtitle: Title" into (eyebrow, title).

    Everything before the first colon is the eyebrow/subtitle; everything after it
    (even if it contains further colons) is the title. E.g.
    "An ample introduction: What is the Aerospace Safety Intelligence Platform?" splits into
    eyebrow="An ample introduction", title="What is the Aerospace Safety Intelligence Platform?".
    """
    if ":" not in combined:
        raise ValueError(
            f"Expected 'Eyebrow/subtitle: Title' (colon-separated), got {combined!r}. "
            "Ask the user to give both parts separated by a colon."
        )
    eyebrow, title = combined.split(":", 1)
    return eyebrow.strip(), title.strip()


def _slugify(text, max_len=60):
    slug = re.sub(r'[\\/:*?"<>|]', "-", text).strip()
    slug = re.sub(r"\s+", " ", slug)
    return slug[:max_len].rstrip(" -")


def _http_get(url, headers=None):
    req = urllib.request.Request(url, headers={**(headers or {}), "User-Agent": HTTP_USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def _fetch_unsplash(query, api_key):
    url = "https://api.unsplash.com/search/photos?" + urllib.parse.urlencode(
        {"query": query, "per_page": 1, "orientation": "landscape"}
    )
    results = json.loads(_http_get(url, {"Authorization": f"Client-ID {api_key}"})).get("results") or []
    if not results:
        return None
    photo_url = results[0]["urls"]["raw"] + "&w=2400&q=85&fit=max"
    return _http_get(photo_url)


def _fetch_pexels(query, api_key):
    url = "https://api.pexels.com/v1/search?" + urllib.parse.urlencode(
        {"query": query, "per_page": 1, "orientation": "landscape"}
    )
    photos = json.loads(_http_get(url, {"Authorization": api_key})).get("photos") or []
    if not photos:
        return None
    photo_url = photos[0]["src"]["original"]
    return _http_get(photo_url)


def fetch_stock_photo(query, unsplash_key=None, pexels_key=None):
    """
    Search Unsplash first, then fall back to Pexels, for `query`. Returns raw image bytes.

    API keys default to the UNSPLASH_ACCESS_KEY / PEXELS_API_KEY environment variables
    if not passed explicitly. At least one must be available.
    """
    unsplash_key = unsplash_key or os.environ.get(UNSPLASH_KEY_ENV)
    pexels_key = pexels_key or os.environ.get(PEXELS_KEY_ENV)
    if not unsplash_key and not pexels_key:
        raise RuntimeError(
            f"No stock photo API key found. Set {UNSPLASH_KEY_ENV} and/or {PEXELS_KEY_ENV} "
            "as environment variables — see SKILL.md for how to get a free key."
        )
    errors = []
    if unsplash_key:
        try:
            photo = _fetch_unsplash(query, unsplash_key)
            if photo:
                return photo
            errors.append("Unsplash: no results")
        except Exception as exc:
            errors.append(f"Unsplash: {exc}")
    if pexels_key:
        try:
            photo = _fetch_pexels(query, pexels_key)
            if photo:
                return photo
            errors.append("Pexels: no results")
        except Exception as exc:
            errors.append(f"Pexels: {exc}")
    raise RuntimeError(f"Could not find a photo for {query!r}. " + "; ".join(errors))


def _cover_fit(image, target_w, target_h):
    """Resize + center-crop an image to exactly fill target_w x target_h (CSS background-size: cover)."""
    src_w, src_h = image.size
    scale = max(target_w / src_w, target_h / src_h)
    new_w, new_h = round(src_w * scale), round(src_h * scale)
    resized = image.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))


def _render_layer(on_xrefs, off_xrefs, page_index, alpha):
    """Render one page of the template with only the given OCG layers visible.

    PyMuPDF only picks up an OCG visibility change after a save/reopen round-trip
    (setting it on the live document has no effect on rendering), hence the tobytes()
    + reopen below.
    """
    doc = fitz.open(TEMPLATE_PATH)
    doc.set_layer(-1, on=on_xrefs, off=off_xrefs)
    reopened = fitz.open("pdf", doc.tobytes())
    doc.close()
    return reopened


def _find_bg_xref(page_index):
    """
    Find the OCG xref that is actually the flat gradient wash for this specific page.

    The template's OCProperties catalog holds several layer sets all named "BG" (an
    Illustrator export artifact from combining the webinar and blog artboards into one
    PDF) — only one per page actually paints anything; the rest are inert leftovers.
    Rather than assume which one is "real" (fragile — it depends on PDF object order,
    which can change on the next re-export), each candidate is tried and the one that
    actually renders non-blank content for this page is used.
    """
    probe = fitz.open(TEMPLATE_PATH)
    ocgs = probe.get_ocgs()
    probe.close()
    all_xrefs = list(ocgs.keys())
    bg_candidates = [xref for xref, info in ocgs.items() if info["name"] == "BG"]
    for bg_xref in bg_candidates:
        doc = fitz.open(TEMPLATE_PATH)
        doc.set_layer(-1, on=[bg_xref], off=[x for x in all_xrefs if x != bg_xref])
        buf = doc.tobytes()
        doc.close()
        test_doc = fitz.open("pdf", buf)
        pix = test_doc[page_index].get_pixmap(matrix=fitz.Matrix(0.1, 0.1), alpha=False)
        test_doc.close()
        if any(b != 255 for b in pix.samples):
            return bg_xref, all_xrefs
    raise RuntimeError(f"Could not find a working 'BG' layer for page index {page_index}")


def _build_photo_background(spec, page_index, page_w, page_h, photo_image):
    """
    Composite the sourced photo into the template's own artwork:
      1. the flat "BG" gradient layer, isolated
      2. everything else (pills, button, logo, decorative lines) with BG hidden and the
         old placeholder text redacted out, so it never appears in the final composite
      3. blurred cover-fit photo, tinted by the gradient layer at GRADIENT_OVERLAY_OPACITY,
         with the "everything else" layer composited on top at full opacity

    Returns a flat RGB PIL Image the size of the target page — used as a full-bleed
    background image in place of the template's own flat gradient.
    """
    bg_xref, all_xrefs = _find_bg_xref(page_index)
    other_xrefs = [xref for xref in all_xrefs if xref != bg_xref]

    bg_doc = _render_layer([bg_xref], other_xrefs, page_index, alpha=False)
    bg_pix = bg_doc[page_index].get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False)
    bg_image = Image.open(io.BytesIO(bg_pix.tobytes("png"))).convert("RGB")
    bg_doc.close()

    fg_doc = _render_layer(other_xrefs, [bg_xref], page_index, alpha=True)
    fg_page = fg_doc[page_index]
    fg_page.add_redact_annot(spec["redact_rect"], fill=None)
    fg_page.apply_redactions(
        images=fitz.PDF_REDACT_IMAGE_NONE,
        graphics=fitz.PDF_REDACT_LINE_ART_NONE,
        text=fitz.PDF_REDACT_TEXT_REMOVE,
    )
    fg_pix = fg_page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=True)
    fg_image = Image.open(io.BytesIO(fg_pix.tobytes("png"))).convert("RGBA")
    fg_doc.close()

    covered = _cover_fit(photo_image.convert("RGB"), page_w, page_h)
    blur_radius = max(8, round(page_w * PHOTO_BLUR_FRACTION))
    covered = covered.filter(ImageFilter.GaussianBlur(blur_radius))

    tinted = Image.blend(covered, bg_image, GRADIENT_OVERLAY_OPACITY).convert("RGBA")
    tinted.alpha_composite(fg_image)
    return tinted.convert("RGB")


def generate_webinar_graphic(size, brand, theme, eyebrow, title, output_path, photo_query=None, unsplash_key=None, pexels_key=None):
    """
    Fill one page variant and export it as a JPG.

    size: "1920x1080" | "1200x628" | "1200x1200"
    brand: "trustflight" or "kenyon" (baines_simmons / redline expected to follow once
           their artwork is added — see BRAND_THEME_PAGE_INDEX). Always ask the user
           which brand unless already specified. If instead of naming a brand the user
           gives a link to an existing article or reference doc, detect the brand from
           it (e.g. the domain, or brand names/logos mentioned in the content) rather
           than asking — see SKILL.md for the detection heuristics.
    theme: "webinar" (purple, WEBINAR SERIES pill, REGISTER NOW button) or "blog"
           (brand-color, BLOG SERIES pill, READ THE FULL ARTICLE button). Not every
           brand offers every theme yet (Kenyon currently only has "blog") — this
           raises a clear error if the requested combination doesn't exist rather than
           silently substituting a different one.
    eyebrow: the blog post eyebrow/subtitle text (will be upper-cased to match the
             template's all-caps eyebrow convention)
    title: the blog post title (up to two or three rows depending on size; auto-wraps
           and, if needed, auto-shrinks to fit — never overflows the artboard)
    output_path: full path to write the .jpg to
    photo_query: optional Unsplash/Pexels search term. When given, the flat gradient
                 background is replaced with a blurred, cover-fit photo matching this
                 query, tinted by the template's own gradient at 10% opacity so the
                 pills/button/logo/lines stay exactly as designed on top of it. When
                 omitted, the output is identical to before — the template's own flat
                 gradient background, untouched.
    unsplash_key / pexels_key: optional explicit API keys; otherwise read from the
                 UNSPLASH_ACCESS_KEY / PEXELS_API_KEY environment variables.
    """
    if size not in PAGE_SPECS:
        raise ValueError(f"Unknown size {size!r}; expected one of {list(PAGE_SPECS)}")
    if brand not in BRAND_THEME_PAGE_INDEX:
        raise ValueError(f"Unknown brand {brand!r}; expected one of {list(BRAND_THEME_PAGE_INDEX)}")
    brand_themes = BRAND_THEME_PAGE_INDEX[brand]
    if theme not in brand_themes:
        raise ValueError(
            f"{BRAND_LABELS.get(brand, brand)} doesn't have a {theme!r} style in this template yet — "
            f"available styles for this brand: {list(brand_themes)}"
        )
    spec = PAGE_SPECS[size]
    page_index = brand_themes[theme][size]
    page_w, page_h = (int(v) for v in size.split("x"))

    if photo_query:
        photo_bytes = fetch_stock_photo(photo_query, unsplash_key, pexels_key)
        photo_image = Image.open(io.BytesIO(photo_bytes))
        background = _build_photo_background(spec, page_index, page_w, page_h, photo_image)
        doc = fitz.open()
        page = doc.new_page(width=page_w, height=page_h)
        buf = io.BytesIO()
        background.save(buf, format="PNG")
        page.insert_image(page.rect, stream=buf.getvalue())
    else:
        src = fitz.open(TEMPLATE_PATH)
        doc = fitz.open()
        doc.insert_pdf(src, from_page=page_index, to_page=page_index)
        src.close()
        page = doc[0]

        page.add_redact_annot(spec["redact_rect"], fill=None)
        page.apply_redactions(
            images=fitz.PDF_REDACT_IMAGE_NONE,
            graphics=fitz.PDF_REDACT_LINE_ART_NONE,
            text=fitz.PDF_REDACT_TEXT_REMOVE,
        )

    page.insert_font(fontname="TitBold", fontfile=BOLD_FONT_PATH)
    page.insert_font(fontname="TitLight", fontfile=LIGHT_FONT_PATH)
    bold_font = fitz.Font(fontfile=BOLD_FONT_PATH)
    light_font = fitz.Font(fontfile=LIGHT_FONT_PATH)

    align = spec["align"]
    max_width = spec["max_width"]

    # Title is fitted first (without drawing yet) so the row count is known before the
    # eyebrow is placed — a single-row title triggers the shared downward shift below.
    tt = spec["title"]
    lines, title_size = _fit_title(light_font, title, tt["fontsize"], max_width, tt["max_lines"])

    eb = spec["eyebrow"]
    extra_shift = eb["fontsize"] * SINGLE_LINE_TITLE_SHIFT_FACTOR if len(lines) == 1 else 0.0

    # Eyebrow: single line, all-caps, slightly tracked out, auto-shrink to fit.
    eyebrow_text = eyebrow.upper()
    eyebrow_size = _fit_eyebrow(bold_font, eyebrow_text, eb["fontsize"], max_width, EYEBROW_TRACKING)
    ex, ey = eb["anchor"]
    ey += extra_shift
    if align == "center":
        ex -= _tracked_width(bold_font, eyebrow_text, eyebrow_size, EYEBROW_TRACKING) / 2
    _insert_text_tracked(page, (ex, ey), eyebrow_text, eyebrow_size, "TitBold", bold_font, ELECTRIC, EYEBROW_TRACKING)

    # Title: wraps top-down from the fixed first-line baseline; never moves that anchor,
    # except for the shared single-row shift computed above (kept in sync with the eyebrow).
    tx, ty = tt["anchor"]
    ty += extra_shift
    line_height = title_size * LINE_HEIGHT_RATIO
    for i, line in enumerate(lines):
        line_x = tx - (light_font.text_length(line, title_size) / 2 if align == "center" else 0)
        page.insert_text((line_x, ty + i * line_height), line, fontsize=title_size, fontname="TitLight", color=WHITE)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pix = page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False)
    pix.save(output_path, jpg_quality=92)
    doc.close()
    return output_path


def generate_webinar_graphics(sizes, brand, theme, eyebrow, title, output_dir, photo_query=None, unsplash_key=None, pexels_key=None):
    """Generate one JPG per requested size, for the given brand ("trustflight"/"kenyon") and
    theme ("webinar"/"blog"). Returns the output paths."""
    if brand not in BRAND_THEME_PAGE_INDEX:
        raise ValueError(f"Unknown brand {brand!r}; expected one of {list(BRAND_THEME_PAGE_INDEX)}")
    slug = _slugify(title)
    label = f"{BRAND_LABELS.get(brand, brand)} {THEME_LABELS.get(theme, theme)}"
    paths = []
    for size in sizes:
        output_path = os.path.join(output_dir, f"{label} - {size} - {slug}.jpg")
        paths.append(
            generate_webinar_graphic(
                size, brand, theme, eyebrow, title, output_path,
                photo_query=photo_query, unsplash_key=unsplash_key, pexels_key=pexels_key,
            )
        )
    return paths


if __name__ == "__main__":
    eyebrow, title = split_eyebrow_and_title(
        "An ample introduction: What is the Aerospace Safety Intelligence Platform?"
    )
    for brand, theme in [("trustflight", "webinar"), ("trustflight", "blog"), ("kenyon", "blog")]:
        out = generate_webinar_graphics(
            sizes=["1920x1080", "1200x1200", "1200x628"],
            brand=brand,
            theme=theme,
            eyebrow=eyebrow,
            title=title,
            output_dir="/tmp/asip-webinar-test",
        )
        print("\n".join(out))
