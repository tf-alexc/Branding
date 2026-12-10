# Baines Simmons Course Programme template

The fixed slide template for every Baines Simmons training course presentation. It is built to the Course Design Standard and the European Accessibility Act (EN 301 549, WCAG 2.1 AA).

- **Reference deck (source of truth):** [Baines Simmons Training Slide Template](https://claude.ai/artifact/SHDDkzfHk9VdKeJmHy4EEZ)
- **Companion print piece:** Baines Simmons Workbook template, A4, built from the same brand rules

## When to use it

Use this template, without asking which format, for any request like:

- "generate a Baines Simmons course presentation"
- "create a Baines Simmons training presentation" or "training deck" or "course slides"
- "make the slides for [course name]", for a Baines Simmons course
- "build a delegate presentation" or "trainer deck" for Baines Simmons

That one line is enough. Do not ask about theme, density, colours or layout: those are fixed here.

## Hard rules (never change)

1. **Fonts and text sizes are locked.** Use only the classes and sizes below. Never change a font, weight, size, line height or letter spacing, never add a new text style, and never shrink text to make content fit. If content does not fit, split the slide.
2. **Layouts are locked.** Every slide is a copy of one of the 20 reference layouts below, with only the copy, pictures and placeholders changed. No new layouts, no rearranged elements.
3. **Colours are locked.** Use only the palette below.
4. **The sidebar is on every white slide, always.** It carries the course title, never a tagline or anything else. The cover, module divider, statement, questions and end slides have no sidebar.
5. **No em dashes, British English, sentence case.** Pills are the one exception to sentence case: they are always uppercase.
6. **No title underline, no footer text.** The page number lives in the sidebar only.

## How to build

1. **Format:** create a new artifact from the **Slides** artifact type, 1920 × 1080, with the Master Brand System as its design system.
2. **Start from the reference:** copy `project/deck.css` from the reference deck unchanged, and the `project/slides/<id>.html` files of the layouts you need. Copy the reference's pictures and logos into the new artifact with copy_asset; do not re-upload or redraw them.
3. **Ask only for what you cannot know:**
   - course title
   - course code and version
   - consultant name
   - delivery date
   - module list with start times
   - learning outcomes

   If the user gives only a topic, or is not there to answer, draft the content from the topic and leave the bracketed placeholders, for example `[Consultant name]`. Never invent a real person, regulation reference or statistic.
4. **Sidebar title:** replace the sidebar course title on every white slide with the exact course title from the cover. If the title is over about 40 characters, use an agreed short form.
5. **Order:**
   - cover
   - programme
   - outcomes
   - then, per module: a module divider followed by that module's content and activity slides
   - statement (optional)
   - summary
   - questions
   - feedback
   - end
   - guide (hidden)
6. **Notes and placeholders:** every slide keeps its speaker notes (`<aside>`), updated for the new content. Keep the hidden accessibility guide slide as the last slide.

## Canvas, spacing and sidebar

- **White content slides:** background #FFFFFF, padding `88px 128px 120px 246px`, a flex column with a 36px gap.
- **Sidebar (`.sb`):** 150px wide, white, with a 2px #DDE3EC right border. All parts are centred in the 150px strip.
  - **Logo (`.sb-logo`):** the vertical Baines Simmons logo, 30 × 206px, 72px from the top.
  - **Course title (`.sb-tag`):** rotated to read bottom to top, Titillium Web Light 24px, 0.16em letter spacing, #5A6B88.
  - **Brandmark (`.sb-mark`):** the TrustFlight brandmark, 38px, in pale Midnight #A8B4C4, at top 914px.
  - **Page number (`.sb-num`):** automatic, from the deck counter, so never typed. Titillium Web Light 24px, 0.16em, #5A6B88, at top 964px.
- **Dark slides:** padding 0. Contents are pinned 128px from the left edge (96px on the end slide).

## Colour

| Use | Colour |
|---|---|
| Cover and end slide background | Dark Blue #031022 |
| Module divider, questions, panels on dark | Midnight #062955 |
| Titles on white | Midnight #062955 |
| Body text on white | Graphite #242D41 |
| Pills on white, bullet markers, table header row, angled stripe and panel | Sapphire #1E5BB5 |
| Pills and outlines on dark only | Electric #03D4FF |
| Grey panels | #F1F3F8 |
| Prompt container outline | Midnight at 20% opacity |
| Statement panel over a photo | Midnight at 95% (5% transparency) |
| Status only, always with an icon and a word | Green #007A33 (white text), Amber #F2A900 (Midnight text and outline), Red #C8102E (white text) |

Electric is never used on white. Signal colours are never used on dark slides or for decoration.

## Type (locked)

| Class | Use | Font | Size and weight |
|---|---|---|---|
| `.label` | Eyebrow pill | Titillium Web | 32px Bold, uppercase, 0.08em, 3px outline, Sapphire (Electric on dark) |
| `.title` | Slide title, one line, about 8 words max | Titillium Web | 68px Regular, Midnight |
| `.lead` | Lead-in sentence | Open Sans | 48px Semibold |
| `.body` | Paragraph | Open Sans | 48px Regular |
| `.bullets` | Bullet list, up to 4 to 6 items, one level | Open Sans | 48px; markers Sapphire, text in `<span class="bt">` Graphite |
| `.panel h3` / `.panel p` | Panel heading and text | Titillium Web / Open Sans | 44px Semibold / 40px |
| `.prompt-text` | Discussion prompt | Open Sans | 36px Semibold Midnight |
| `.tbl` | Table text | Open Sans | 36px, Sapphire header row with white text |
| `.source` | Source or workbook reference | Open Sans | 28px |
| `.dark-title` | Cover and questions title | Titillium Web | 100px Regular, white |
| `.section-title` | Module divider title | Titillium Web | 96px Light, white |
| `.dark-body` / `.dark-meta` | Text on dark | Open Sans | 48px / 40px, white |
| Statement | Key message | Titillium Web | 72px Regular, white |
| End slide | "Thank you" | Titillium Web | 110px Light, white at 85% |
| End slide | Boilerplate and contact pills | Open Sans / Titillium Web | 24px (pills Bold, 0.1em) |

The minimum size anywhere is 24px. Never use italics, underlining or all-caps body text. All text is left-aligned.

## Slide library (20 layouts)

| # | id | Layout | Rules |
|---|---|---|---|
| 1 | `cover` | Dark Blue; photo on the right 40% behind an angled cut with a Sapphire stripe; white Baines logo top left; title; meta line | Meta line: `TXXX v1.0 · [Consultant name] · [DD Month YYYY]`. No sidebar. |
| 2 | `programme` | Label, title, then up to 6 grey rows: Midnight number circle, module name 44px, start time 36px | One day per slide for longer courses. |
| 3 | `outcomes` | 60/40: text left, photo right behind the angled cut | Opens "By the end of this course, you will be able to:" with assessable verbs. |
| 4 | `section` | Midnight; Sapphire angled panel on the right; Electric pill "MODULE N"; section title in Light | One per module. The small white logo sits bottom left. |
| 5 | `bullets` | Label, title, lead-in, up to 4 bullets, prompt container | One bold phrase per bullet at most. |
| 6 | `content-image` | Bullets layout in the 60/40 split with a photo | |
| 7 | `comparison` | Two grey panels, each with a heading and 3 bullets | Keep the two sides parallel. |
| 8 | `diagram` | Up to 6 boxes in a row with connectors, 36px Semibold labels | Boxes are solid Midnight or Sapphire, or white with a 3px Midnight outline; 16px corners. |
| 9 | `table` | Up to 6 rows, Sapphire header row | Dense tables go in the workbook. |
| 10 | `status` | Rows of item plus status pill | The pill always has an icon and a word: tick and Effective, ! and Partial, cross and Missing. |
| 11 | `activity` | Grey task panel (2/3) plus two Midnight panels for grouping and time, prompt with the workbook page | |
| 12 | `case-study` | 60/40 with a photo; at most 3 sentences; prompt | Anonymise unless the source is public. |
| 13 | `video` | Midnight video area with captions and running time, plus "Watch for" and "Transcript" panels | Never autoplay. |
| 14 | `knowledge-check` | Question title; options lettered A, B, C in Midnight circles with outlined rows | Reveal the answer by saying it, never by colour. |
| 15 | `statement` | Full-bleed commercial aircraft photo; Midnight panel at 95% with the pill, message, attribution and white logo | |
| 16 | `summary` | Up to 4 takeaways plus a prompt pointing to the workbook action page | |
| 17 | `questions` | Midnight, Sapphire angled panel, "Any questions?" | |
| 18 | `feedback` | Lead-in, survey URL as text, course details, QR code on a white panel | URL `smartsurvey.co.uk/s/QualityMonitoring` always shown as text. |
| 19 | `copyright` (end) | Brand presentation template end page: Dark Blue; "[Course title]" pill; "Thank you"; white Baines logo; boilerplate; email pill; website pill and LinkedIn circle | Baines Simmons only, no footer, no sidebar. |
| 20 | `guide` | Hidden EAA accessibility checklist | Delete before delivery. |

Content slides 5 to 16 can repeat as often as the course needs. Slide titles must be unique across the deck.

## Prompt container

The prompt sits at the bottom of the content area: a 72px Midnight circle with a white icon, then the prompt text. It is wrapped in an outlined container: 2px Midnight at 20%, 24px radius, no fill.

## Imagery

- **Photos:** commercial aviation only: commercial aircraft, maintenance, flight deck, people at work. Never mountains, landscapes or AI-generated stock. Background photos only ever show commercial aircraft.
- **Placement:** photos sit only in the right 40% behind the angled cut, or full-bleed under a 95% Midnight panel. Text never sits directly on a photo.
- **Alt text:** every meaningful photo has alt text. Decorative ones have `alt=""`.

## Accessibility (European Accessibility Act)

- **Text and contrast:** text is 24px or larger and contrast is at least 4.5:1. Colour never carries meaning alone: add a word, letter or icon.
- **Motion and video:** fade transitions only, no auto-advance, nothing that flashes. Captions and a transcript for every video.
- **QR codes:** always shown with the web address as text.
- **Titles and reading order:** a unique title on every slide, and a logical reading order.
- **Speaker notes:** they tell the presenter to describe visuals aloud.
- **After export to PowerPoint:** run the PowerPoint Accessibility Checker.
