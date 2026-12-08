# Baines Simmons Workbook: template instructions

Use these instructions every time someone asks Claude to create a Baines Simmons workbook (delegate workbook, course workbook or aide-mémoire). Follow the structure, page types and styles exactly. Change only the course content.

**Master reference:** the "Baines Simmons Workbook Page Library" design canvas
https://claude.ai/artifact/Mei4fzhvyjG9ckuMexeh4C (artifact slug `a73a994e-b7c6-4e78-a508-c0aeb4afd4b1`).
The "Example workbook" page of that canvas is the visual source of truth. Copy its markup, styles and assets; do not redesign.

---

## 1. Output format

- Build a **Design canvas**, one artboard per printed page (fixed pages, not flow).
- **Page size:** A4 portrait, trim 794 × 1123 px (96 px/in), with **3 mm bleed** on every edge.
  - Each artboard frame is **818 × 1147 px**.
  - The page root is an 818 × 1147 bleed box; inside it sits the 794 × 1123 trim page at `left: 12px; top: 12px`.
  - Full-bleed elements (cover photo and gradient, module opener band, back cover background) extend 12 px past the trim with negative offsets. Everything else stays inside the trim.
- Canvas pages: put the workbook artboards on a page called "Workbook", in reading order, 5 per row, 80 px apart, 200 px between rows.
- **Print:** export PDF from the canvas (All artboards). The export is RGB with bleed but no crop marks. Tell the user to:
  - give the printer A4 as the trim size;
  - convert to CMYK in Acrobat (Print Production > Convert Colors) or InDesign, using the brand CMYK values (Midnight 100/65/0/70, Sapphire 100/65/0/5, Electric 60/0/3/0, Mist 10/5/0/0).
- Printed double-sided in colour; a PDF copy goes to delegates.

## 2. Before building: inputs to collect

Ask for, or take from the brief or storyboard:

1. Course name, course code, version, content-currency statement (regulation version, month and year).
2. Mode: **Facilitated** (all page types) or **Aide-mémoire** (openers, key concepts, quick reference, summaries, action plan only). Modes can be mixed per module.
3. Course length, to set the page budget (section 6).
4. Learning outcomes (LO1, LO2, ...), written as "By the end of this course, you will be able to:" plus assessable verbs.
5. Modules: number, title, module outcomes with LO references, key question, slide titles in order.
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
  - Two columns: "In this module you will be able to:" (bullets ending with **(LOn)**) and the Sapphire key question panel.
  - "Follow along", with the line "These match the slide titles your trainer will use." Then a list of slide titles with page references ("p.5"), each row with a 1 px Mist bottom rule.

**Key concept** (split module pill)
- Two columns.
- Left: the slide title as H2, then content (text, numbered tiles or a simple diagram), then the key point grey panel, then a source line.
- Right: notes box with Notes callout and writing lines that fill the column.

**Structured activity** (split module pill)
- Grey panel with Activity callout and grouping and time (e.g. "Small groups · 15 minutes").
- **Task:** text.
- A write-in table in proposal style with column rules.
- "Debrief: what did other groups find?" with writing lines.

**Case study** (split module pill)
- Case study callout with grouping and time, the illustrative or real case flag, and the scenario.
- Two to four numbered H3 questions, each with writing lines.

**Knowledge check** (split module pill)
- Knowledge check callout with time, and the instruction to answer from memory and then check the module summary.
- Three to six numbered questions: multiple choice with checkboxes, true or false, or writing lines.

**Quick reference** (split module pill, "Module N · Quick reference")
- H2 job-aid title, then "Keep this page to hand at work." plus the SME review flag.
- A proposal-style table, e.g. Factor / Warning sign / Safety net.

**Module summary** (split module pill)
- "Key points" bullets.
- "How confident are you?" ratings 1 to 4.
- "Three things I want to remember" with writing lines.
- Grey panel with the knowledge check answers.

**Back-at-work action plan** (split pill on the final module, e.g. "Module 4 · Action planning")
- Back at work callout with an intro line.
- A write-in actions table: What I will do / By when / Who can help / How I will know it worked.
- Two items side by side:
  - the 30-day review notes box ("Date to review this plan:" and "What has changed?", each with writing lines);
  - a grey panel with a QR code placeholder and "Scan for course videos and further reading."

**Glossary and next steps** (pill: Reference)
- Glossary table: Term / Meaning.
- "Next steps": "Keep developing" and "Talk to a learning advisor" (+44 (0)1276 855412, training@bainessimmons.com).

**About this workbook** (no pill)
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

Copy these from the master canvas (`copy_asset` from slug `a73a994e-b7c6-4e78-a508-c0aeb4afd4b1`) or from the Master Brand System:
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

