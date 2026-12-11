# Baines Simmons Course Programme template

The fixed slide template for every Baines Simmons training course presentation. It is built to the Baines Simmons Course Design Standard and the European Accessibility Act (EN 301 549, WCAG 2.1 AA).

- **Template files (what every build copies):** `templates/course-programme-baines-simmons/` in the Master Brand System: `deck.css`, `deck.json` (the 15-slide order and sections) and `slides/<id>.html`. Their pictures and logos are assets of the design system.
- **Reference deck (to view the template):** [Baines Simmons Training Slide Template](https://claude.ai/artifact/SHDDkzfHk9VdKeJmHy4EEZ). The design system files are copied from it. When it changes, copy its files into the design system again.
- **Design source:** [Baines Simmons Course Design Standard](https://claude.ai/artifact/XbrEG254axeHHRg8S3pKFL) by Simab Raja-Ahmad, pages 04 (writing), 05 (training slides), 06 (type), 07 (accessibility), 08 and 09 (example slides) and 11 (icons). Its 1280px pages are scaled 1.5x to the 1920px slides. Where this file and the standard differ on layout, the standard wins. Brand guidelines still apply to colour, so the standard's Royal Blue #173FC2 is Sapphire #1E5BB5 here.
- **Companion workbook:** the [Baines Simmons Workbook](https://claude.ai/artifact/Mei4fzhvyjG9ckuMexeh4C) template, A4, built from the same brand rules. Its pages are `templates/workbook-baines-simmons/` in the Master Brand System and its instructions are `assets/docs/templates/workbook-baines-simmons/PROCESS.md`.
- **Build order: slides first, then the workbook.** The course presentation is written first and the workbook is built from it, so the learning outcomes, module names and slide titles are written once, to fit the slides, and the workbook copies them. See "Build order" below.

## What changed on 11 December 2026

1. **Photos and chevron cuts run the full height of the slide.** On the 60/40 slides (outcomes, content-image, case-study) the photo is 705 × 1080px and the cut runs from x 1578 at the top to x 1215 at the bottom edge. They no longer stop 84px above the bottom edge. The logo stays top right.
2. **Case study photo** is enlarged to `top: -154px; height: 1234px` so it reaches the bottom edge with the same crop at the top.

## What changed in the 10 December 2026 update


1. **15 slides, down from 20,** to match the standard. Removed: comparison, table, video, knowledge check and facilitator guide slides. Dense tables go in the workbook; a video or knowledge check uses the bullets layout with the matching course icon.
2. **Sample copy is word for word from the standard** wherever the standard shows it, because this is the master template.
3. **Logo moved to the top right,** right 96px, top 84px, level with the pill. Previously bottom left.
4. **The logo colour follows what is behind it:** the Midnight logo on white slides and light photos, the white logo on Midnight, Sapphire and dark photos. See "Logo" below.
5. **Bottom padding reduced from 120px to 72px,** so content can run down to y 1008.
6. **No footer line.** The grey line above the logo has been removed. No footer, no sidebar, no slide numbers.
7. **Title line restored:** 4px (2 pt) Sapphire under every title on white slides.
8. **All pills are Sapphire:** outlined on white slides, solid with white text on dark slides.
9. **Bullet markers are Sapphire,** with the bullet text in Graphite.
10. **SMARRT MAP slide (content-image)** carries all four of the standard's bullets, two lines each at most, with tighter spacing on that slide only.
11. **Photo crops adjusted** on the learning outcomes and case study slides so that one logo reads clearly over the photo.
12. **Statement text moved down 110px** on its panel (text block from y 410).
13. **Slides first, then the workbook.** The learning outcomes are now written on the slides, within the slide's bullet limit, and the workbook copies them word for word. Previously the slides copied them from the workbook. When the workbook was written first, its outcomes were too long for the slide, so the slides had to be retro-fitted with shorter wording and the two documents no longer matched.

## When to use it

Use this template, without asking which format, for any request like:

- "generate a Baines Simmons course presentation"
- "create a Baines Simmons training presentation", "training deck" or "course slides"
- "make the slides for [course name]", for a Baines Simmons course
- "build a delegate presentation" or "trainer deck" for Baines Simmons

That one line is enough. Do not ask about theme, density, colours or layout: those are fixed here.

## Hard rules (never change)

1. **Fonts and text sizes are locked.** Use only the classes and sizes below. Never change a font, weight, size, line height or letter spacing, never add a new text style, and never shrink text to make content fit. If content does not fit, split the slide.
2. **Layouts are locked.** Every slide is a copy of one of the 15 layouts below, with only the copy, pictures and placeholders changed. No new layouts and no rearranged elements.
3. **Colours are locked.** Use only the palette below.
4. **No sidebar and no footer.** Every slide carries only the Baines Simmons logo, top right. No footer line, course code or title in a footer, slide number, TrustFlight brandmark, or vertical or rotated logo. The course code goes on the cover only.
5. **The logo colour follows the background behind it:** the Midnight logo on white slides and light photos, the white logo on Midnight, Sapphire and dark photos. Never add a box, panel or shadow behind the logo to make it read.
6. **No em dashes, British English, sentence case.** Pills are the one exception to sentence case: they are always uppercase.
7. **Titles on white slides sit on a 2 pt (4px) Sapphire line** the width of the text area. Dark slides have no title line.
8. **Pills are all Sapphire:** outlined Sapphire on white slides, solid Sapphire with white text on dark slides (a Sapphire outline is unreadable on Midnight). Three words at most. The programme and learning outcomes slides have no pill.
9. **Bullet markers are Sapphire.**
10. **Learning outcomes are written on the slides first.** Each outcome is one bullet of two lines at most (about 10 words, 70 characters), starting with an assessable verb, so it fits the outcomes slide without shortening. The workbook then copies them word for word, in the same order. Never reword, shorten, merge or split an outcome on one document only: the slides and the workbook always carry the same wording. If an existing workbook's outcome is too long for the slide, do not cut it on the slide alone: flag it, agree a shorter wording with the course author, and update the workbook to match.
11. **No facilitator instructions on slides.** Slides show what delegates see and discuss. Instructions for what delegates should do after a slide (for example "circle the articles that affect your role" or "write one action on page 14") go in the speaker notes and in the separate facilitator guide or lesson plan, never on the slide. A prompt holds a discussion question or a bare workbook page reference ("Workbook page 14") only.
12. **No grey text anywhere.** Text is Graphite or Midnight on white, and solid white on dark. Never white at reduced opacity.
13. **Writing rules (standard, page 04):** one to nine in words, 10 and above in figures; acronyms spelt out on first use in each module; bullets start with a capital and take no full stop; dates as 23 November 2026; 24-hour clock.
14. **Copy from the standard is used word for word.** Where a course uses wording that appears in the standard, keep it exactly. Fixed lines include:
    - "By the end of this course, you will be able to:"
    - "Any questions?"
    - "Please leave feedback before you go. Learning advisors: training@bainessimmons.com"
    - "Tell us how we did"
    - "Scan the QR code to start the survey."

    Every bullet may run to two lines. If all the copy does not fit, split the slide rather than cut words.

## How to build

1. **Format:** create a new artifact from the **Slides** artifact type, 1920 × 1080, with the Master Brand System as its design system.
2. **Start from the template files:**
   - Copy `templates/course-programme-baines-simmons/deck.css` from the design system, unchanged, to the new deck's `project/deck.css`.
   - Copy the `templates/course-programme-baines-simmons/slides/<id>.html` files of the layouts you need to `project/slides/<id>.html`.
   - Copy the pictures and logos those slides use from the design system with copy_asset (each id is the part after `/_blob/` in a slide's `src`), then point each `src` at the copy's url. Never re-upload or redraw them.
3. **Ask only for what you cannot know:**
   - course title
   - course code and version
   - consultant name
   - delivery date
   - module list (start times go in the workbook and facilitator guide, not the slides)
   - learning outcomes (written to the slide limit in hard rule 10)

   If the user gives only a topic, or is not there to answer, draft the content from the topic and leave the bracketed placeholders, for example `[Consultant name]`. Never invent a real person, regulation reference or statistic.
4. **Workbook alignment:** the presentation is the source for the workbook, not the other way round. Once the deck is agreed, build the workbook from it with the Baines Simmons Workbook template, which copies the deck's learning outcomes, module names and slide titles word for word. Workbook page numbers on the slides ("Workbook page 8") are placeholders until the workbook exists; fill them in once it is built. If a workbook already exists, follow hard rule 10 rather than shortening its wording on the slides.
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
6. **Logo check:** on every slide with a photo behind the top right corner, check which logo reads (see "Logo" below). If you change a photo, check again.
7. **Notes and placeholders:** every slide keeps its speaker notes (`<aside>`), updated for the new content. Delivery instructions (timings, what delegates do on which workbook page, grouping) go in the notes, ready to lift into the facilitator guide. Run the accessibility checks at the end of this file before handing the deck over.

## Build order: slides first, then the workbook

1. **Write the presentation first** with this template. The learning outcomes, module names and slide titles are written here, to fit the slide limits.
2. **Agree the deck** with the course author and subject matter expert.
3. **Build the workbook from the agreed deck** with the [Baines Simmons Workbook](https://claude.ai/artifact/Mei4fzhvyjG9ckuMexeh4C) template (instructions: `assets/docs/templates/workbook-baines-simmons/PROCESS.md`). The workbook copies, word for word:
   - the learning outcomes, as LO1, LO2 and so on, in the deck's order;
   - the module names, from the programme slide and module dividers;
   - the slide titles, which the workbook's module openers list under "Follow along" and its key concept pages use as headings.
4. **Fill in the workbook page numbers** on the slides' prompts ("Workbook page 8") once the workbook is laid out.
5. **Any later change to an outcome, module name or slide title** is made on the slides first, then copied to the workbook, so the two never drift apart.

## Canvas and spacing

- **White content slides:** background #FFFFFF, padding `72px 96px 72px 96px` (full width, no sidebar), a flex column with a 36px gap, `overflow: hidden`. Content can run down to y 1008.
- **Title (`.title`):** 18px padding below the text, then a 4px Sapphire #1E5BB5 bottom border, the full width of the text area (1080px on 60/40 slides). The pill sits 28px above it.
- **60/40 slides:** text column (`.text60`) 1080px wide. Photo (`.photo-right`) at left 1215px, 705 × 1080px, the full height of the slide. A chevron cut runs from x 1578 at the top to x 1215 at the bottom edge, full height, with a 23px Sapphire line along it (the `.cut` SVG in the template slides).
- **Dark slides:** padding 0. Contents are pinned 96px from the left edge.
  - Cover and feedback: photo in the right 40%, full height, behind an angled cut with a Sapphire line.
  - Section and questions: a Sapphire angled panel on the right.
  - Statement: full-bleed photo under a solid Midnight panel with an angled right edge.

## Logo

- **Class `.logo`:** the horizontal Baines Simmons logo, 247 × 36px, `position: absolute; right: 96px; top: 84px`. It sits level with the pill, or beside the title on slides without a pill (programme), above the title line.
- **Titles never run under the logo.** Keep titles to one line, as the type table says.
- **Cover and end slides** keep their own larger logo inside the layout (cover: white, 390 × 57px, top left; end: white, 360 × 52px, above the boilerplate). They have no `.logo`.
- **Choosing the colour:**
  - **Midnight logo** on white slides and on light photos.
  - **White logo** on Midnight, on the Sapphire panel and on dark photos.
  - **On a photo,** look at the area behind the logo, about 280 × 70px at the top right. If it is clearly light or clearly dark, pick the logo to match. If it is half light and half dark (neither logo reaches 3:1 contrast across it), move the photo's crop until one logo reads clearly: change `object-position`, or enlarge the photo so the busy part runs off the slide, as on the case study slide.
- **Template choices:**

| Slide | Behind the logo | Logo |
|---|---|---|
| programme, bullets, diagram, status, activity, summary | White | Midnight |
| outcomes | Dark shirt in the photo, crop `object-position: 70% 50%` | White |
| content-image (SMARRT MAP) | Light map photo | Midnight |
| case-study | Dark flight deck panel; photo enlarged to `top: -154px; height: 1234px` so the bright window strip runs off the top | White |
| section, questions | Sapphire panel | White |
| statement | Bright clouds in the photo | Midnight |
| feedback | Light map photo | Midnight |

## Colour

| Use | Colour |
|---|---|
| All dark slides (cover, module divider, statement, questions, feedback, end) and panels on dark | Midnight #062955 |
| Titles on white | Midnight #062955 |
| Body text on white | Graphite #242D41 |
| Course icon circles | Midnight #062955 |
| All pills, bullet markers, title line, table header row, angled line and panel | Sapphire #1E5BB5 |
| Programme arrow bars | Alternate Midnight #062955 and Sapphire #1E5BB5, white text |
| Contact pill outlines on the end slide (dark only) | Electric #03D4FF |
| Grey panels | #F1F3F8 |
| Statement panel over a photo | Solid Midnight #062955 |
| Divider on the feedback slide | #DADFE6 |
| Status only, always with an icon and a word | Green #007A33 (white text), Amber #F2A900 (Midnight text and outline), Red #C8102E (white text) |

Electric is never used on white. Signal colours are never used on dark slides or for decoration.

## Type (locked)

| Class | Use | Font | Size and weight |
|---|---|---|---|
| `.label` | Label pill, three words at most | Titillium Web | 32px Bold, uppercase, 0.08em; 3px Sapphire outline and Sapphire text on white, solid Sapphire with white text on dark |
| `.title` | Slide title, one line, about 8 words at most, on a 4px Sapphire line | Titillium Web | 68px Regular, Midnight |
| `.dark-head` | Title on a dark content slide (feedback) | Titillium Web | 68px Regular, white, no line |
| `.lead` | Lead-in sentence | Open Sans | 48px Semibold, Graphite |
| `.body` | Paragraph | Open Sans | 48px Regular, Graphite |
| `.bullets` | Bullet list, 4 to 6 items, one level | Open Sans | 48px; markers Sapphire, text in `<span class="bt">` Graphite |
| `.panel h3` / `.panel p` | Panel heading and text | Titillium Web / Open Sans | 44px Semibold / 40px |
| `.prompt-text` | Course icon prompt | Open Sans | 36px Semibold, Graphite |
| `.source` | Source or workbook reference | Open Sans | 28px |
| `.dark-title` | Cover and questions title | Titillium Web | 100px Regular, white |
| `.section-title` | Module divider title | Titillium Web | 96px Light, white |
| `.dark-body` / `.dark-meta` | Text on dark | Open Sans | 48px / 40px, white |
| Statement | Key message | Titillium Web | 72px Regular, white |
| End slide | "Thank you" | Titillium Web | 110px Regular, white |
| End slide | Boilerplate and copyright line / contact pills | Open Sans / Titillium Web | 28px white / 32px Bold, 0.08em, Electric outline |

- **Minimum sizes:** body 40px (20 pt), labels and pills 32px (16 pt), diagram and table text 36px (18 pt), sources and captions 28px (14 pt).
- **Light weight** is for module divider titles only.
- **Never** use italics, underlining or all-caps body text. All text is left-aligned.

## Slide library (15 layouts)

| # | id | Layout | Sample copy and rules |
|---|---|---|---|
| 1 | `cover` | Midnight; photo in the right 40% behind an angled cut with a Sapphire line; white Baines Simmons logo top left; title; meta line | "Human factors for engineers" / "TXXX · Consultant name · DD Month YYYY". The title never crosses the cut. |
| 2 | `programme` | Title "Course programme" only, no pill. Up to 6 arrow bars, one per module, "Module N: Name" in Open Sans Semibold 44px white; each bar 120px longer than the one above, the last spanning the full 1728px content width | "Module 1: Foundations", "Module 2: Error management", "Module 3: Case studies", "Q&A and course summary". One line per module name, about 40 characters. No start times. One day per slide for longer courses. |
| 3 | `outcomes` | 60/40, no pill: title, lead-in and outcomes left, photo right behind the chevron cut; white logo | "By the end of this course, you will be able to:" then "Identify the dirty dozen", "Apply the MEDA process", "Assess error-provoking conditions". Up to four outcomes of two lines each; more continue on a second outcomes slide. These are the master wording that the workbook copies. |
| 4 | `section` | Midnight; Sapphire angled panel on the right; solid Sapphire "MODULE N" pill; section title in Light; white logo top right on the panel | One per module. |
| 5 | `bullets` | Pill, title, lead-in, up to 4 bullets, course icon and prompt | "Error-provoking conditions": "Fatigue at the end of a shift", "Time pressure on the turnaround", "Unclear or missing task cards". One bold phrase per bullet at most. |
| 6 | `content-image` | Bullets layout in the 60/40 split with a photo; Midnight logo | The standard's page 08 example (SMARRT MAP at a glance) word for word: all four bullets, two lines each at most. On this layout only, the column gap is 20px and bullet spacing 16px so the four bullets fit. |
| 7 | `diagram` | Up to 6 boxes in a row with connectors, 36px Semibold labels | Bow-tie: Hazard, Barrier, Top event, Consequence. Boxes are solid Midnight or Sapphire, or white with a 3px Midnight outline; 12px corners. |
| 8 | `status` | Rows of item plus status pill | The pill always has an icon and a word: tick and Effective, ! and Partial, cross and Missing. |
| 9 | `activity` | Grey task panel (2/3) plus two Midnight panels for grouping and time; activity icon with the workbook page | "Groups of three to four". |
| 10 | `case-study` | 60/40 with a photo; at most 3 sentences; case study icon and prompt; white logo | Anonymise unless the source is public. The photo is enlarged so the logo sits on a dark area. |
| 11 | `statement` | Full-bleed commercial aircraft photo; solid Midnight panel on the left with an angled right edge holding the message, text block from y 410; Midnight logo top right on the clouds | "Most errors are made by good people trying to do a good job." No pill. An attribution line is optional (Open Sans 20 pt white) and only for a quotation. If the photo changes, check which logo reads on it. |
| 12 | `summary` | Up to 4 takeaways plus the see handout icon giving the workbook action page only ("Workbook page 14") | What delegates write there goes in the notes and facilitator guide. |
| 13 | `questions` | Midnight, Sapphire angled panel, "Any questions?", then the feedback line; white logo | "Please leave feedback before you go. Learning advisors: training@bainessimmons.com" |
| 14 | `feedback` | Dark, as the standard's page 09: solid Sapphire "COURSE FEEDBACK" pill; "Tell us how we did"; QR code on a white panel beside "Scan the QR code to start the survey."; survey address as text; a #DADFE6 divider, then course code and title, consultant name and date; photo in the right 40%; Midnight logo | One layout for every survey: change only the QR code, address and course details. Show `smartsurvey.co.uk/s/QualityMonitoring` as text, without https://www. |
| 15 | `copyright` (end) | Midnight; solid Sapphire "[Course title]" pill; "Thank you"; white Baines Simmons logo; boilerplate; email pill; website pill and LinkedIn circle; © line | Baines Simmons only. All text solid white. |

Content slides 5 to 12 can repeat as often as the course needs. Slide titles must be unique across the deck.

## Course icon and prompt

The prompt sits bottom left of the content area: an 84px Midnight circle with a white 2px line icon, then the prompt text, with no container around it. Pick the icon for what the prompt is, using the standard's classroom icon set (page 11), drawn as inline SVG copied from the template slides:

| Prompt | Icon |
|---|---|
| Discussion question | Discussion (speech bubble) |
| Exercise or activity | Exercise or activity (people) |
| Case study | Case study (magnifier) |
| Workbook or handout page | See handout (document) |
| Knowledge check | Knowledge check (ticked box) |
| Video | Video (play button) |
| Further reading | Recommended reading (open book) |
| Regulation | Regulatory reference (scales) |

The prompt text is either a discussion question starting "Discussion:" or a bare workbook page reference ("Workbook page 8"). It is never an instruction for the facilitator or a task to do after the slide.

## Imagery

- **Photos:** commercial aviation only: commercial aircraft, maintenance, flight deck, people at work. Never mountains, landscapes or AI-generated stock. Background photos only ever show commercial aircraft.
- **Placement:** photos sit only on the right behind the angled cut, or full-bleed under the solid Midnight statement panel. Text never sits directly on a photo; the logo is the only element that may.
- **Logo over a photo:** check the logo colour every time a photo is placed or changed (see "Logo").
- **Alt text:** every meaningful photo has alt text. Decorative ones have `alt=""`.

## Template assets in the design system

| Asset | Design system id |
|---|---|
| Baines Simmons logo, Midnight | `29faccf4d4f7f435305a6efff285c0d0` |
| Baines Simmons logo, white | `e45c674e160e2c9685b2ddd10fb7d3ec` |
| Cover photo | `5b5d1eddf3dbc94d8452bd59f589bbda` |
| Learning outcomes photo | `da3a4f28e0d0208d31ea5f4b5c75199f` |
| SMARRT MAP and feedback photo (aircraft over a world map) | `0a2647794d3923a8c12f570e70614670` |
| Case study photo (flight deck) | `5e5e607d47d59de5847dc6b69baf0e83` |
| Statement photo (aircraft above clouds) | `9ea90bb79ab8eaf88973f85eafcd4582` |
| Feedback QR code | `fc566b0c53dab70f249aaf7392d42fdf` |

## Accessibility (European Accessibility Act)

- **Text and contrast:** text is 24px or larger and contrast is at least 4.5:1. Colour never carries meaning alone: add a word, letter or icon.
- **Motion and video:** fade transitions only, no auto-advance, nothing that flashes. Captions and a transcript for every video.
- **QR codes:** always shown with the web address as text.
- **Titles and reading order:** a unique title on every slide, and a logical reading order.
- **Speaker notes:** they tell the presenter to describe visuals aloud.
- **After export to PowerPoint:** run the PowerPoint Accessibility Checker, check the reading order, and share a tagged PDF with the workbook.
- **Basis:** EN 301 549, which applies WCAG 2.1 level AA to documents and presentations. Reasonable adjustments still apply for individual learners on request.

## Open points to confirm with Simab

- **End slide text size:** the boilerplate and copyright line are 28px (14 pt), below the standard's 20 pt minimum for body text.
- **Two email addresses:** the questions slide gives training@bainessimmons.com and the end slide gives contact@bainessimmons.com. Confirm whether both should stay.
