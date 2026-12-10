# Baines Simmons Workbook: template instructions

Use these instructions every time someone asks Claude to create a Baines Simmons workbook (delegate workbook, course workbook or aide-mémoire). Follow the structure, page types and styles exactly. Change only the course content.

**Master reference:** the 14 template pages, bundled with the baines-simmons-workbook skill in `template/` and kept in the Master Brand System template library at `templates/workbook-baines-simmons/` (shared with the organisation). They are the visual source of truth. Copy their markup, styles and assets; do not redesign. (They were made from the "Example workbook" page of the [Baines Simmons Workbook Page Library](https://claude.ai/artifact/Mei4fzhvyjG9ckuMexeh4C) canvas, which is private to its owner and not needed to build a workbook. Checked on 10 December 2026: all 14 design system pages match the canvas pages apart from the design system changes in section 0, step 5. When the canvas changes, copy its pages here again with those changes, and update the baines-simmons-workbook skill's `template/` pages to match.)

A Baines Simmons workbook is a printed A4 training booklet. It is never a spreadsheet, Excel workbook or Google Sheet.

**Companion presentation:** the [Baines Simmons Training Slide Template](https://claude.ai/artifact/SHDDkzfHk9VdKeJmHy4EEZ) (the Baines Simmons Course Programme template). Its slides are `templates/course-programme-baines-simmons/` in the Master Brand System and its instructions are `assets/docs/templates/course-programme-baines-simmons/PROCESS.md`.

**Build order: slides first, then the workbook.** Write the course presentation first, then build the workbook from the agreed deck. The learning outcomes, module names and slide titles are written once, on the slides, where the outcomes have to fit a two-line bullet, and the workbook copies them word for word. Building the workbook first produces outcomes too long for the slides, which then have to be shortened, so the two documents no longer match.

- Copy the learning outcomes from the deck's learning outcomes slide, in the same order, as LO1, LO2 and so on. Never reword, lengthen, merge or split them in the workbook.
- Copy the module names from the deck's programme slide and module dividers.
- Copy the slide titles, in order, into each module opener's "Follow along" list, and use them as key concept headings.
- Any later change to an outcome, module name or slide title is made on the slides first, then copied here.
- If no deck exists yet, build it first with the course template. If someone asks for the workbook alone, draft the outcomes to the slide limit (one assessable verb, two lines of a slide bullet at most, about 10 words) and say in your reply that the deck should be built and agreed first.

**Hard rule: same structure as the template.** Every workbook has exactly the structure of the template's "Example workbook" page: the same page types, in the same order, built from the same page files. Never add a page type, layout, container, column split, heading level or decoration the template does not have, and never drop or reorder elements inside a page. Only the course content (text, table rows, list items, questions, the cover photo) changes. Section 0 says how.

---

## 0. Build method: copy the template pages, never rebuild them

The template pages live in the Master Brand System template library at `templates/workbook-baines-simmons/Page01.dc.html` to `Page14.dc.html` (with `support.js` and `assets/cover-photo.jpg`). They are the master canvas's "Example workbook" pages, already set up for the design system: fonts from `styles.css`, logos from `assets/logos/`, writing lines in `#DCE1E9`. Build every page by copying its template page, then replacing the text. Never write a page from scratch or from the descriptions in this document; sections 4 to 6 describe what the template files already contain, so you can check the result against them.

| Order | Design system page (`templates/workbook-baines-simmons/`) | Master canvas file | Canvas title | Copies in a workbook |
|---|---|---|---|---|
| 01 | `Page01.dc.html` | `Main.dc.html` | Cover | 1 |
| 02 | `Page02.dc.html` | `HowToUse.dc.html` | How to use this workbook | 1 |
| 03 | `Page03.dc.html` | `Glance.dc.html` | Course at a glance | 1 |
| 04 | `Page04.dc.html` | `ModuleOpener.dc.html` | Module opener | 1 per module |
| 05 | `Page05.dc.html` | `KeyConcept.dc.html` | Key concept with notes | 1 per key concept or slide |
| 06 | `Page06.dc.html` | `Activity.dc.html` | Structured activity | 1 per activity (Facilitated) |
| 07 | `Page07.dc.html` | `CaseStudy.dc.html` | Case study | 1 per case (Facilitated) |
| 08 | `Page08.dc.html` | `KnowledgeCheck.dc.html` | Knowledge check | 1 per module (Facilitated) |
| 09 | `Page09.dc.html` | `QuickRef.dc.html` | Quick reference | 1 per module (Aide-mémoire) |
| 10 | `Page10.dc.html` | `Summary.dc.html` | Module summary | 1 per module |
| 11 | `Page11.dc.html` | `ActionPlan.dc.html` | Back-at-work action plan | 1 |
| 12 | `Page12.dc.html` | `Glossary.dc.html` | Glossary and next steps | 1 |
| 13 | `Page13.dc.html` | `About.dc.html` | Copyright and currency (About this workbook) | 1 |
| 14 | `Page14.dc.html` | `BackCover.dc.html` | Back cover | 1 |

Pages 04 to 10 repeat as a block for each module, in that order. Within a module, a page type that the mode leaves out is skipped; nothing else moves.

Steps:
1. Create the new Design canvas and install the Master Brand System design system.
2. Copy the template pages into it, one copy per workbook page, named in reading order (for example `P01-Cover.dc.html`, `P04-M1-Opener.dc.html`, `P05-M1-Concept1.dc.html`). Use `copy_file` from the design system (slug `13e3984c-9350-431b-8a53-d8c66da9cfd4`, `project/templates/workbook-baines-simmons/PageNN.dc.html`, up to six per call), with `support.js` and `assets/cover-photo.jpg`. When working from the baines-simmons-workbook skill, publish its bundled `template/` files instead (pages load `./tokens.css`, `./assets/logos/` and `./assets/cover-photo.jpg`).
3. Point the image paths at the new canvas: the colour footer logo (`baines-logo-rgb.svg`) and the white cover and back cover logo (`baines-logo-white.svg`) from the installed design system, and the cover photo (replace it per course when Baines Simmons imagery is available).
4. In each copied page, replace only text: titles, paragraphs, list items, table rows, questions, answers, pill labels, footer course name, version and page number. Add or remove repeated items of the same kind (a bullet, a table row, a numbered tile, a question, a "Follow along" row) by duplicating or deleting an existing one with its markup unchanged.
5. Change no markup. The design system pages already load fonts from the design system, draw the writing lines in `#DCE1E9` and leave out the "Use the tabs on the page edge" bullet. (Only when copying from the master canvas: swap its Google Fonts links for the design system's `styles.css`, set the writing lines to `#DCE1E9`, and delete that bullet.)
6. Place the artboards on a canvas page called "Workbook" in reading order, five per row: x = 0, 898, 1796, 2694, 3592 and rows 1347 px apart, each 818 × 1147.
7. Compare each finished page with its template page side by side before sharing. Anything that differs other than the content is a fault: put it back.

---

## 1. Output format

- Build a **Design canvas**, one artboard per printed page (fixed pages, not flow).
- **Page size:** A4 portrait, trim 794 × 1123 px (96 px/in), with **3 mm bleed** on every edge.
  - Each artboard frame is **818 × 1147 px**.
  - The page root is an 818 × 1147 bleed box; inside it sits the 794 × 1123 trim page at `left: 12px; top: 12px`.
  - Full-bleed elements (cover photo and gradient, module opener band, back cover background) extend 12 px past the trim with negative offsets. Everything else stays inside the trim.
- Canvas pages: put the workbook artboards on a page called "Workbook", in reading order, five per row, 80 px apart, 200 px between rows (section 0, step 6).
- **Print:** export PDF from the canvas (All artboards). The export is RGB with bleed but no crop marks. Tell the user to:
  - give the printer A4 as the trim size;
  - convert to CMYK in Acrobat (Print Production > Convert Colors) or InDesign, using the brand CMYK values (Midnight 100/65/0/70, Sapphire 100/65/0/5, Electric 60/0/3/0, Mist 10/5/0/0).
- Printed double-sided in colour; a PDF copy goes to delegates.

## 2. Before building: inputs to collect

Take items 4 and 5 from the agreed course presentation (see "Build order" above). Ask for the rest, or take it from the brief or storyboard:

1. Course name, course code, version, content-currency statement (regulation version, month and year).
2. Mode: **Facilitated** (all page types) or **Aide-mémoire** (openers, key concepts, quick reference, summaries, action plan only). Modes can be mixed per module.
3. Course length, to set the page budget (section 6).
4. Learning outcomes (LO1, LO2, ...), copied word for word from the presentation's learning outcomes slide, under "By the end of this course, you will be able to:".
5. Modules: number and title (from the presentation's programme slide and module dividers), module outcomes with LO references, key question, and the slide titles in order, copied word for word from the presentation.
6. Per module: key concepts, activities, case studies, knowledge check questions and answers, quick reference content, key points.
7. Cover photo (Baines Simmons imagery only; documentary, real people in a maintenance or training context).

If something is missing, use a clearly marked placeholder in square brackets, e.g. `[SME to confirm citation]`, `[regulation version, month year]`. Never invent regulation references, citations, statistics or case studies. Mark any illustrative case as "Illustrative case for layout only. SME to replace with a real, cleared case."

## 3. Page sequence

| # | Page type | Storyboard tag | Mode | Contains |
|---|---|---|---|---|
| 1 | Cover | cover | Both | Course name, code, version, content-currency date, name panel |
| 2 | How to use this workbook | intro | Both | Intro line, during and after the course, icon key, accessibility offer |
| 3 | Course at a glance | outcomes | Both | Learning outcomes, module-to-outcome table, personal objectives notes box |
| Per module, repeat: | | | | |
| | Module opener | module | Both | Module number and title, module outcomes with LO refs, key question, slide titles with page numbers |
| | Key concept (one per concept or slide) | concept | Both | Slide title as heading, content, key point, notes box |
| | Structured activity | activity | Facilitated | Task, grouping and time, write-in table, debrief lines |
| | Case study | case | Facilitated | Scenario, two to four questions with write-in lines |
| | Knowledge check | check | Facilitated | Three to six questions; answers go on the module summary |
| | Quick reference | quickref | Aide-mémoire | Job aid table or checklist for use at work |
| | Module summary | summary | Both | Key points, confidence rating, three things to remember, knowledge check answers |
| After the last module: | | | | |
| | Back-at-work action plan | action | Both | Actions table, 30-day review, QR to resources |
| | Glossary and next steps | glossary | Both | Acronyms used in the workbook, development pathway, learning advisor contacts |
| | About this workbook | about | Both | Content currency, copyright, disclaimer, version history |
| | Back cover | (none) | Both | Boilerplate, UK contact block, email and website |

Rules:
- The cover and back cover have no page number. Numbering starts at **02** on "How to use", two digits.
- Page references in each module opener's "Follow along" list must match the final page numbers.
- Knowledge check answers appear on that module's summary page.
- The glossary lists only acronyms actually used in the workbook; each is also spelt out on first use in each module.

## 4. Global layout (all inside pages)

Measurements are from the trim edge.

- **Content area:** `left: 64px; right: 64px; top: 56px; bottom: 72px`, a flex column with `gap: 16px`.
- **No sidebar, no running head, no thumb tabs.**
- **Footer** (every inside page): `left: 64px; right: 64px; bottom: 26px`, a three-column grid (`minmax(0,1fr) auto minmax(0,1fr)`), `border-top: 1px solid #E1E5EA; padding-top: 12px`.
  - Left: Baines Simmons colour logo (`baines-logo-rgb.svg`), 16 px tall.
  - Centre: "[Course name] · Workbook v[version]", Titillium Web Light 12 px, letter-spacing 0.08em, #5F6B7E.
  - Right: page number, Titillium Web SemiBold 13 px, Midnight.
- **Section pill** (first item in the content area):
  - Single pill for non-module pages ("Introduction", "Reference"): Titillium Web Bold 12 px, uppercase, letter-spacing 0.1em, Sapphire text, 1.5 px Sapphire outline, fully rounded, padding 6 px 16 px. "About this workbook" has no pill.
  - **Split module pill** for module pages, written "Module N · Title" (e.g. "Module 2 · Error management", "Module 2 · Quick reference"): a 1.5 px Sapphire outline, fully rounded. The left segment is solid Sapphire with "MODULE N" in white and a rounded right end. The right segment holds the title in Sapphire on white.
  - On a dark background (module opener band): the right segment has **no fill** and the title is **Electric** (#03D4FF). The left segment stays solid Sapphire.
  - All pills are always uppercase.

## 5. Styles

**Colours:** Midnight #062955, Sapphire #1E5BB5, Electric #03D4FF, Graphite #242D41 (body), Mist #E0E7F5, panel grey #F1F3F8, light text on dark #DADFE6, footer text #5F6B7E. No Royal Blue (#173FC2) anywhere.

**Type** (Open Sans and Titillium Web, from Google Fonts: Open Sans 400/600/700, Titillium Web 300/400/600/700):

| Element | Style |
|---|---|
| Page title (H2) | Titillium Web Light 32 px (24 pt), Midnight, line-height 1.1, no underline |
| Subheading (H3) | Titillium Web Bold 16 px (12 pt), Sapphire |
| Body | Open Sans 14.67 px (11 pt), Graphite, line-height 1.55, left-aligned. Never smaller for body copy |
| Secondary text | Open Sans 13.33 px (10 pt) |
| Source lines | Open Sans 11 px, Graphite |
| Bullets | 6 px Electric dots |

**Containers:**
- **Grey panel:** background #F1F3F8, radius 12 px, padding 18 px 20px. Used for the key point, the accessibility offer, the activity and knowledge check headers and the QR block. This is the only container grey.
- **Notes box** (any notes or write-in section, including the 30-day review): no fill, 1.5 px Mist (#E0E7F5) outline, radius 12 px, padding 18 px 20px.
- **Writing lines:** 1 px lines every 30 px (about 8 mm) at 50% opacity: `repeating-linear-gradient(to bottom, transparent 0, transparent 29px, rgba(185,195,211,0.5) 29px, rgba(185,195,211,0.5) 30px)`. In notes boxes the lines fill the rest of the box.
- **Callout header:** 34 px Midnight circle with a white line icon, plus a label in Titillium Web Bold 13 px, uppercase, letter-spacing 0.08em, Midnight. Labels in use: Key point, Activity, Case study, Knowledge check, Discussion, Video, Further reading, Quick reference, Notes, Back at work.
- **Key question panel** (module opener): Sapphire fill, radius 10 px, white heading and text.

**Tables** (Baines Simmons proposal table style):
- Wrap each table in `border: 1px solid #E0E7F5; border-radius: 10px; overflow: hidden`.
- Header row: Sapphire background, white Titillium Web Bold 12.5 px, sentence case (not uppercase), padding 8 px 10px.
- Rows: Open Sans 12.5 to 13.33 px, padding 7 px 10px, `border-top: 1px solid #E0E7F5`. No full grid and no striped rows.
- First column: Open Sans SemiBold, Midnight.
- Write-in tables (empty cells to fill in) also get 1 px Mist column rules.
- Coverage marks (outcome table): 12 px solid Sapphire dot with `aria-label="Covered"`.

**Form elements:**
- Knowledge check option: 15 px square box, 1.5 px Midnight outline, radius 3 px.
- Confidence rating: circles 1 to 4, 26 px, 1.5 px Sapphire outline, Sapphire number, with the scale "1 = not yet, 4 = very confident".
- LO tag: Titillium Web Bold 13 px, white on Midnight, radius 6 px.
- Numbered concept tiles: grey panel (#F1F3F8, radius 8 px), Sapphire Titillium number, Midnight SemiBold label, two columns.

## 6. Page-by-page structure

**Cover**
- Full-bleed cover photo with a Midnight gradient overlay: `linear-gradient(0deg, rgba(6,41,85,0.94) 0%, rgba(6,41,85,0.78) 44%, rgba(6,41,85,0.3) 100%)`.
- Content is bottom-aligned with 64 px margins, in this order:
  1. White Baines Simmons logo, 220 px wide.
  2. Electric outline pill (2 px), "DELEGATE WORKBOOK".
  3. Course name: Titillium Web Light 50 px, white.
  4. Three separate rows, Open Sans 16 px, #DADFE6: "Course code [code]", "Version [x.x]", "Content correct as of [regulation version, month year]".
  5. Name panel: full-width white container, radius 12 px, padding 30 px 28px 32px. "NAME" label in Titillium Bold 12 px Sapphire, and a 1.5 px Graphite write-in line 36 px tall.

**How to use this workbook** (pill: Introduction)
- Intro paragraph.
- Two columns: "During the course" and "After the course" bullet lists.
- "What the icons mean": the icon key with all callout icons.
- Grey panel at the bottom: "**Need this workbook in large print or as an accessible PDF?** Ask your trainer or contact training@bainessimmons.com."

**Course at a glance** (pill: Introduction)
- "By the end of this course, you will be able to:" with LO tags and outcomes.
- "Where each outcome is covered": a table of modules by LO, with coverage dots.
- Notes box with Notes callout, "Your personal objectives", the prompt "What do you want to be able to do differently after this course?", and writing lines that fill the box.

**Module opener**
- Midnight band across the top 430 px of the trim, running into the bleed.
- In the band: the dark split module pill, the module number (Titillium Light 96 px, Electric) and the module title (H1, Titillium Light 44 px, white).
- Below the band, from 470 px:
  - Two columns: "In this module you will be able to:" (`flex 1.1`, bullets ending with **(LOn)**) and the Sapphire key question panel (`flex 1`).
  - "Follow along", with the line "These match the slide titles your trainer will use." Then a list of slide titles with page references ("p.5"), each row with a 1 px Mist bottom rule.

**Key concept** (split module pill)
- H2 slide title across the full width under the pill, then two columns (`flex 1.75` and `flex 1`, 22 px gap).
- Left: content (text, numbered tiles or a simple diagram), then the key point grey panel (bold lead sentence, then the explanation), then a source line.
- Right: notes box with Notes callout and writing lines that fill the column.

**Structured activity** (split module pill)
- H2 "Activity: [name]".
- Grey panel with Activity callout and grouping and time (e.g. "Small groups · 15 minutes").
- **Task:** text.
- A write-in table in proposal style with column rules.
- "Debrief: what did other groups find?" with writing lines.

**Case study** (split module pill)
- H2 "Case study: [name]".
- Case study callout with grouping and time, the illustrative or real case flag, and the scenario.
- Two to four numbered H3 questions, each with writing lines.

**Knowledge check** (split module pill)
- H2 "Knowledge check".
- Knowledge check callout with time, and the instruction to answer from memory and then check the module summary.
- Three to six numbered questions: multiple choice with checkboxes, true or false, or writing lines.

**Quick reference** (split module pill, "Module N · Quick reference")
- H2 job-aid title, then "Keep this page to hand at work." plus the SME review flag.
- A proposal-style table, e.g. Factor / Warning sign / Safety net.

**Module summary** (split module pill)
- H2 "Module N summary".
- "Key points" bullets.
- "How confident are you?" ratings 1 to 4.
- "Three things I want to remember" with writing lines.
- Grey panel with the knowledge check answers.

**Back-at-work action plan** (split pill on the final module, e.g. "Module 4 · Action planning")
- H2 "Back at work: my action plan".
- Back at work callout with an intro line.
- A write-in actions table: What I will do / By when / Who can help / How I will know it worked.
- Two items side by side:
  - the 30-day review notes box ("Date to review this plan:" and "What has changed?", each with writing lines);
  - a grey panel with a QR code placeholder and "Scan for course videos and further reading."

**Glossary and next steps** (pill: Reference)
- H2 "Glossary", then the table: Term / Meaning, then the note line on acronyms.
- "Next steps": "Keep developing" and "Talk to a learning advisor" (+44 (0)1276 855412, training@bainessimmons.com).

**About this workbook** (canvas title "Copyright and currency"; no pill, H2 "About this workbook")
- "Content currency", "Copyright" (© Baines Simmons Limited [year] ... Requests to: hello@bainessimmons.com), "Disclaimer", and a version history table (Version / Date / Change).

**Back cover**
- Midnight, running into the bleed, padding 88 px 50px 50px, content bottom-aligned, in this order:
  1. White Baines Simmons logo, 32 px tall, linking to bainessimmons.com.
  2. Boilerplate, Open Sans 13.33 px, #DADFE6: "Baines Simmons is TrustFlight's training and consultancy capability, a global authority in aviation safety, compliance, and regulation, building the competence behind aerospace and defence safety."
  3. Contact block (three-column grid):
     - **Baines Simmons United Kingdom**
     - an Electric outline pill: UK +44 (0)1276 859 519
     - **Bracknell**, 1 The Western Centre, Bracknell, Berkshire, RG12 1RW
  4. Electric outline pills: info@bainessimmons.com and bainessimmons.com.

## 7. Page budget and fit

- Front matter: three pages at most (cover, how to use, course at a glance).
- 1-day course: 15 to 25 pages. 2 days: 30 to 40. 3 days: 55 to 65.
- Content must fit the content area. If a page overflows, continue it on a new page of the same type. Never shrink body text below 11 pt, never squeeze margins, and never cut copy.

## 8. Writing rules

- British English (organisation, programme, licence as a noun, behaviour, centre).
- Sentence case for every heading and slide title. Pills are the only uppercase text.
- No em dashes; use a colon, comma or full stop.
- Emphasis in bold only.
- Bullets follow a lead-in, start with a capital and take no full stop.
- Numbers: one to nine in words, 10 and above in figures. Always figures for regulation, units and percentages.
- Regulation cited exactly as published. Dates as "23 November 2026"; times on the 24-hour clock.
- Words not to use: leverage, utilise, robust, seamless, holistic, journey, empower, best-in-class.
- Baines Simmons is a **capability** of TrustFlight, never a subsidiary or division. Write TrustFlight as one word, capital T and F.
- Accessibility: real alt text on images, colour never the only signal, no grey body text.

## 9. Assets

Bundled with the skill in `template/assets/` and in the Master Brand System (`assets/logos/`, `templates/workbook-baines-simmons/assets/`):
- Baines Simmons logo, colour (footer) and white (cover, back cover).
- Cover photo: replace per course with Baines Simmons imagery when available.

Install the Master Brand System design system (namespace `master-brand-system`) on every new workbook canvas.

## 10. Known gaps in the master canvas

The "System spec" page of the master canvas (Spec 2, "Layout and type rules") and one line on "How to use" still describe an earlier layout. This document overrides them. Specifically:
- Margins are now 64 px on both sides, not 25 mm inside and 18 mm outside.
- H2 has no Royal Blue line.
- There are no thumb tabs and no running head.
- The line "Use the tabs on the page edge to find each module" should not be used in new workbooks until replacement copy is agreed.

## 11. Design system notes

These rules from the Master Brand System README apply to every workbook as well:
- Fonts load from the design system (`ds/master-brand-system/tokens.css` and its `fonts/`), never from Google Fonts or a workbook-only copy. Section 5 names the weights to use; the files come from the system.
- PDFs follow the README's "PDF output" rules. Draw the writing lines in the solid pre-blended colour `#DCE1E9` instead of `rgba(185,195,211,0.5)`, and for the PDF export flatten the cover photo and its gradient overlay into one 8-bit sRGB JPEG, so the file has no transparency.
- No left-strip containers anywhere in the workbook.

