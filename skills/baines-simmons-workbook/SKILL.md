---
name: baines-simmons-workbook
description: Build Baines Simmons workbooks (delegate workbook, course workbook, training workbook, participant or learner workbook, aide-mémoire) as an A4 Design canvas from the Baines Simmons Workbook Page Library. Use whenever someone asks to build, make, create, generate, draft, design or lay out a Baines Simmons workbook or aide-mémoire, or a workbook for a Baines Simmons course, even when they only say "a BSL workbook", "a course workbook for [course]" or attach a storyboard or slide deck and ask for the workbook. Never use the proposal template for a workbook.
---

# Baines Simmons workbook

Every Baines Simmons workbook is built the same way, from the same page library. Only the course content changes.

Hard rule: every workbook has exactly the structure of the template's "Example workbook" page. Each page is a copy of its template page file with only the text replaced. Never redesign, rebuild from a description, add or drop elements, or change a layout.

## Before anything else

1. Read `reference.md` in this skill folder, in full. It is the process of record: output format, inputs, page sequence, layout, styles, page types, page budget, writing rules and assets. Follow it exactly.
2. Open the master canvas, the "Baines Simmons Workbook Page Library": https://claude.ai/artifact/Mei4fzhvyjG9ckuMexeh4C. Its "Example workbook" page is the visual source of truth: copy its markup, styles and assets; do not redesign. Where its "System spec" page disagrees with `reference.md`, `reference.md` wins.
3. Use the Master Brand System design system (https://claude.ai/artifact/3TSvubnBz4WCsS1xD7o3b9, namespace `master-brand-system`) on the new canvas. Its README's rules also apply (fonts from the system, PDF output, no left-strip containers).

## Steps

1. **Collect the inputs** listed in section 2 of `reference.md`, from the request, an attached brief, storyboard or slide deck first. Ask once, in one message, only for what is still missing. Missing content becomes a clearly marked placeholder in square brackets; never invent regulation references, citations, statistics or case studies.
2. **Plan the pages** in the order of section 3, within the page budget of section 7. Work out the final page numbers before writing the module openers' "Follow along" lists.
3. **Build a new Design canvas** named "[Course name] – Workbook" by copying the template pages from the Master Brand System template library, following section 0 of `reference.md`: `copy_file` each `templates/workbook-baines-simmons/PageNN.dc.html` (with `support.js` and `assets/cover-photo.jpg`) from the design system, slug `13e3984c-9350-431b-8a53-d8c66da9cfd4`, then replace only the text. One 818 × 1147 px artboard per page (A4 trim 794 × 1123 with 3 mm bleed), on a page called "Workbook", five per row.
4. **Compare each page with its template page** side by side. Anything that differs other than the content is a fault: put it back.
5. **Check the fit**: nothing overflows the content area; overflowing pages continue on a new page of the same type. Never shrink body text below 11 pt or squeeze margins.
6. **Share the canvas link.** Then ask whether a print PDF is needed; if yes, export it and give the printing notes from section 1 of `reference.md` (A4 trim, convert to CMYK with the brand values).

## Never

- Start from or borrow from the Baines Simmons proposal template.
- Add a sidebar, running head or thumb tabs.
- Write a page from scratch, or add a page type, container or layout the template does not have.
- Use Royal Blue, em dashes, or text smaller than 11 pt for body copy.
