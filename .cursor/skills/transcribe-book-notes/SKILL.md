---
name: transcribe-book-notes
description: >-
  Transcribe a book-notes folder into Markdown via subagents: handwritten notebook
  pages plus photos of marked book pages. Use when the user provides a folder with
  a handwritten subfolder and a book-page photo folder, or asks to transcribe
  handwritten notes, marked passages, corner marks, or book excerpts.
---

# Transcribe book notes

Parent orchestrates. Subagents transcribe. Review every result against the photos before saving.

Do not publish to the website, assemble a review, or invent missing text unless the user asks.

## Input folder

The user provides one folder with two subfolders:

```text
<book-folder>/
  handwritten/     # notebook / handwriting photos
  pages/           # book-page photos with marks
```

Accept close name variants (`handwriting`, `notes`, `book`, `book-pages`, `pictures`). If the layout is unclear, list the folder and ask once.

Image types: `.jpg`, `.jpeg`, `.png`, `.webp`, `.heic`, `.tif`, `.tiff`. Sort each subfolder by filename.

## Output

Write the transcription to `<book-folder>/index.md`, the same page filename used by the other book folders.

`index.md` holds:

1. Handwritten notebook text
2. Marked book excerpts
3. A short closing section for uncertain readings, irregular marks, and cropped page numbers

Keep source photos unchanged. Work copies go under `/tmp/book-notes-<slug>/`.

## Workflow

Copy and track:

```text
Transcription progress:
- [ ] 1. Inventory the folder
- [ ] 2. Prepare upright work copies
- [ ] 3. Launch handwritten subagent(s)
- [ ] 4. Survey book-page marks and group passages
- [ ] 5. Launch passage-extraction subagent(s)
- [ ] 6. Review every result against the photos
- [ ] 7. Write `index.md` and report
```

### 1. Inventory

List both subfolders. Note photo count, likely order, and whether any page is sideways.

Read [handwritten.md](handwritten.md) before notebook work and [markings.md](markings.md) before book-page work.

### 2. Prepare work copies

Run the helper (execute, do not only read it):

```bash
python3 .cursor/skills/transcribe-book-notes/scripts/prepare_images.py \
  --src "<book-folder>/handwritten" \
  --out /tmp/book-notes-<slug>/handwritten

python3 .cursor/skills/transcribe-book-notes/scripts/prepare_images.py \
  --src "<book-folder>/pages" \
  --out /tmp/book-notes-<slug>/pages
```

The script applies EXIF orientation and writes upright JPEGs. If a page is still sideways, rotate it in the work dir before attaching it.

### 3–5. Subagents

Use `generalPurpose` via the Task tool. Attach the relevant photos with `file_attachments`. Put full absolute paths in the prompt. Tell every subagent:

- Return Markdown to the parent
- Do not edit the website, the source folder, or `index.md`
- Follow the photos; external texts are reading aids only

Launch independent batches in parallel in one message. Use the prompt templates in [subagents.md](subagents.md).

**Handwritten:** one subagent for up to ~4 notebook pages; split larger sets into sequential batches.

**Book pages:** first a survey subagent (or one survey per ~8 pages) that maps marks, visible page numbers, and start/end words. Then group passages:

- A right-handed corner starts a span; a left-handed corner ends it
- An open span continues across following photos until the matching end
- A page wholly inside a span belongs to that passage
- Several passages may share one page

Then launch one extraction subagent per passage group. Parallelize groups that do not share photos.

### 6. Review

For each returned transcription, inspect the source photos and crops of start marks, end marks, and doubtful letters. Tight crops often miss marks; recrop wider if needed.

Reject or correct a result when:

- Start or end words do not match the marks
- Printed spelling, quotes, or punctuation were modernized
- A continuation page was dropped or unmarked text was included
- Page numbers or titles were invented

If a subagent reports irregular marks, confirm them on the photo and record the decision in `index.md`.

### 7. Save and report

Write `index.md` in the provided folder. Report the Markdown to the user, plus a short list of uncertainties. Do not restate already-delivered passages as new.

Leave `content/book/` untouched unless the user asks to turn the notes into a site review. If they do, follow the existing book `index.md` front matter and keep the transcription body.

## Defaults

- Preserve the writer's wording in handwritten notes, including idiosyncratic spelling
- Preserve printed book spelling, historical forms, and quotation marks
- Join line-break hyphens; keep genuine printed hyphens
- Keep poem line breaks
- Keep footnote markers that sit inside a mark; omit footnote bodies outside the marks
- Do not invent page numbers, essay titles, or missing words
- Include punctuation that belongs to the marked sentence when it is printed and visible

## Additional resources

- Handwritten rules: [handwritten.md](handwritten.md)
- Marking rules and extraction method: [markings.md](markings.md)
- Subagent prompt templates: [subagents.md](subagents.md)
- Output examples: [examples.md](examples.md)
