---
name: asip-webinar-generator
description: Generate ASIP webinar or blog-post promo graphics (JPG) from the Webinar PDF template in three sizes — 1920x1080 website thumbnail, 1200x628 LinkedIn wide ad, 1200x1200 LinkedIn square ad — for TrustFlight (purple webinar or green blog theme) or Kenyon (its own brand look). Use whenever asked to create, generate, or export a webinar graphic, webinar promo, webinar thumbnail, webinar ad, blog post graphic, article promo graphic, or header (blog header, webinar header, article header) for TrustFlight's Aerospace Safety Intelligence Platform, or for Kenyon. Trigger on these phrases even with extra words in between (e.g. "create a blog post promo graphic", "make a quick webinar header image", "generate a header for this article") — match on intent, not exact wording.
---

# ASIP Webinar Generator

**Template:** `Webinar - Template.pdf` (bundled in this skill directory, 9 pages — burned in, no upload needed, never modified). Pages 1-3: TrustFlight webinar/purple. Pages 4-6: TrustFlight blog/green. **Pages 7-9: Kenyon** (its own brand look, one size per page in each group, page numbers as seen in a PDF viewer/1-indexed — the script itself uses 0-indexed page numbers internally, see `BRAND_THEME_PAGE_INDEX` in `fill_webinar.py`).
**Script:** `fill_webinar.py` (in this skill directory)
**Fonts:** `TitilliumWeb-Bold.ttf` and `TitilliumWeb-Light.ttf` (bundled in this skill directory)
**Output:** JPG, one file per requested size
**Can run in browser:** Yes — Python + PyMuPDF only, no desktop apps needed.

---

## The only two editable fields

| Field | Font | Color |
|-------|------|-------|
| Eyebrow / subtitle (`[BLOG POST EYEBROW/SUBTITLE]`) | Titillium Web **Bold** | Electric `#03D4FF` |
| Title (`[Blog post title goes here...]`) | Titillium Web **Light** | White |

This is an intentional exception to the project's standard Open Sans rule (see `CLAUDE.md`) — the ASIP webinar template has its own fixed typography and it must not be swapped for Open Sans. Every brand/theme combination shares identical text geometry (same positions, fonts, sizes) — only the gradient color, pill/button labels, and logo lockup differ, and none of those is ever touched.

Nothing else on the artboard ever changes: not the "WEBINAR SERIES"/"BLOG SERIES"/"CRISIS COMMUNICATIONS SERIES" pill(s), not the REGISTER NOW/READ THE FULL ARTICLE button, not the logo mark, not the diagonal light-ray graphics, not the footer domain(s). The script only redacts and replaces text inside the two field areas — it never repaints or shifts anything else. The one optional exception is the flat gradient background itself, which can be swapped for a stock photo — see below. Note that the 1920x1080 size has no CTA button at all, for any brand/theme — that's a template design choice, not something to add back.

---

## Step 0a — Ask (or detect) which brand

Unless the user has already specified, ask which brand the graphic is for:

- **Kenyon** — Kenyon's own visual identity ("120 YEARS OF CRISIS RESPONSE" logo lockup, single "CRISIS COMMUNICATIONS SERIES" pill, its own gradient color). Only one style exists for Kenyon right now: the blog/article layout (READ THE FULL ARTICLE CTA) — there's no separate Kenyon "webinar" artboard in the template yet, so don't ask Step 0b for Kenyon.
- **TrustFlight** — the standard ASIP look, available in two styles (see Step 0b).
- *(Baines Simmons and Redline will follow once their artwork is added to the template — don't offer them until `BRAND_THEME_PAGE_INDEX` in the script actually has an entry for them.)*

**Auto-detection:** if the user doesn't name a brand but instead gives a link to an existing article or reference doc, detect the brand from it instead of asking — fetch/read the link and look for signals like:
- the domain (`kenyoninternational.com` → Kenyon; `trustflight.com` or a TrustFlight blog subdomain → TrustFlight)
- brand names/logos mentioned prominently in the page (e.g. "Kenyon International", "120 years of crisis response" → Kenyon)
- topical framing (crisis response/management content is a strong Kenyon signal; aviation safety/SMS/compliance content is a strong TrustFlight signal)

If detection is genuinely ambiguous (e.g. the doc doesn't clearly belong to one brand), ask rather than guessing.

## Step 0b — Ask which style (TrustFlight only)

Only applies when the brand is TrustFlight. Unless the user has already specified, ask whether the graphic is for a **webinar** or a **blog post/article**:

- **Webinar** → the purple theme: "WEBINAR SERIES" pill, "REGISTER NOW" button.
- **Blog / article** → the green theme: "BLOG SERIES" pill, "READ THE FULL ARTICLE" button.

This determines `theme="webinar"` or `theme="blog"` in the script call below. For Kenyon, skip this question and always pass `theme="blog"` (its only available style).

---

## Optional: background photo (Unsplash / Pexels)

The template's background is normally a flat gradient (purple, green, or Kenyon's own color, depending on brand/theme). Optionally, that gradient can be replaced with a real photo, sourced from Unsplash or Pexels, so the graphic feels tied to the content's actual topic (e.g. a cockpit photo for an aviation-safety webinar, or a crisis-response photo for a Kenyon piece).

Ask the user whether they want a background photo. If yes, ask for a short search keyword (e.g. "aviation cockpit", "data analytics", "flight operations control room") — don't guess one from the title, since the same title can suit very different photos.

How it's applied — always the same treatment, not user-configurable:
- The photo is always **blurred** (so foreground text stays readable no matter what's in the shot).
- The photo always fills the entire artboard (cover-fit: scaled and center-cropped per size, never distorted).
- The chosen brand/theme's own gradient is layered on top of the photo at **~10% opacity** as a brand-color tint, so the result still looks like the right brand and not a random stock photo with text on it.
- Every foreground element — pills, CTA button (where present), logo mark, decorative lines, footer domain(s), and the new eyebrow/title text — is drawn on top at full opacity, exactly where it always is.

This works via `generate_webinar_graphic(..., photo_query="aviation cockpit")` — pass the same `photo_query` for every size in one request so they all use a consistent (though independently searched) photo treatment. Omit `photo_query` entirely for the standard flat-gradient look.

**API keys required:** the script needs a free Unsplash and/or Pexels API key, read from the `UNSPLASH_ACCESS_KEY` and/or `PEXELS_API_KEY` environment variables (pass `unsplash_key=` / `pexels_key=` explicitly instead if the user gives you a key directly rather than setting an env var). It tries Unsplash first, then falls back to Pexels if Unsplash has no key or no results. If neither key is set, the script raises a clear error — tell the user to get a free key at unsplash.com/developers or pexels.com/api and set it as an environment variable, then retry.

---

## Step 1 — Ask which size(s) to generate

Unless the user already said which size(s) they want, ask:

> "Which size(s) do you need — the 1920x1080 website thumbnail, the 1200x628 LinkedIn wide ad, the 1200x1200 LinkedIn square ad, or all three?"

| Size | Use case |
|------|----------|
| `1920x1080` | Biggest — main TrustFlight website article thumbnail |
| `1200x628` | Wide — LinkedIn wide ad format |
| `1200x1200` | Square — LinkedIn square ad format |

---

## Step 2 — Collect the title, in "Eyebrow: Title" format

The user gives one combined string, colon-separated:

> `[An ample introduction: What is the Aerospace Safety Intelligence Platform?]`

- **Before the first colon** → the eyebrow/subtitle field (e.g. "An ample introduction"). Automatically upper-cased to match the template's all-caps convention, so it can be typed normally.
- **After the first colon** → the title field (e.g. "What is the Aerospace Safety Intelligence Platform?"). If the title itself contains further colons, they stay in the title — only the first colon is the split point. Wraps automatically across up to 2 rows (1920x1080 and 1200x628) or 3 rows (1200x1200), and auto-shrinks if it's long. No need to manually insert line breaks.

If the user gives text with no colon at all, ask them to split it into the two parts before proceeding — don't guess where the eyebrow ends and the title begins.

---

## Step 3 — Run the script

```bash
python3 - << 'PYEOF'
import sys
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/skills/asip-webinar-generator")
from fill_webinar import generate_webinar_graphics, split_eyebrow_and_title

eyebrow, title = split_eyebrow_and_title(
    "An ample introduction: What is the Aerospace Safety Intelligence Platform?"
)
paths = generate_webinar_graphics(
    sizes=["1920x1080", "1200x628", "1200x1200"],   # only the sizes the user asked for
    brand="trustflight",   # or "kenyon" — from Step 0a
    theme="webinar",       # or "blog" — from Step 0b (Kenyon: always "blog", its only style)
    eyebrow=eyebrow,
    title=title,
    output_dir="/Users/alexcraiu/Desktop/Claude Playground/Webinar Generated",
    photo_query="aviation cockpit",   # omit this argument entirely for the flat-gradient look
)
print("\n".join(paths))
PYEOF
```

---

## Step 4 — Deliver the output

**Desktop CLI (`claude` terminal or IDE extension):**
```bash
open "/Users/alexcraiu/Desktop/Claude Playground/Webinar Generated/"
```
Report the folder path to the user.

**Browser-based Claude (claude.ai/code):**
Do NOT save to the project folder or auto-download. Instead:
1. Pass a temp path as `output_dir`, e.g. `/tmp/asip-webinar`.
2. After the script runs, use the `Read` tool on each JPG path — it renders visually inline in the chat.
3. Tell the user the graphics are shown above and they can download them from the chat if they look correct.

To detect which environment you're in: if you have access to the user's local filesystem (e.g. `~/Desktop` resolves to a real Mac path), you're on desktop. If not, use the temp path + Read approach.

---

## Important Notes

- **Title input is always "Eyebrow: Title", split on the first colon.** Use `split_eyebrow_and_title()` from the script rather than parsing it manually — it's the single source of truth for the split so it stays consistent across runs.
- **Only the eyebrow and title ever change.** Every other visual element — pills, button, logo mark, light-ray graphics, gradient background, trustflight.com — is left exactly where it is, untouched. The script's redaction is scoped to text only (`images=PDF_REDACT_IMAGE_NONE`, `graphics=PDF_REDACT_LINE_ART_NONE`) specifically so vector/graphic elements can never be affected, even ones that happen to pass through the text area (the template has thin decorative diagonal lines that cross behind the title on some sizes).
- **Template is burned in.** The script loads it from the skill directory — no need to re-upload it for every generation, and it works the same way in desktop CLI and browser sessions.
- **Title auto-wrap and auto-shrink:** the script measures real glyph widths with the actual Titillium Web font to wrap the title into the available rows; if it still doesn't fit at the template's floor size (50% of the nominal size), the last row is truncated with an ellipsis rather than overflowing the artboard.
- **No single-word orphan rows.** A row left with just one word (e.g. a lone word stranded on the last line) is disallowed — every row must carry at least two words. `_wrap_text()` borrows a word from a neighboring row to fix this, but only from a neighbor that can spare one without becoming an orphan itself (i.e. it has at least three words) and only if the merged row still fits the width. `_fit_title()`'s size-shrinking loop treats "has an orphan" the same as "too many rows" — it keeps trying smaller sizes until it finds a wrap with no orphan, which in practice resolves nearly every case since a different size re-flows word groupings. The only case left unfixed is a title genuinely too short to redistribute (e.g. 3 words forced into 2 rows, where one row must end up with 1 word no matter the split) — mathematically unavoidable, so it's left as the best available wrap rather than looping forever.
- **Eyebrow auto-shrink:** same idea, single line, floor of 60% of nominal size.
- **Eyebrow letter-spacing:** the eyebrow is set with a slight extra tracking (`EYEBROW_TRACKING` in the script, currently 3.5% of fontsize per character) to match the tracked-out style already used in the template's own pill(s). PyMuPDF has no built-in tracking control, so the script inserts the eyebrow one glyph at a time via `_insert_text_tracked()`. The title is untouched — normal spacing.
- **Never move the anchor point.** Text always starts from the exact baseline position measured from the template's own placeholder — a short title just leaves the lower row(s) blank rather than being re-centered, so nothing about the layout composition changes between runs. **Exception:** if the title wraps to a single row (rare — most titles are two or three rows), that lone row leaves an unusually large empty gap above it, so both the eyebrow and the title are shifted down together (by `SINGLE_LINE_TITLE_SHIFT_FACTOR × eyebrow fontsize`) to open up more breathing room between the pill(s) above and the eyebrow. The eyebrow-to-title gap itself stays the same since both move by the identical amount — only the pills-to-eyebrow gap grows.
- **Single-page output per size.** Each JPG is generated by extracting just the one relevant page for the given `(brand, theme, size)` combination from the 9-page template (`BRAND_THEME_PAGE_INDEX` in the script maps all three to a page index), so there's no risk of the wrong brand, theme, or size's content leaking through.
- **Never modify the template.** The script reads it and writes new files only.
- **Not every brand/theme combination exists.** `generate_webinar_graphic()` raises a clear `ValueError` naming the available styles if asked for one that isn't in `BRAND_THEME_PAGE_INDEX` (e.g. `brand="kenyon", theme="webinar"`) — don't work around this by substituting a different combination silently; surface it to the user or use Kenyon's one available style.
- **Brand and theme share identical text geometry.** `PAGE_SPECS` (anchors, font sizes, wrap widths) is keyed by size only — verified identical across every brand/theme artboard for a matching size, so no per-brand or per-theme geometry duplication is needed. The one exception already baked into `PAGE_SPECS` itself: 1920x1080's eyebrow/title sit lower than you'd otherwise expect, because that size has no CTA button and the text block was rebalanced to fill the space — this is a template design choice, not a per-brand difference.
- **How the photo background is composited.** The template PDF preserves its original Illustrator layers as PDF OCGs (Optional Content Groups) — one named "BG" per artboard is exactly that artboard's flat gradient wash, cleanly separated from everything else (pills, button, logo, lines, text). When a photo is requested, the script renders those two layers separately (`_build_photo_background()`), blends the blurred cover-fit photo with the "BG" layer at `GRADIENT_OVERLAY_OPACITY` (10%) — so each brand/theme's own color tints the photo — then composites the "everything else" layer on top at full opacity, so only the flat gradient is ever replaced, never the foreground artwork. This is more robust than trying to isolate the old placeholder text by layer name (it turned out to be nested inconsistently across artboards) — instead the old placeholder text is removed the same proven way as the non-photo path, via scoped text-only redaction, before the layer is rendered.
- **The "BG" OCG name is not unique in this template.** Combining every brand/theme artboard into one PDF leaves multiple layer sets all named "BG" in the OCG catalog — only one per page actually paints anything, the rest are inert leftovers from the export. `_find_bg_xref()` tries each candidate and keeps whichever one actually renders non-blank content for that specific page, rather than assuming a fixed xref or "first/last match by name" — that assumption already proved fragile once when this template gained more artboards, and it will keep growing every time a new brand's artwork is added, so don't reintroduce a fixed-index shortcut.
- **Photo fetch needs a browser-like User-Agent.** Both Unsplash and Pexels sit behind Cloudflare, which blocks Python's default `urllib` User-Agent outright (HTTP 403, Cloudflare error 1010) before the request even reaches the API's auth check. The script always sends a realistic desktop-browser User-Agent (`HTTP_USER_AGENT` in the script) — don't remove it if editing the fetch functions.
