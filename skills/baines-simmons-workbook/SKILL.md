---
name: baines-simmons-workbook
description: Build a Baines Simmons workbook, the printed A4 delegate or course workbook (or aide-mémoire) for a Baines Simmons training course, from the fixed Baines Simmons workbook template bundled with this skill. Use this whenever anyone asks to build, make, create, generate, draft, mock up or design a Baines Simmons workbook, a BSL workbook, a delegate, course, training, participant or learner workbook for a Baines Simmons course, or an aide-mémoire, including test or sample requests with made-up or randomised content, and even when the request is only "build me a Baines Simmons workbook". A Baines Simmons workbook is never a spreadsheet: never make an Excel, .xlsx, Google Sheets or spreadsheet artifact for it, and never use the xlsx skill. Never use the proposal template.
---

# Baines Simmons workbook

A "Baines Simmons workbook" is a printed A4 training booklet that delegates write in during a Baines Simmons course. It is not a spreadsheet, an Excel workbook or a Google Sheet, whatever the request's wording. Every one is built from the same fixed template, bundled in `template/`. Only the course content changes.

Hard rule: every workbook has exactly the structure of the template. Each page is a copy of its template page with only the text replaced. Never design a workbook from scratch, never build it as a spreadsheet, plain document, slide deck or single HTML page, and never add, drop or rearrange elements on a page.

## What is in this skill

- `template/Page01.dc.html` to `Page14.dc.html`: the 14 template pages, in order (cover, how to use, course at a glance, module opener, key concept, structured activity, case study, knowledge check, quick reference, module summary, action plan, glossary, about, back cover). 818 × 1147 px each: A4 with 3 mm bleed.
- `template/support.js`, `template/tokens.css`, `template/fonts/` (Open Sans and Titillium Web), `template/assets/logos/` (Baines Simmons colour and white logos), `template/assets/cover-photo.jpg`. The pages load these by relative path, so keep the same layout.
- `reference.md`: the full process of record (inputs, page sequence, layout, styles, page budget, writing rules). Read it in full before building.

The same pages are in the Master Brand System design system's template library (`project/templates/workbook-baines-simmons/`, artifact https://claude.ai/artifact/3TSvubnBz4WCsS1xD7o3b9, shared with the organisation). The bundled copy is the one to use; it needs no access to anyone's artifacts.

## Steps

1. **Read `reference.md`** in full.
2. **Collect the inputs** in section 2 of `reference.md` from the request or an attached brief, storyboard or deck, and ask once, in one message, only for what is still missing.
   - **Slides first, then the workbook.** The course presentation (the Baines Simmons Course Programme template, https://claude.ai/artifact/SHDDkzfHk9VdKeJmHy4EEZ) is written first. Take the learning outcomes, module names and slide titles from the agreed deck, word for word: outcomes as LO1, LO2 and so on in the deck's order, module names from its programme slide and module dividers, slide titles for the "Follow along" lists and key concept headings. Never ask for learning outcomes separately when a deck exists, and never reword them in the workbook.
   - **No deck yet:** say in your reply that the deck should be built and agreed first. If the workbook is still wanted now, draft each outcome to the slide limit (one assessable verb, about 10 words, two lines of a slide bullet at most) so the slides can use the same wording later.
   - **Test or sample requests** ("randomise the content", "just for testing", "dummy content", "make something up"): ask nothing. Use a plausible made-up Baines Simmons course (for example a human factors, SMS or Part-145 course), 2 modules, Facilitated mode, about 15 to 20 pages, and mark the cover "Sample content for testing". Everything else (template, structure, styles) is exactly as for a real workbook.
   - For a real course, missing content becomes a placeholder in square brackets; never invent regulation references, citations, statistics or case studies.
3. **Plan the pages** in the order of section 0 and 3 of `reference.md`: pages 01 to 03, then pages 04 to 10 repeated for each module, then pages 11 to 14. Work out the final page numbers before filling the module openers' "Follow along" lists.
4. **Create a Design canvas** (a visual design on a canvas, A4 print pages; if the artifacts tools ask what is being made, the answer is a design, never a spreadsheet or document). Name it "[Course name] – Workbook". Install the Master Brand System design system on it if it is available.
5. **Copy the template into the canvas** with its folder layout: `tokens.css`, `support.js`, `fonts/`, `assets/logos/`, `assets/cover-photo.jpg`, and one copy of the right `PageNN.dc.html` for every workbook page, named in reading order (`P01-Cover.dc.html`, `P04-M1-Opener.dc.html`, `P05-M1-Concept1.dc.html` and so on). Publish the files from this skill folder. If they cannot be published from here, copy them with `copy_file` from the design system (slug `13e3984c-9350-431b-8a53-d8c66da9cfd4`, path `project/templates/workbook-baines-simmons/...`) and change `../../styles.css` to the design system stylesheet path and `../../assets/logos/` to the logos' path in the new canvas.
6. **Replace only the text** in each copy: titles, paragraphs, list items, table rows, questions, answers, pill labels, footer course name, version and page number. Add or remove repeated items (a bullet, a table row, a tile, a question, a "Follow along" row) by duplicating or deleting an existing one with its markup unchanged.
7. **Lay out the artboards** on a canvas page called "Workbook", in reading order, five per row (x = 0, 898, 1796, 2694, 3592; rows 1347 px apart), each 818 × 1147.
8. **Check every page** against its template page: nothing overflows the content area (continue on a new page of the same type), body text never below 11 pt, and nothing differs from the template except the content.
9. **Share the canvas link.** Then ask whether a print PDF is needed; if yes, export it and give the printing notes in section 1 of `reference.md`.

## Never

- Make a spreadsheet, Excel or .xlsx file, or a Google Sheet, for a Baines Simmons workbook.
- Design the pages yourself, or start from or borrow from the Baines Simmons proposal template.
- Add a sidebar, running head or thumb tabs.
- Use Royal Blue, em dashes, or body text smaller than 11 pt.
