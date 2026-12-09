---
name: social-motion-generator
description: Make animated TrustFlight, Kenyon, Baines Simmons and Redline social media posts as Claude Motion films (MP4 or GIF), in the Graphics Generator's format and look from the Master Brand System. Covers event and tradeshow posts (Attending or Exhibiting), national, public and bank holiday posts (Single slide or Multi-slide), and animated carousels made from an article, news story, blog post or insight piece. Use whenever someone asks for an animated, moving or video version of a social post, event post, tradeshow post, holiday post or LinkedIn graphic, or for an animated, swiping or video LinkedIn carousel, or to turn an article, blog or news link into a carousel.
---

# Social motion generator

Animated versions of the Graphics Generator's social posts, and animated article carousels, made as Motion artifacts. The static Graphics Generator is the source of truth for layout, sizes, colours and type; this skill adds timing. Simple transitions only: fades, eased slides, small scale-ins. No music, sound or voice. Films run 10 s at most; a Multi-slide holiday post 15 s at most; a carousel about 50 s for seven slides.

**Carousels follow the "Animated carousel" part at the end of this file instead of sections 1 to 4 below.** A request to make a carousel from an article, news story, blog post or link ("turn this article into an animated carousel") uses that file's formula from start to finish: gather, the seven-slide narrative, timing, the light-theme look, brands, build and deliver. Its frame code is in that part's Appendices A to C. It does not use `build_film.py`, `templates/` or `assets/`.

The film code is fixed and lives in this skill: `build_film.py` writes every document a film needs from a short JSON spec, using `templates/` and `assets/`. Don't redesign the layout or the animation for a new post; fill in the spec. Exact sizes and timings are in `reference.md` if something needs checking or changing.

**What it makes (all 1200x1600, LinkedIn Single):**

| Kind | Option | Length | What happens |
|---|---|---|---|
| Tradeshow | Attending / Exhibiting | 10 s | Logo, event logo, tag, title, people, then date/location/venue (and booth) pills land by about 4 s and hold. Background slowly zooms, wavy lines sway |
| Holiday | Single slide | 10 s | Logo tab and URL, flag, "Celebrating" between rules, holiday title; holds over a slowly moving photo |
| Holiday | Multi-slide | 15 s | The single-slide post as the first slide, then at 4.5 s a short warm sentence, then at 10.7 s "Happy [holiday]!" held to the end, ideally over a second photo |
| Carousel | From an article (end of this file) | About 50 s | Seven slides (hook, problem, bridge, three steps, close) swipe in from the right over a light brand frame with the article photo at 16%; ends on READ THE FULL ARTICLE |

**Sources** (anyone in the organisation can open these):
- Design system: https://claude.ai/artifact/3TSvubnBz4WCsS1xD7o3b9
- Motion artifact type: https://claude.ai/artifact/S4skLPbN9WeoFmuiTfaEFy
- Events tracker API: `https://p01--events-tracker--xzp2zkf8b975.code.run/api/events`

## 1. Gather the facts

Fill what you can from the request, an event link or the events API, then ask once, in one message, for anything still missing. Never ask again for something already answered.

**Tradeshow**
- **Brand:** `trustflight`, `kenyon`, `bainessimmons` or `redline`. From the request, the event's `business_unit`, or the link.
- **Mode:** Attending (default) or Exhibiting. Exhibiting needs the booth number.
- **Event:** name (the title), dates, city and country (US: city, state code, USA), venue. Dates read `13–15 Apr 2027`, `29 May – 2 Jun 2027` (en dash); the script uppercases them. Only future dates.
- **People (up to 6):** names only. The script takes their title, brand and portrait from the design system's `employees.json`. Never invent attendees: if nobody is named (the API's `staff_names` is often empty), ask who is going. Someone not in `employees.json`: ask once for their photo and title.
- **Event logo:** the site's header logo, as PNG, white version if there is one. If the logo is dark on a light background, set `event_logo_white` (the generator's White knock-out). Warn the user if the only logo is small (under about 300px tall), as it will look soft.
- **Photo (optional):** the venue or city, from Pexels or Unsplash, free licence only (never Unsplash+, Wikipedia or Wikimedia). Never a photo showing another company's characters, rides or logos. Note the photographer for the caption credit. The API keys are `PEXELS_API_KEY` / `UNSPLASH_ACCESS_KEY` if set; if neither works, ask the user for a photo or go without (the plate alone is fine).

**Holiday**
- **Option:** Single slide or Multi-slide. Ask unless the request says; default Single slide.
- **Brand:** from the request; ask once if unclear.
- **Title:** the holiday's name ("Thanksgiving", "Christmas", "Bank Holiday"). Subtitle stays "Celebrating".
- **Flags:** `us`, `ca`, `gb`, several or none. Presets: Independence Day and Thanksgiving → `us`, Remembrance Day → `gb`, Christmas and New Year → none.
- **Photo:** the user's own if they send one (landscape photos are centre-cropped to portrait, so look at the crop). Otherwise the design system's preset `assets/imagery/holiday/holiday-<independence-day|thanksgiving|remembrance|christmas|new-year>.jpg`, or a free Pexels/Unsplash photo.
- **Multi-slide only:** the sentence for slide 2, the closing line, and (optional, encouraged) a second photo.
  - The sentence is one warm, human, professional sentence of 12-18 words, short enough to read in about 4 s. The script warns above 18.
  - The closing line is "Happy [holiday]!" unless the user wants another.
  - The second photo (`closing_photo`) cross-fades in as "Happy [holiday]!" appears. Pick one that fits the holiday but differs from the first (another scene, colour or distance), from the same sources and rules as the first photo. The logo colour is picked for each photo on its own. Leave it out and the first photo carries on.
  - Use the user's wording when given. Otherwise see "Holiday messaging" below.

### Holiday messaging

Holiday posts go out every year for four brands, so the wording must not repeat. Before writing, look at what that brand already said for the same holiday (the film names in the user's gallery, Artifact `list`, and the retyped lines in those films' `modules/retyped.json`) and don't reuse a sentence or its shape.

Suggest three different options in one message and let the user pick or mix. Each takes a different angle, for example:
- the people behind the work (crews, engineers, responders, trainers, the brand's own team);
- the brand's own world: safe flights home, the families waiting at arrivals, a quiet hangar on a holiday night, a course finished before the break;
- something specific to the holiday (harvest and a shared table for Thanksgiving, remembrance and service for Remembrance Day, a fresh start for New Year);
- a plain, short thank-you to customers and partners, in a new form.

Rules for every option:
- Write for the brand: TrustFlight (aviation software and the people who keep fleets airworthy), Kenyon (crisis and family assistance, bringing people home), Baines Simmons (aviation safety training and consulting), Redline (aviation security training).
- Vary the opening. Not every sentence starts "This [holiday], we're grateful…".
- Warm and plain: no puns that undercut the occasion, no hype, no em dashes, none of the banned words in the project's writing rules. Solemn holidays (Remembrance Day, Memorial Day) get a respectful line, never a cheerful one.
- Never mention a real event, number or person that isn't given.

## 2. Prepare the files

1. Download what the script needs from the design system with Artifact `read` (`url` = the design system, `paths` = the list), all in one call. It saves them under a folder ending in `project/`; that folder is `--ds` below.
   - Always: `project/assets/portraits/employees.json`, the brand's logos (`project/assets/logos/<file>` for both names in the table in `reference.md`).
   - Tradeshow: `project/assets/icons/icon-date.svg`, `icon-location.svg`, `icon-booth.svg` (Exhibiting), `project/assets/icons/flags/<country>.svg` (keys: usa, uk, canada, mexico, brazil, argentina, france, spain, italy, belgium, poland, china, thailand, australia; other countries get the pin icon, so leave `flag` out), and each person's `portraitWindow` file from `employees.json`.
   - Holiday: `project/assets/imagery/holiday/flag-<us|ca|gb>.svg` for each flag, and the preset photo if used.
2. Save the event logo and photo into the scratchpad (never the user's folders).
3. Write the spec to the scratchpad and run the script (Python 3 with Pillow and numpy):

```bash
python3 <this skill>/build_film.py prepare spec.json --ds <…/project> --out <scratchpad>/film
```

Tradeshow spec:

```json
{"kind": "tradeshow", "brand": "trustflight", "mode": "attending",
 "title": "MRO Americas", "event_logo": "/path/event-logo.png", "event_logo_white": false,
 "photo": "/path/city.jpg",
 "people": [{"name": "Thomas Lemaire"}, {"name": "Lee Russell"}],
 "dates": "13–15 Apr 2027", "location": "Orlando, FL, USA", "flag": "usa",
 "venue": "Orange County Convention Center", "booth": "1234"}
```

Holiday spec:

```json
{"kind": "holiday", "option": "multi-slide", "brand": "trustflight",
 "title": "Thanksgiving", "flags": ["us"], "photo": "/path/photo.jpg",
 "closing_photo": "/path/second-photo.jpg",
 "message": "To everyone who keeps aircraft flying and people safe this Thanksgiving, thank you.",
 "closing": "Happy Thanksgiving!"}
```

`option` is `single-slide` or `multi-slide` (the older names `base` and `complex` still work). `closing_photo` is optional (Multi-slide only). Optional keys: `brands` (a list of brand keys when one post covers several brands; it sets the film name), `film_title` (overrides the name), `title_px` (tradeshow title size; the script shrinks long titles itself), and per person `title`, `brand` or `portrait` to override `employees.json`.

The script picks the people layout from the head count, the holiday logo colour from the photo (white on dark, Midnight on light), the title sizes, and escapes names safely (O'Connell, &). It prints the files to upload.

## 3. Make the film

Follow the Motion type's own instructions as you go (read its SKILL.md, rough-cut.md, finalize.md, motion.md, film-api.md and design-systems.md once). This skill already settles Style, Colours and Length (the brand's Graphics Generator look, the brand palette, 10 s, or 15 s for Multi-slide), so there's no question form: say the picks in one line and go on.

1. **Create** the film: Artifact `publish` with `type_url` = the Motion type, `title` = the film title the script printed, `auto_open: "after_first_write"`. Film names follow `<Type> - <Brand(s)> - <name>`: `Tradeshow - Kenyon - Verticon 2027`, `Holiday - TrustFlight - Thanksgiving`, `Holiday - TrustFlight, Kenyon - Christmas`, and `Holiday - All - Thanksgiving` when all four brands are on the post. The script builds this; keep it if you name a film by hand.
2. **Upload** the files from `<out>/upload/` in one Artifact call: `url` = the film, `asset: true`, `file_paths: [...]`.
3. **Map the blob ids:** write `blobs.json` as `{"<file name>": "<32-character id>", ...}` from the upload reply, then run:

```bash
python3 <this skill>/build_film.py assets <scratchpad>/film --blobs blobs.json
```

4. **One batch** (ArtifactData `batch`, `url` = the film): `writes` = the contents of `<out>/writes.json`. It holds the meta, the rough scene list, styles, shared code, logo/icon/flag modules, the image records and the script.
5. **The scene:** ArtifactData `set` of `modules/scene-post.js` (tradeshow) or `modules/scene-holiday.js` (holiday) with `file_path` = `<out>/docs/scene.json`.
6. **Finish:** ArtifactData `set` of `modules/scenes.json` with `if_version` from the batch reply and `file_path` = `<out>/docs/scenes-final.json`. No score: the films are silent.

## 4. Deliver

Give the film's link. Say:
- Export (the download arrow on the film's page) saves an MP4 or GIF.
- The film is private until shared from the page's Share menu.
- What was assumed or made up (placeholder wording, a soft logo, the photo and its photographer).

Offer the LinkedIn caption: 50-150 words, up to five hashtags, only the five set emoji (📅 date, 🔹 list item, 📍 venue, 👉 read more, ✏️ get in touch), with the photo credit if a stock photo was used.

## Changing the films later

Small changes go straight into the film's modules (later turns follow the Motion type's `later.md`). If a change should apply to every future film (a timing, a layout rule), change `build_film.py` or `templates/` too, update `reference.md` (or the carousel part of this file for carousels), and tell the user so the shared skill can be re-published.

Words retyped by hand on a film's page are stored in `modules/retyped.json` and shown in place of the code's words. Read it before changing a line, and start from the retyped wording.

---

## Animated carousel (article to swiping LinkedIn carousel)

The house formula for an animated carousel made from an article, news story, blog post or insight piece, for any of the four brands. It was settled on the Kenyon film "Carousel - Kenyon - Crisis Communications Dark Site" (https://claude.ai/artifact/JwzwCq6kdsV8uXP4JNFYPp, built December 2026), through rounds of review with Marketing. Follow it as written. Change the words, the slide visuals and the brand values; keep the frame, the look and the timing rules.

The frame code (base CSS, shared JS and the vector line data) is in Appendices A to C at the end of this file. The Kenyon film's seven scenes are the worked example: open the film above and read its `modules/scene-*.js` documents; copy how they are built, not their words.

### 1. Gather

- **The source.** Read the article with WebFetch: title, date, author, each section's key points, any statistics, the conclusion, the FAQ and the calls to action. Use only what the article says. Invent no figures, quotes or claims.
- **Brand.** From the link's domain or the request (table below).
- **Photo.** The article's hero image, as the background of every slide. The workspace cannot usually download from brand sites (the proxy refuses them), so when the download fails, ask the user once to attach the image. Note who appears in it; see the rules on real people below.
- **Sensitive subjects.** If the article involves an incident where people died, the copy is respectful throughout and the end card offers to read the article, never a course, service or product.

Say your picks in one line (brand, light theme, slide count, length) and go on. No question form: this skill settles Style, Colours and Length.

### 2. The narrative formula

Seven slides, one idea each, each leading into the next. A viewer watching the video without pausing must be able to follow it; reading it slide by slide must make sense too.

| # | Slide | What it holds |
|---|---|---|
| 1 | Hook (cover) | Pills (type pill `NEWS` or `BLOG` plus a topic pill), one visual that names the moment (in the example: a 03:00 clock), the article's title as a question or statement, and one line in Open Sans with the article's core point. Everything visible at t = 0 except the line, so the thumbnail reads. |
| 2 | The problem | Pill (`THE PROBLEM`), then three short sentence cards that build the scenario in order, then one short question in Sapphire Titillium that the rest of the carousel answers. |
| 3 | The bridge | Pill (e.g. `BEFORE AN INCIDENT`), a title ("Settle three things in advance"), and a numbered list 1, 2, 3 previewing the three steps. This slide is what makes the story hang together: never drop it. |
| 4 | Step 1 | Big Sapphire numeral `1` beside the step title, one Open Sans line that explains the step plainly (define any term a reader may not know), then a visual of the step happening (in the example: a dark site window switching from Prepared to Live, with three panels). |
| 5 | Step 2 | Big `2` + title, one line, then a visual (in the example: three task cards where "Usual lead" dims and "Named backup" lights up). |
| 6 | Step 3 | Big `3` + title, then a sequence that lights up in turn with the brand check icon, then a one-line follow-up. |
| 7 | Close | Pill (`BE READY` or similar), a title that resolves the hook ("So at 3 a.m., your duty team knows"), three items with brand check icons, and the CTA button `READ THE FULL ARTICLE`. No arrow. |

An article with more or fewer than three steps: keep slides 1, 2, 3 and 7 and give each step its own slide (5 to 9 slides in all). Update the page counter and dots (`W.N`).

**Copy rules.** British English (American English for a North American brand audience). No em dashes. Sentence case for titles and body; capitals only in pills, chips and the CTA. Short: a title under about 8 words, a body line under about 14, a card or list item under about 8. Every claim comes from the article. Brand naming follows the brand skill (TrustFlight, capability brands, "crisis management and response").

### 3. Timing

- Slide lengths: cover 6 s, problem 6.5 s, bridge 6 s, steps 7.5 to 8.5 s each, close 8.5 s. About 50 s for seven slides. Readability beats length: each slide stays up for at least 1 s plus 0.3 s per word on screen. Cut words before you speed anything up.
- Every slide but the first swipes in from the right over 0.6 s (`eo`), and every slide but the last swipes out to the left over its final 0.4 s (`ei`). The frame (ground, photo, lines, logo, pager, URL, strip) stays put, so the cut is invisible.
- Within a slide, items rise in from the right (fade plus 30 to 60 px drift over 0.5 s) in reading order: pill 0.45 s, title 0.55 to 0.6 s, body line about 1.0 s, then cards or list items every 0.4 to 0.8 s. All text has landed by about 4.5 s, leaving the rest of the slide to read.
- The photo drifts slowly on the film's own clock (scale 1.04 to 1.12 and a slow sideways pan over the whole film). Titles creep 1.5 px a second. **The line artwork never moves.**
- Silent: no score, no sound, no voice.

### 4. Look (light theme)

**Frame, 1200 x 1600 (LinkedIn Single), 60 fps:**
- Ground: a linear gradient, 160 degrees, white `#FFFFFF`, then `#F5F8FD` at 45%, then Mist `#E0E7F5`.
- Photo: the article's hero photo, `cover`, centred at 58% 50%, at **16% opacity**. No blur, filter or recolour, because photos may show real people.
- Line artwork: the brand's wave lines as **vector paths** (Appendix C, 36 lines on a 1124 x 656 artboard), 1 px non-scaling stroke, with a radial ink from `#0D29F4` at 50% opacity near the loop corner out to `#66BAF2` at 12%. Bottom right as drawn, scaled 1.0712 to the slide's corner. **Top right: the same artwork mirrored top to bottom** (scale 1.378, -1.122), faded out softly towards the left and down with a mask, and at **50% opacity**. Never a PNG, never animated. See Appendix B.
- Logo: the brand's **Midnight** logo, 54 px tall, top 95 px, left 90 px.
- Page counter top right ("01 / 07", Titillium Light 26 px, 0.14em) with dots below; the current dot is a Sapphire pill that widens as the slide arrives.
- Next arrow (every slide but the last): an 84 px circle, 1.5 px Sapphire outline, right 90 px, bottom 46 px, nudging gently.
- URL bottom left (Titillium Light 20 px, 0.28em tracking, capitals), and a 10 px gradient stripe along the bottom edge.

**Colours:** ground `#F5F8FD`, Midnight `#062955` for type, Sapphire `#1E5BB5` for accents, numerals, rules, outlines and the CTA, Electric `#03D4FF` only in the strip or as a touch, white cards. Electric is too faint for type on the light ground.

**Type:**
- **Titillium Web only for titles and headings**: slide titles (Light, 96 to 100 px), the big step numerals (Light 230 px), the hook visual's display figures, a closing question, pills, chips, panel labels, the page counter and the URL.
- **Open Sans Regular for all body text**: the line under a title (36 px), sentence cards (42 px), list items (40 to 50 px), panel text (34 px), steps (38 px). Open Sans sets wider than Titillium, so body sizes sit lower than title sizes.
- Fonts are uploaded as assets (Master Brand System `project/fonts/`: TitilliumWeb-Light, TitilliumWeb-Bold, OpenSans-Regular, OpenSans-Bold) and named in `scenes.json` `fonts` as Titillium Web and Open Sans for the fallback.

**Components:**
- **Pills:** capitals, Titillium Bold 22 px, 0.16em tracking, fully rounded, **3 px stroke, and the label colour is the same as the stroke** (Sapphire). The `NEWS`/`BLOG` type pill uses green `#2A7D00` for both stroke and label. Status chips inside visuals follow the same rule (a neutral chip: Midnight at 60% for both; an active chip: Sapphire for both, or solid Sapphire with white text once it is switched on).
- **Card lists** (sentence cards, task rows): **fully rounded containers** (`border-radius:999px`), white at 86%, 1.5 px Sapphire outline at 30%, soft Midnight-tinted shadow, with enough side padding that text and icons clear the curve.
- **Check marks:** on the last two slides (the final step and the close) use the brand library check icon, `icon-check-tick.png` (green tick on a pale green disc, Graphics Generator or Master Brand System `project/assets/icons/`). Never a drawn tick there.
- **Big numerals** for steps: Sapphire Titillium Light 230 px beside the title (`.kn-head`, `.kn-big`).
- **CTA:** `READ THE FULL ARTICLE` (or the article's own call), Open Sans Bold 28 px, 0.1em, white on solid Sapphire, fully rounded, soft Azure glow `#479FF8` that breathes; bottom 165 px, left 90 px on the last slide.
- Visuals for steps are drawn in the brand palette in SVG and CSS: plain, exact, no illustrations of people, no invented logos or screens of real products. When the article is about software of ours, rebuild its screens from the tokens instead.

### 5. Brands

Only the logo, URL and bottom stripe change between brands.

| Brand | Logo asset (Master Brand System `project/assets/logos/`) | URL | Bottom stripe |
|---|---|---|---|
| TrustFlight | `trustflight-logo-horizontal-midnight.svg` | TRUSTFLIGHT.COM | Sapphire `#1E5BB5` to Electric `#03D4FF` |
| Kenyon | `kenyon-logo-midnight.svg` | KENYONINTERNATIONAL.COM | **Purple `#AA23CC` to sky `#5BC5F6` (Kenyon only)** |
| Baines Simmons | `baines-logo-midnight.svg` | BAINESSIMMONS.COM | Sapphire `#1E5BB5` to Electric `#03D4FF` |
| Redline | `redline-logo-midnight.svg` | TRUSTREDLINE.COM | Sapphire `#1E5BB5` to Electric `#03D4FF` |

The purple stripe is for Kenyon alone. Never use it on another brand.

### 6. Build

Make it with the Motion artifact type (https://claude.ai/artifact/S4skLPbN9WeoFmuiTfaEFy) and follow its own instructions throughout (SKILL.md, rough-cut.md, finalize.md, motion.md, film-api.md, design-systems.md), with these settled:

1. **Create** the film with the Motion type and the title `Carousel - <Brand> - <Article short title>`.
2. **Copy assets** into the film, one call per source: from the Master Brand System (https://claude.ai/artifact/3TSvubnBz4WCsS1xD7o3b9) the brand's Midnight logo, `project/fonts/TitilliumWeb-Light.woff2`, `TitilliumWeb-Bold.woff2`, `OpenSans-Regular.woff2`, `OpenSans-Bold.woff2` and `project/assets/icons/icon-check-tick.png`. Upload the hero photo (resize to about 1700 px tall, JPEG quality 80, no metadata) as `hero.jpg`. Write an `assets/<name>` document for each (`ref`, `mime`, and `w`/`h` for images).
3. **First batch:** `film/meta`, `modules/scenes.json` (stage rough, the slide list, `"width":1200,"height":1600`, `"background":"#F5F8FD"`, palette `["#F5F8FD","#1E5BB5","#062955","#03D4FF"]`, the fonts), `modules/base.css` from Appendix A with `__STRIP_A__`/`__STRIP_B__` set from the brand table, and `film/script` `window.CUT = kit.scenes();`.
4. **Frame batch:** `modules/shared.js` from Appendix B with `__SLIDES__` (slide count), `__LOGO__` (the logo asset name) and `__URL__` filled in, and `modules/lines.json` (`kind` json) with the text of Appendix C.
5. **Scenes**, one `set` each, in order: `W.frame(kit, index, '<div class="kn-count">0n / 0N</div>', inner, arrow)` builds each slide (arrow false on the last), `W.bind(kit)` binds it, `W.tick(kit, this.o, t, enter, exit)` runs the swipe (enter false on the first, exit false on the last), `W.rise(...)` brings items in. Each line of words is one whole string literal in its own element.
6. **Finish:** `scenes.json` with `"stage":"final"`. No score.

### 7. Deliver

Give the film's link and say in one or two lines: Export on the film's page saves an MP4 or GIF; the film is private until shared; what was assumed (the photo's licence for social use, any wording that is a summary rather than the article's own). Offer the LinkedIn caption: 50 to 150 words, up to five hashtags, only the five set emoji (📅 date, 🔹 list item, 📍 venue, 👉 read more, ✏️ get in touch), a link to the article.

### 8. Lessons from review (do not repeat these)

- A carousel of separate cards with no bridge reads as a list, not a story: keep the problem, bridge, steps, close order and the numbered steps that match the bridge.
- Too many words per slide: viewers could not read along. Keep to the word limits and stagger arrivals early.
- The dark blog plate was replaced by the light theme; the photo at 16% sits over the light ground.
- Line artwork must be sharp vectors and static, with the top-right set mirrored and at 50%.
- Titillium on body copy was rejected: body is Open Sans.
- Pills with thin strokes, or with a label colour different from the stroke, were rejected.
- Square-cornered sentence cards on the problem and task slides were rejected: fully rounded.
- Hand-drawn ticks on the last two slides were rejected: brand library check icon.

### Appendix A: `modules/base.css`

Replace `__STRIP_A__` and `__STRIP_B__` with the brand's stripe colours from section 5.

```css
#stage { --ground:#F5F8FD; --main:#1E5BB5; --second:#062955; --accent:#03D4FF; --night:#FFFFFF; --mist:#E0E7F5; --lime:#6FB800; --leaf:#479FF8; --glow:#479FF8; --strip-a:__STRIP_A__; --strip-b:__STRIP_B__; color:var(--second); font-synthesis:style; font-family:"OpenSans-Regular", var(--sans, system-ui, sans-serif) }
.ground { position:absolute; inset:0; background:var(--ground); overflow:hidden }
.words { position:absolute; margin:0; display:flex; flex-direction:column; gap:28px } .words > * { margin:0 }
.line { font-family:"TitilliumWeb-Light", var(--display, var(--sans, system-ui, sans-serif)); font-weight:300; font-size:92px; line-height:1.08; color:var(--second) }
.sub { font-size:34px; line-height:1.45; color:color-mix(in srgb, var(--second) 88%, transparent) }
.kn-plate { position:absolute; inset:-2px; background:linear-gradient(160deg, var(--night) 0%, var(--ground) 45%, var(--mist) 100%); transform-origin:30% 40% }
.kn-logo { position:absolute; top:95px; left:90px; height:54px; width:auto; display:block }
.kn-pager { position:absolute; top:92px; right:90px; display:flex; flex-direction:column; align-items:flex-end; gap:14px }
.kn-count { font-family:"TitilliumWeb-Light", var(--display, var(--sans, system-ui, sans-serif)); font-size:26px; letter-spacing:0.14em; color:color-mix(in srgb, var(--second) 85%, transparent) }
.kn-dots { display:flex; gap:10px; align-items:center } .kn-dot { display:block; width:10px; height:10px; border-radius:99px; background:color-mix(in srgb, var(--second) 25%, transparent) } .kn-dot.on { background:var(--main) }
.kn-slide { position:absolute; inset:0 }
.kn-url { position:absolute; left:90px; bottom:70px; font-family:"TitilliumWeb-Light", var(--display, var(--sans, system-ui, sans-serif)); font-size:20px; letter-spacing:0.28em; color:var(--second); white-space:nowrap }
.kn-strip { position:absolute; left:0; bottom:0; width:100%; height:10px; background:linear-gradient(90deg, var(--strip-a) 0%, var(--strip-b) 100%) }
.kn-next { position:absolute; right:90px; bottom:46px; width:84px; height:84px; border-radius:99px; border:1.5px solid var(--main); display:flex; align-items:center; justify-content:center; background:color-mix(in srgb, var(--night) 80%, transparent) }
.kn-next svg { width:34px; height:34px; fill:none; stroke:var(--second); stroke-width:3; stroke-linecap:round; stroke-linejoin:round }
.kn-pills { display:flex; gap:14px; flex-wrap:wrap; align-items:center }
.kn-pill { font-family:"TitilliumWeb-Bold", var(--display, var(--sans, system-ui, sans-serif)); font-weight:700; font-size:22px; letter-spacing:0.16em; text-transform:uppercase; color:var(--main); white-space:nowrap; background:color-mix(in srgb, var(--night) 88%, transparent); border:3px solid var(--main); border-radius:99px; padding:13px 30px }
.kn-pill.type { font-family:"TitilliumWeb-Bold", var(--display, var(--sans, system-ui, sans-serif)); font-weight:700; letter-spacing:0.14em; color:#2A7D00; border-color:#2A7D00; background:color-mix(in srgb, var(--night) 80%, transparent) }
.kn-eyebrow { font-family:"TitilliumWeb-Bold", var(--display, var(--sans, system-ui, sans-serif)); font-weight:700; font-size:36px; letter-spacing:0.06em; text-transform:uppercase; color:var(--main) }
.kn-body { font-family:"OpenSans-Regular", var(--sans, system-ui, sans-serif); font-size:32px; line-height:1.45; color:color-mix(in srgb, var(--second) 90%, transparent) }
.kn-strong { font-family:"OpenSans-Bold", var(--sans, system-ui, sans-serif); font-weight:700 }
.kn-card { background:color-mix(in srgb, var(--night) 86%, transparent); border:1.5px solid color-mix(in srgb, var(--main) 30%, transparent); border-radius:20px; padding:28px 34px; box-shadow:0 18px 40px color-mix(in srgb, var(--second) 12%, transparent) }
.kn-cta { font-family:"OpenSans-Bold", var(--sans, system-ui, sans-serif); font-weight:700; font-size:28px; letter-spacing:0.1em; color:var(--night); white-space:nowrap; background:var(--main); border:1px solid var(--main); border-radius:100px; padding:34px 60px; box-shadow:0 0 60px 14px color-mix(in srgb, var(--glow) 45%, transparent) }
.kn-head { display:flex; align-items:center; gap:40px }
.kn-big { flex:0 0 auto; font-family:"TitilliumWeb-Light", var(--display, var(--sans, system-ui, sans-serif)); font-weight:300; font-size:230px; line-height:0.8; color:var(--main) }
.kn-lead { font-family:"OpenSans-Regular", var(--sans, system-ui, sans-serif); font-weight:400; font-size:36px; line-height:1.4; color:color-mix(in srgb, var(--second) 88%, transparent) }
```

### Appendix B: `modules/shared.js`

Replace `__SLIDES__` (slide count), `__LOGO__` (the logo asset's name, e.g. `kenyon-logo-midnight.svg`) and `__URL__` (e.g. `KENYONINTERNATIONAL.COM`).

```js
// Carousel furniture, light theme: a pale brand ground, the article photo at low opacity, the brand line artwork as vectors
// (bottom right, and mirrored top right at 50%), Midnight logo, page counter, URL and strip stay put; only the slide swipes.
// Placeholders filled per film: __SLIDES__ (number of slides), __LOGO__ (asset name of the brand's Midnight logo),
// __URL__ (the brand URL in capitals). Nothing else changes between brands.
window.W = {
  N: __SLIDES__,
  // The line artwork, vector paths in lines.json (drawn on a 1124 x 656 artboard, the loop in its bottom-right corner).
  // Bottom right as supplied; top right mirrored top to bottom, faded out softly and at 50% opacity. The lines never move.
  waves(kit, idx) {
    const id = 'kn' + idx;
    const paths = kit.json('lines.json').map((d) => '<path d="' + d + '" vector-effect="non-scaling-stroke"/>').join('');
    const stop = (o, c, a) => '<stop offset="' + o + '" style="stop-color:' + c + ';stop-opacity:' + a + '"/>';
    const ink = '<radialGradient id="' + id + '-lg" gradientUnits="userSpaceOnUse" cx="1124" cy="656" r="1150">' +
      stop(0, '#0D29F4', 0.5) + stop(0.08, '#1030F4', 0.48) + stop(0.24, '#2956F3', 0.38) + stop(0.46, '#569FF3', 0.2) + stop(0.7, '#66B8F2', 0.13) + stop(1, '#66BAF2', 0.12) + '</radialGradient>';
    const fade = '<radialGradient id="' + id + '-lf" gradientUnits="userSpaceOnUse" cx="1200" cy="0" r="1" gradientTransform="translate(1200 0) scale(820 430) translate(-1200 0)">' +
      stop(0, '#FFFFFF', 1) + stop(0.55, '#FFFFFF', 1) + stop(1, '#000000', 1) + '</radialGradient>' +
      '<mask id="' + id + '-lm" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1600"><rect width="1200" height="1600" fill="url(#' + id + '-lf)"/></mask>';
    const g = (tf) => '<g transform="' + tf + '" style="fill:none;stroke:url(#' + id + '-lg);stroke-width:1">' + paths + '</g>';
    return '<svg class="kn-lines" viewBox="0 0 1200 1600" style="position:absolute;inset:0;width:100%;height:100%;overflow:hidden"><defs>' + ink + fade + '</defs>' +
      '<g class="kn-lines-b">' + g('translate(1202 1602) scale(1.0712) translate(-1124 -656)') + '</g>' +
      '<g class="kn-lines-t" mask="url(#' + id + '-lm)" style="opacity:0.5">' + g('translate(1202 -2) scale(1.378 -1.122) translate(-1124 -656)') + '</g></svg>';
  },
  // count and inner are written by the scene, so every line of words stays one literal there.
  frame(kit, idx, count, inner, arrow) {
    const dots = Array.from({ length: W.N }, (_, i) => '<i class="kn-dot' + (i === idx ? ' on' : '') + '"></i>').join('');
    return '<div class="ground"><div class="kn-plate"></div>' +
      '<div class="kn-photo" style="position:absolute;inset:-2px;background-size:cover;background-position:58% 50%;opacity:0.16;transform-origin:60% 50%"></div>' +
      W.waves(kit, idx) +
      '<img class="kn-logo" alt="">' +
      '<div class="kn-pager">' + count + '<div class="kn-dots">' + dots + '</div></div>' +
      '<div class="kn-slide">' + inner + '</div>' +
      (arrow ? '<div class="kn-next"><svg viewBox="0 0 34 34"><path d="M7 17 H26 M18 9 L26 17 L18 25"/></svg></div>' : '') +
      '<div class="kn-url">__URL__</div><div class="kn-strip"></div></div>';
  },
  bind(kit) {
    const q = (s) => kit.stage.querySelector(s);
    const o = { plate: q('.kn-plate'), photo: q('.kn-photo'), slide: q('.kn-slide'), dot: q('.kn-dot.on'), next: q('.kn-next') };
    if (kit.assets.has('hero.jpg')) o.photo.style.backgroundImage = 'url(' + kit.assets.url('hero.jpg') + ')';
    q('.kn-logo').src = kit.assets.url('__LOGO__');
    return o;
  },
  // The photo drifts on the film's own clock, so the cut between slides is invisible behind the swipe.
  tick(kit, o, t, enter, exit) {
    const g = kit.start + t;
    o.plate.style.transform = 'scale(' + (1.03 + 0.05 * g / 50).toFixed(4) + ')';
    o.photo.style.transform = 'scale(' + (1.04 + 0.08 * g / 50).toFixed(4) + ') translate(' + (-0.8 * g).toFixed(2) + 'px,0px)';
    let x = 0;
    if (enter) x = (1 - kit.eo(kit.seg(t, 0, 0.6))) * 1200;
    if (exit) x -= kit.ei(kit.seg(t, kit.dur - 0.4, kit.dur)) * 1200;
    o.slide.style.transform = 'translateX(' + x.toFixed(1) + 'px)';
    o.dot.style.width = (enter ? 10 + 24 * kit.eo(kit.seg(t, 0.15, 0.65)) : 34).toFixed(1) + 'px';
    if (o.next) o.next.style.transform = 'translateX(' + (5 * Math.sin(t * 2.4)).toFixed(2) + 'px)';
  },
  // Words arrive from the right, the way the slides travel.
  rise(kit, el, t, t0, dx) {
    const p = kit.eo(kit.seg(t, t0, t0 + 0.5));
    el.style.opacity = p.toFixed(3);
    el.style.transform = 'translateX(' + ((1 - p) * (dx || 30)).toFixed(1) + 'px)';
  },
};
```

### Appendix C: `modules/lines.json`

The brand wave lines as vector paths (36 lines, 1124 x 656 artboard, loop in the bottom-right corner). Store this text, unchanged, as the `text` of `modules/lines.json` (`kind` json).

```json
["M0.4 654.4C55.0 407.9 405.6 99.2 611.8 288.1C738.1 396.2 931.1 259.3 1122.7 1.7","M30.9 654.4C84.4 413.3 425.7 114.3 625.7 297.7C749.4 402.8 937.4 268.6 1122.7 20.1","M61.4 654.4C113.9 418.6 445.8 129.3 639.6 307.3C760.6 409.4 943.6 277.8 1122.8 38.5","M91.9 654.4C143.3 424.0 465.9 144.4 653.4 316.9C771.9 416.0 949.8 287.1 1122.8 56.9","M122.4 654.4C172.7 429.4 486.0 159.4 667.3 326.5C783.2 422.6 956.0 296.4 1122.8 75.3","M152.9 654.4C202.1 434.7 506.1 174.5 681.2 336.1C794.4 429.2 962.2 305.7 1122.9 93.8","M183.3 654.3C231.6 440.1 526.2 189.5 695.1 345.7C805.7 435.8 968.4 315.0 1122.9 112.2","M213.8 654.3C261.0 445.4 546.3 204.6 709.0 355.3C817.0 442.4 974.7 324.3 1122.9 130.6","M244.3 654.3C290.4 450.8 566.4 219.6 722.8 364.9C828.3 448.9 980.9 333.6 1123.0 149.0","M274.8 654.3C319.9 456.1 586.5 234.7 736.7 374.5C839.5 455.5 987.1 342.8 1123.0 167.4","M305.3 654.3C349.3 461.5 606.6 249.7 750.6 384.1C850.8 462.1 993.3 352.1 1123.0 185.8","M335.8 654.3C378.7 466.9 626.7 264.8 764.5 393.7C862.1 468.7 999.5 361.4 1123.1 204.3","M366.3 654.3C408.2 472.2 646.8 279.8 778.4 403.3C873.3 475.3 1005.7 370.7 1123.1 222.7","M396.8 654.2C437.6 477.6 666.9 294.9 792.2 412.9C884.6 481.9 1012.0 380.0 1123.2 241.1","M427.3 654.2C467.0 482.9 687.0 309.9 806.1 422.5C895.9 488.5 1018.2 389.3 1123.2 259.5","M457.8 654.2C496.5 488.3 707.1 325.0 820.0 432.1C907.1 495.1 1024.4 398.6 1123.2 277.9","M488.3 654.2C525.9 493.6 727.2 340.0 833.9 441.7C918.4 501.7 1030.6 407.8 1123.3 296.4","M518.8 654.2C555.3 499.0 747.3 355.1 847.8 451.3C929.7 508.3 1036.8 417.1 1123.3 314.8","M549.3 654.2C584.8 504.4 767.4 370.1 861.7 460.9C940.9 514.8 1043.0 426.4 1123.3 333.2","M579.8 654.1C614.2 509.7 787.5 385.2 875.5 470.5C952.2 521.4 1049.3 435.7 1123.4 351.6","M610.3 654.1C643.6 515.1 807.6 400.2 889.4 480.1C963.5 528.0 1055.5 445.0 1123.4 370.0","M640.8 654.1C673.0 520.4 827.7 415.3 903.3 489.7C974.7 534.6 1061.7 454.3 1123.4 388.5","M671.2 654.1C702.5 525.8 847.8 430.3 917.2 499.3C986.0 541.2 1067.9 463.6 1123.5 406.9","M701.7 654.1C731.9 531.1 867.9 445.4 931.1 508.9C997.3 547.8 1074.1 472.8 1123.5 425.3","M732.2 654.1C761.3 536.5 888.0 460.4 944.9 518.5C1008.6 554.4 1080.3 482.1 1123.6 443.7","M762.7 654.1C790.8 541.9 908.1 475.5 958.8 528.1C1019.8 561.0 1086.6 491.4 1123.6 462.1","M793.2 654.0C820.2 547.2 928.2 490.5 972.7 537.7C1031.1 567.6 1092.8 500.7 1123.6 480.6","M823.6 657.0C823.9 655.4 824.8 650.5 825.6 647.3C826.4 644.1 827.4 640.9 828.4 637.7C829.4 634.6 830.6 631.4 831.8 628.4C833.0 625.3 834.4 622.3 835.8 619.3C837.3 616.3 838.8 613.3 840.4 610.4C842.1 607.6 843.8 604.7 845.6 601.9C847.4 599.1 849.2 596.4 851.2 593.7C853.1 591.0 855.1 588.4 857.2 585.8C859.3 583.2 861.4 580.6 863.6 578.2C865.8 575.7 868.1 573.3 870.4 570.9C872.8 568.5 875.2 566.2 877.6 564.0C880.1 561.8 882.6 559.6 885.2 557.6C887.8 555.5 890.4 553.5 893.2 551.6C895.9 549.7 898.7 547.9 901.5 546.2C904.4 544.5 907.3 543.0 910.3 541.5C913.3 540.1 916.4 538.8 919.5 537.6C922.6 536.5 925.8 535.5 929.0 534.7C932.2 533.9 935.5 533.2 938.8 532.9C942.0 532.6 945.4 532.6 948.7 532.9C952.0 533.2 955.3 533.9 958.5 534.6C961.7 535.4 964.8 536.5 968.0 537.6C971.1 538.7 974.2 540.0 977.3 541.2C980.4 542.4 983.4 543.7 986.5 544.9C989.6 546.2 992.6 547.4 995.8 548.5C998.9 549.6 1002.1 550.6 1005.3 551.4C1008.5 552.2 1011.8 552.8 1015.1 553.1C1018.4 553.4 1021.7 553.4 1025.0 553.2C1028.3 552.9 1031.6 552.4 1034.9 551.6C1038.1 550.9 1041.3 549.9 1044.4 548.8C1047.5 547.8 1050.6 546.5 1053.6 545.1C1056.7 543.8 1059.6 542.3 1062.6 540.8C1065.5 539.2 1068.4 537.6 1071.3 535.9C1074.1 534.2 1077.0 532.5 1079.7 530.7C1082.5 528.9 1085.3 527.0 1088.0 525.2C1090.8 523.3 1093.5 521.4 1096.2 519.4C1098.9 517.5 1101.6 515.6 1104.2 513.6C1106.9 511.7 1109.6 509.7 1112.3 507.7C1115.0 505.8 1117.7 503.8 1120.4 501.9C1123.1 500.0 1127.2 497.2 1128.5 496.2","M854.3 656.4C854.6 654.7 855.5 649.9 856.2 646.7C857.0 643.5 857.9 640.3 859.0 637.2C860.0 634.1 861.2 631.0 862.5 628.0C863.7 624.9 865.1 621.9 866.6 619.0C868.1 616.1 869.7 613.2 871.4 610.4C873.1 607.5 874.9 604.8 876.8 602.1C878.6 599.3 880.6 596.7 882.6 594.1C884.6 591.5 886.7 588.9 888.9 586.5C891.0 584.0 893.2 581.5 895.5 579.2C897.8 576.8 900.2 574.5 902.6 572.3C905.1 570.1 907.6 567.9 910.1 565.9C912.7 563.8 915.3 561.8 918.1 560.0C920.8 558.2 923.6 556.4 926.5 554.8C929.3 553.2 932.3 551.7 935.3 550.4C938.3 549.0 941.4 547.8 944.5 546.8C947.6 545.9 950.9 545.0 954.1 544.6C957.3 544.1 960.7 544.0 964.0 544.1C967.2 544.3 970.5 544.9 973.7 545.6C976.9 546.3 980.1 547.3 983.2 548.3C986.4 549.3 989.4 550.4 992.5 551.5C995.6 552.7 998.7 553.9 1001.8 555.0C1004.9 556.1 1008.0 557.2 1011.2 558.1C1014.3 559.0 1017.5 560.0 1020.7 560.5C1024.0 561.1 1027.3 561.6 1030.5 561.7C1033.8 561.8 1037.1 561.5 1040.4 561.1C1043.6 560.6 1046.9 559.9 1050.0 559.0C1053.2 558.2 1056.3 557.1 1059.4 555.9C1062.5 554.7 1065.5 553.4 1068.4 551.9C1071.4 550.5 1074.3 549.0 1077.2 547.4C1080.1 545.8 1082.9 544.0 1085.7 542.3C1088.5 540.6 1091.2 538.7 1094.0 536.9C1096.7 535.1 1099.4 533.2 1102.2 531.4C1104.9 529.6 1107.7 527.8 1110.6 526.2C1113.5 524.7 1116.4 523.1 1119.4 521.9C1122.5 520.7 1127.3 519.4 1128.9 518.9","M884.8 656.3C885.1 654.7 885.9 649.9 886.7 646.7C887.5 643.5 888.4 640.3 889.5 637.2C890.6 634.1 891.8 631.0 893.1 628.0C894.4 625.0 895.9 622.1 897.4 619.2C899.0 616.3 900.6 613.4 902.4 610.7C904.1 607.9 906.0 605.2 908.0 602.5C909.9 599.9 911.9 597.3 914.0 594.7C916.1 592.2 918.3 589.7 920.5 587.3C922.8 584.9 925.1 582.6 927.5 580.4C929.9 578.1 932.4 576.0 935.0 573.9C937.5 571.9 940.2 569.9 942.9 568.1C945.7 566.3 948.5 564.6 951.4 563.1C954.4 561.6 957.4 560.2 960.5 559.1C963.5 558.0 966.7 557.0 969.9 556.4C973.1 555.8 976.5 555.5 979.7 555.6C983.0 555.7 986.3 556.2 989.5 556.8C992.7 557.4 995.9 558.3 999.1 559.2C1002.2 560.1 1005.3 561.2 1008.5 562.3C1011.6 563.3 1014.7 564.4 1017.8 565.4C1020.9 566.4 1024.1 567.4 1027.3 568.2C1030.5 568.9 1033.7 569.6 1037.0 570.0C1040.2 570.3 1043.6 570.4 1046.8 570.2C1050.1 570.0 1053.4 569.4 1056.6 568.7C1059.8 568.0 1062.9 567.0 1066.0 565.9C1069.1 564.8 1072.1 563.5 1075.1 562.1C1078.1 560.8 1081.0 559.2 1083.9 557.7C1086.8 556.2 1089.7 554.5 1092.6 553.0C1095.5 551.4 1098.3 549.8 1101.3 548.3C1104.2 546.7 1107.1 545.2 1110.1 543.9C1113.1 542.5 1116.1 541.2 1119.2 540.2C1122.3 539.1 1127.1 538.0 1128.7 537.5","M915.4 655.6C915.7 654.0 916.5 649.1 917.3 645.9C918.1 642.7 919.1 639.5 920.2 636.4C921.3 633.3 922.6 630.2 924.0 627.2C925.4 624.2 927.0 621.3 928.7 618.4C930.3 615.5 932.1 612.7 934.0 610.0C935.9 607.3 937.9 604.6 940.0 602.1C942.0 599.5 944.2 596.9 946.5 594.5C948.7 592.1 951.0 589.7 953.5 587.5C955.9 585.2 958.5 583.1 961.1 581.1C963.7 579.1 966.5 577.2 969.3 575.5C972.1 573.8 975.1 572.2 978.1 570.9C981.2 569.7 984.4 568.5 987.6 567.9C990.8 567.2 994.2 567.0 997.5 567.1C1000.8 567.2 1004.1 567.8 1007.3 568.4C1010.6 569.0 1013.8 569.9 1017.0 570.8C1020.2 571.6 1023.3 572.6 1026.5 573.6C1029.7 574.5 1032.9 575.4 1036.1 576.2C1039.3 576.9 1042.6 577.7 1045.9 578.1C1049.2 578.5 1052.5 578.6 1055.8 578.6C1059.1 578.5 1062.4 578.1 1065.7 577.5C1068.9 577.0 1072.2 576.1 1075.4 575.2C1078.5 574.3 1081.7 573.1 1084.7 571.9C1087.8 570.7 1090.8 569.3 1093.8 567.8C1096.8 566.4 1099.7 564.9 1102.7 563.3C1105.6 561.8 1108.5 560.1 1111.4 558.5C1114.3 556.9 1117.2 555.2 1120.0 553.6C1122.9 552.0 1127.3 549.6 1128.8 548.8","M946.1 654.8C946.4 653.2 947.2 648.5 948.0 645.4C948.8 642.3 949.8 639.2 950.9 636.2C952.0 633.2 953.3 630.3 954.7 627.4C956.1 624.5 957.6 621.7 959.3 619.0C960.9 616.3 962.7 613.6 964.6 611.0C966.5 608.4 968.5 605.9 970.6 603.5C972.7 601.1 974.9 598.8 977.3 596.6C979.6 594.5 982.1 592.4 984.6 590.5C987.2 588.5 989.8 586.7 992.6 585.1C995.4 583.5 998.2 582.0 1001.2 580.9C1004.2 579.7 1007.3 578.7 1010.4 578.2C1013.5 577.7 1016.8 577.6 1020.0 577.8C1023.1 578.0 1026.3 578.6 1029.5 579.2C1032.6 579.8 1035.7 580.7 1038.8 581.5C1041.9 582.4 1044.9 583.3 1048.0 584.1C1051.1 584.9 1054.2 585.7 1057.4 586.3C1060.5 586.9 1063.7 587.3 1066.9 587.4C1070.1 587.5 1073.3 587.3 1076.5 586.9C1079.6 586.5 1082.8 585.7 1085.8 584.8C1088.9 583.9 1091.9 582.7 1094.8 581.5C1097.8 580.3 1100.7 578.9 1103.5 577.5C1106.4 576.0 1109.2 574.5 1112.0 573.0C1114.8 571.4 1117.6 569.8 1120.4 568.3C1123.2 566.8 1127.4 564.5 1128.8 563.7","M976.6 654.6C976.9 653.0 977.7 648.3 978.5 645.2C979.3 642.1 980.3 639.0 981.5 636.1C982.6 633.1 984.0 630.2 985.5 627.4C987.0 624.5 988.6 621.8 990.4 619.1C992.1 616.4 994.0 613.8 996.1 611.4C998.1 608.9 1000.2 606.5 1002.5 604.3C1004.8 602.0 1007.2 599.9 1009.8 598.1C1012.4 596.2 1015.2 594.5 1018.1 593.2C1021.0 591.9 1024.1 590.8 1027.2 590.2C1030.3 589.6 1033.6 589.4 1036.7 589.5C1039.9 589.5 1043.1 590.0 1046.3 590.4C1049.5 590.9 1052.6 591.6 1055.7 592.2C1058.9 592.8 1062.0 593.5 1065.1 594.1C1068.3 594.6 1071.5 595.2 1074.6 595.6C1077.8 595.9 1081.0 596.1 1084.2 595.9C1087.4 595.8 1090.6 595.4 1093.7 594.8C1096.9 594.2 1100.0 593.3 1103.0 592.2C1106.0 591.1 1108.9 589.8 1111.8 588.4C1114.7 587.0 1117.4 585.4 1120.1 583.7C1122.8 581.9 1126.7 579.1 1128.0 578.2","M1007.2 654.1C1007.5 652.5 1008.2 647.5 1009.0 644.3C1009.9 641.1 1011.0 638.0 1012.3 634.9C1013.6 631.8 1015.2 628.8 1016.8 626.0C1018.5 623.1 1020.4 620.3 1022.4 617.7C1024.5 615.1 1026.8 612.6 1029.3 610.5C1031.8 608.3 1034.6 606.4 1037.6 604.9C1040.5 603.4 1043.7 602.3 1046.9 601.5C1050.1 600.6 1053.4 600.1 1056.7 599.7C1060.0 599.3 1063.4 599.2 1066.7 599.0C1070.0 598.9 1073.4 598.8 1076.7 598.8C1080.0 598.8 1083.4 598.8 1086.7 598.8C1090.0 598.8 1093.4 598.9 1096.7 598.9C1100.0 598.9 1103.3 598.8 1106.7 598.7C1110.0 598.7 1113.3 598.5 1116.7 598.3C1120.0 598.1 1124.9 597.5 1126.6 597.4","M1037.8 653.6C1038.1 652.1 1038.6 647.3 1039.4 644.3C1040.2 641.2 1041.2 638.2 1042.5 635.3C1043.7 632.4 1045.2 629.5 1047.0 626.9C1048.7 624.3 1050.8 621.8 1053.1 619.7C1055.4 617.6 1058.2 615.8 1061.0 614.5C1063.8 613.2 1067.0 612.5 1070.1 611.9C1073.2 611.4 1076.4 611.4 1079.6 611.4C1082.8 611.4 1085.9 611.6 1089.1 611.7C1092.3 611.8 1095.4 612.0 1098.6 612.1C1101.7 612.2 1104.9 612.3 1108.1 612.3C1111.2 612.4 1114.4 612.4 1117.6 612.2C1120.7 612.1 1125.5 611.7 1127.1 611.6","M1069.3 649.6C1069.5 648.1 1069.5 643.4 1070.3 640.5C1071.1 637.6 1072.3 634.7 1074.0 632.2C1075.6 629.7 1077.8 627.3 1080.2 625.5C1082.6 623.7 1085.4 622.2 1088.3 621.3C1091.1 620.4 1094.3 620.0 1097.3 620.3C1100.3 620.5 1103.4 621.5 1106.1 622.8C1108.8 624.1 1111.4 626.0 1113.5 628.1C1115.6 630.2 1117.5 632.8 1118.8 635.5C1120.1 638.2 1120.9 641.3 1121.2 644.3C1121.5 647.2 1120.7 651.8 1120.6 653.4"]
```
