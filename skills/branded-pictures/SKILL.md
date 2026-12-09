---
name: branded-pictures
description: Add the TrustFlight brandmark to the bottom-left corner of one or more images or video clips. Use this skill whenever the user asks to "brand these images", "brand this photo", "brand this clip", "brand this video", "add the brandmark", "add the TrustFlight logo to these pictures/videos", or otherwise requests TrustFlight branding be applied to photos or video clips of training, meetings, events, tradeshows, conferences, animations, social posts, or any other supplied media. Also use it when the photos or clips are in an Outlook email rather than uploaded, e.g. "download the pictures from Shabita's email and brand them", "brand the photos Andy sent this morning", "rebrand the attachments in the ICAO Delegates email". Trigger this skill for every branding request even when the user only sends one file, and even when the request is phrased casually like "can you brand these" or "throw the logo on these".
---

# Branded Pictures and Videos

Apply the TrustFlight brandmark to user-supplied photos and video clips. Output is one branded file per input, saved to `/mnt/user-data/outputs/` and presented to the user.

## When to use

Trigger phrases include, but are not limited to:
- "brand these images" / "brand this image" / "brand this photo"
- "brand this clip" / "brand this video" / "brand this animation"
- "add the brandmark to these pictures"
- "add the TrustFlight logo to these photos/videos"
- "can you brand these"
- "put the logo on these event pictures"

Common contexts: training photos, meeting photos, conference and tradeshow photos, team event photos, attendee photos, social media animations, promotional clips.

## How the branding works

- The brandmark is a square asset with a rounded top-right corner: `assets/brandmark-corner-clean.png`. This is a cleaned version of the original (`brandmark-corner.png`) with antialiased edges and brand-coloured transparent pixels to prevent black halo artefacts when scaling or compositing. Always use the clean version; the original is kept as a reference only.
- It is placed **flush against the bottom-left edge** of the image or video frame (no margin)
- **Image default size:** 15% of the input's width (matches the approved photo example).
- **Video default size:** native brandmark pixel size (251×251), not scaled. Videos use a fixed size because percentage-based scaling reads too small in motion. Do not pass `--width-pct` to `brand_video.py` unless the user explicitly asks for the video brandmark to be scaled.
- The cut-away corner of the brandmark is transparent, so the rounded curve blends naturally into the photo or footage
- One branded output per input file; the original is never modified
- For images, the script applies EXIF orientation before compositing, so portrait photos from phones stay portrait — never rotate or flip user-supplied images
- For videos, the brandmark is overlaid for the full duration of the clip; audio is preserved if present

## Workflow

0. **If the media is in an Outlook email, fetch it first.** Use this step whenever the user points at an email ("from Shabita's email", "the photos Andy sent", "the ICAO Delegates email") instead of uploading files. Skip it when files were uploaded.

   a. **Find the email** with the Outlook connector's `outlook_email_search`. Build the search from what the user said: sender name or address, subject words, and a date window if they gave one ("this morning", "last week"). Look at the results and:
      - ignore the user's own replies (sender is the user) unless they asked for something they sent;
      - prefer emails whose sender, subject and date match the description;
      - **do not** rely on `hasAttachments` in the search results: photos sent from phones are embedded inline and the search reports `hasAttachments: false` for them. Read the candidate email to check.
      If exactly one email clearly fits, use it. If several plausibly fit, list them briefly (sender, subject, date) and ask which one. Never guess between them.

   b. **List its media** by calling `read_resource` on the email's `mail:///messages/...` URI. The result has an `attachments` array with `uri`, `name`, `contentType`, `size` and `isInline`. Keep every entry whose `contentType` starts with `image/` or `video/`, **including inline ones** (`isInline: true`), because that is how phone photos arrive. Drop email signature clutter: inline images under ~20 KB, or with names like `image001.png` / `Outlook-*.png` that are clearly logos or icons. If the email has no photos but the user says "the others I sent", check the other emails in the same conversation (same `conversationId`, or search the same sender and subject) and ask before including them.

   c. **Download each one** by calling `read_resource` on its attachment `uri`. The connector saves the original file and reports where, as `[Image: source: <path>]` (or a similar saved-file path). That file is the untouched original, not a preview, so use it directly. Then stage it under its real name:
      ```bash
      python3 <skill-path>/scripts/stage_attachment.py "<saved path>" "<attachment name>" <staging-dir>
      ```
      `<staging-dir>` is `/mnt/user-data/uploads/` when it exists, otherwise a fresh temporary folder (e.g. the session scratchpad). The script renames clashes (`PHOTO-2026-10-07.jpg`, `PHOTO-2026-10-07-2.jpg`), so two photos with the same name never overwrite each other.
      If a read returns no saved file (for example a large video), tell the user which attachment could not be fetched and ask them to upload it. Do not skip it silently.

   d. Continue with step 1, using the staging folder as the input folder. Mention which email the files came from in the final message (sender, subject, date), so the user can confirm it was the right one.

1. **Identify the input files.** Use the files the user uploaded (`/mnt/user-data/uploads/` when it exists, otherwise wherever the upload landed) or the staging folder from step 0. If the user names specific files, use only those; otherwise brand every image and video they sent.
   - Images: `.jpg`, `.jpeg`, `.png`, `.webp`, `.heic`, `.heif` (HEIC is saved as `.jpg`)
   - Videos: `.mp4`, `.mov`, `.webm`, `.m4v`

2. **Run `brand.py` once for the whole batch.** It picks the right script per file, names every output, and zips two or more:
   ```bash
   python3 <skill-path>/scripts/brand.py <file-or-folder> [...] --out-dir <outputs> \
     --brand "<Brand>" --subject "<Post subject>"
   ```
   - `<skill-path>` is the folder that holds this SKILL.md. Use `python3`, not `python`.
   - `<outputs>` is `/mnt/user-data/outputs/` when it exists; otherwise a fresh folder in the session's scratchpad or temp directory.
   - `--brand` and `--subject` are only needed for two or more files (they name the zip, see step 3). Leave them out for a single file.
   - Output names are fixed by the script: `socials-[sanitised-original-filename]-brandmark.[ext]` (every run of characters other than letters and digits becomes one hyphen; the extension is lowercased). Examples: `20260513_154125.jpg` becomes `socials-20260513-154125-brandmark.jpg`; `Team photo Jersey.jpg` becomes `socials-Team-photo-Jersey-brandmark.jpg`.
   - The script prints `OK` or `FAILED` per file and exits non-zero if anything failed.

   **If a file fails, stop and report it.** Tell the user which file failed and the error. Never brand a file another way (your own Pillow, ImageMagick or ffmpeg command, a canvas, an HTML page or an image generator): results made outside these scripts are the inconsistent ones other users have been getting. Common fixes:
   - `No module named PIL`: run `python3 -m pip install pillow`, then run `brand.py` again.
   - `ffmpeg is not available` (videos only): run `python3 -m pip install imageio-ffmpeg` (or `brew install ffmpeg` on a Mac), then run `brand.py` again. If neither works, brand the images and tell the user the videos need ffmpeg.
   - HEIC on a non-Mac machine: `python3 -m pip install pillow-heif`, then run again.

3. **Zip name.** For two or more outputs, `brand.py` writes **`[Brand] - [Post subject] - [DD-MM-YYYY].zip`** (today's date), e.g. `Redline - ICAO Delegates - 12-10-2026.zip`, when `--brand` and `--subject` are given.

   - **Brand** is the brand the post is for: `TrustFlight`, `Kenyon`, `Redline` or `Baines Simmons`. Work it out from the email (sender domain such as `kenyoninternational.com` or `trustredline.co.uk`, the signature, and what the body asks for, e.g. "post on Kenyon's LinkedIn"). If it is not clear, or the files were uploaded with no context, ask.
   - **Post subject** is a short title (2 to 5 words) for what the post is about. Take it from the email subject with `Re:`/`Fw:` removed; if the subject is empty or unhelpful, take it from the body (e.g. `IATA WSOC Day 2`). If there is nothing to go on, ask.
   The individual files inside the zip keep the `socials-...-brandmark` names. A single branded file is not zipped.

   **Check one result before sharing.** Open one branded image (or a frame of one video) and confirm the brandmark sits flush in the bottom-left corner at the expected size and nothing else changed.

4. **Present the files.** For multiple outputs, share the zip plus the individual branded files (so they preview in the chat); for one output, just the file. Call `present_files` with the branded outputs (or the environment's equivalent file-sharing tool, e.g. `SendUserFile` in Claude Code). Keep the surrounding message brief — the user just wants the files back. Do not narrate the process step by step.

## Requirements

- Python 3.8 or later, run as `python3`. The scripts work on the Python that ships with macOS.
- Pillow (`python3 -m pip install pillow` if missing).
- Videos need ffmpeg: either on PATH, or the portable one from `python3 -m pip install imageio-ffmpeg`. `brand_video.py` finds either.
- HEIC photos use macOS `sips` when available, otherwise `pillow-heif`.
- Colour: photos with an embedded colour profile (iPhone Display P3, Adobe RGB, CMYK) are converted to sRGB and saved tagged sRGB, so the result matches the original on every screen.
- Fetching from email (step 0) needs the Microsoft 365 / Outlook connector to be connected. If it is not available, ask the user to connect it or to upload the files instead.

## Options the scripts accept

`brand_image.py` and `brand_video.py` can also be run on a single file (`python3 <script> <input> <output>`) and accept:

- `--width-pct FLOAT` — override the default size. For images, the default is 0.15 (15% of image width). For videos, the default is native brandmark size (no scaling); pass this flag only if the user explicitly asks for the video brandmark to be a different size.
- `--brandmark PATH` — point to a different brandmark file if needed (rarely required).

## What not to do

- Do not place the brandmark anywhere other than the bottom-left corner.
- Do not add padding/margin between the brandmark and the edge — flush is correct.
- Do not modify, recolor, or redesign the brandmark.
- Do not skip the scripts or composite the file yourself in any other way, even when a script fails: report the failure instead.
- Do not output a single combined file when multiple inputs are supplied — one branded file per input.
- Do not rotate, flip, or re-encode user-supplied media beyond what the scripts already do.
- Do not guess which email the user meant when several match; ask.
- Do not reply to, forward, move, or mark the source email; only read it.
