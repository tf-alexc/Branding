# Kenyon proposal template – rules for Claude Code

The process of record, with the template's hard rules, is `PROCESS.md` in this folder; read both before editing, filling or exporting the template. The page system, text and table styles are the Baines Simmons proposal's (`assets/docs/templates/proposal-baines-simmons/CLAUDE-CODE-RULES.md`); when in doubt, copy the matching Baines Simmons page.

## Where the files live
- Pages: `templates/proposal-kenyon/Page01.dc.html` (cover) to `Page30.dc.html` (back cover), each a fixed 816×1056px root (`height`, never `min-height`) with `overflow:hidden`. Canvas: [Kenyon Proposal](https://claude.ai/artifact/7jD72f3YbDo2ZKjDa6WY9Z) (`Main.dc.html` is page 1).
- Print copy: `Kenyon - Proposal - Emergency Response Services -print-.html`, generated from the pages.
- Shared files the pages read: `styles.css` (imports `tokens.css` and `components/bundle.css`), `fonts/*.woff2`, `assets/logos/kenyon-logo-white.svg`, `assets/logos/trustflight-logo-horizontal-white.svg`, `assets/portraits/kenyon/*.jpg`. The globe watermark and the footer brandmark are inline SVG.
- `ProposalKenyon.dc.html` is the previous single-file layout. Do not use it for new proposals.

## Page parts (identical to Baines Simmons)
- Inner page root: `padding:56px 50px 90px`, white, `color:var(--color-graphite)`, `isolation:isolate`. Contents page: `padding:88px 50px`, no running header.
- Running header: Open Sans Bold 7pt, `#9296A0`, uppercase, `letter-spacing:0.08em`, `padding-bottom:14px`, 1px `--border-subtle` rule, `margin-bottom:20px`.
- Footer: absolute at `left:50px;right:50px;bottom:40px`, three-column grid, 7pt `#9296A0`, 1px rule above with `padding-top:14px`; TrustFlight brandmark SVG filled `#7689A2`; "Proposal [OP00000] · V1.0"; Kenyon phone, email and website.
- Watermark: Kenyon globe SVG, 478px, `left:553px;top:793px`, fill `#F8F9FA`, `z-index:-1`, on pp 2–29 only.

## Text styles (identical to Baines Simmons)
- Section title H1: Titillium Web Light 20pt, Midnight, `margin:0 0 20px` (contents page: `0 0 32px`). On a section's first page only; no "Section NN" eyebrow.
- H2: Titillium Web Bold 10.5pt, Midnight, `margin:16px 0 6px`.
- H3 and table labels: Titillium Web Bold 10pt, Sapphire (`--brand-primary`).
- Body, lists: Open Sans 9pt, line-height 1.4, Graphite; paragraphs `margin:0 0 8px`. List markers Sapphire.
- Notes and footnotes: 7.5pt, line-height 1.4, `--text-muted`.
- No all caps (except the running header, cover pill and placeholder label). Never em dashes. Left-aligned, never justified.
- Links: every URL, email and phone number is a live `<a>` (`https://`, `mailto:`, `tel:+` digits only), `text-decoration:none`.
- Messaging: Kenyon is the crisis response capability of TrustFlight, the "Aerospace Safety Intelligence Platform", never a subsidiary, division or business unit. Never write "TrustFlight Group", "a TrustFlight company" or "TrustFlight Services", and never name competitors in customer-facing copy.

## Tables (identical to Baines Simmons)
- CSS grid, never `<table>`. Wrapper: `border:1px solid var(--border-subtle);border-radius:10px;overflow:hidden;margin-bottom:18px`.
- Every row is its own `display:grid` with the same fixed `grid-template-columns`.
- Header row: `background:var(--brand-primary)`, Titillium Web 700, white, 8pt, line-height 1.25, one line high. Cells `padding:6px 8px`.
- Body rows: `border-top:1px solid var(--border-subtle)`, 8pt, line-height 1.3, cells `padding:6px 8px`; extra columns `border-left:1px solid var(--border-subtle)`.
- Group rows: `background:var(--surface-sunken)`, Titillium Bold 8.5pt, Sapphire.
- Tables are full-width, never side by side. Add rows by duplicating an existing row. A table that continues on the next page repeats its header row.

## PDF export (mandatory recipe)
1. **Canvas:** Export › All artboards (.pdf).
2. **Local:** regenerate the print copy (each page's markup inside `<div class="sheet" id="pNN">`, `@page{size:8.5in 11in;margin:0}`, `.sheet{width:8.5in;height:11in;overflow:hidden;break-after:page}`, `<link rel="stylesheet" href="../../styles.css">`, `style-before` turned into `::before` rules, contents links as `#pNN`, no scripts), serve the system folder locally and print to PDF from Chrome: US Letter, margins None, Background graphics ON.
3. **Keep the PDF light:** `text-rendering:geometricPrecision`, `font-kerning:normal`, solid pre-blended colours only (see PROCESS.md Export). Never `doc-page.js` or any re-render script.
4. **Verify:** the page count at 8.5×11in; only OpenSans-* and TitilliumWeb-* fonts, embedded, no Type 3; no `/SMask` or `/FunctionType 4`; fractional letter positions; text selectable; ≤ 5 MB; nothing touching a running header or footer.
- Always offer a .docx alongside the PDF.

## File naming
- `[Brand] - [Doc type] - [Doc title]`, e.g. `Kenyon - Proposal - Emergency Response Services`.
- Exception: the exported proposal PDF is named `Proposal - Kenyon - [Proposal Title] - [Client]`.
