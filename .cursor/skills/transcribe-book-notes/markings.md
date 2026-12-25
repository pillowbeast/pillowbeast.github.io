# Marked book pages

Extract only the marked spans. Transcribe from the photos.

## Corner marks

The user marks passages with corner brackets:

- **Start:** right-handed corner, opening to the right (`⌈` / `┌`)
- **End:** left-handed corner, opening to the left (`⌋` / `┘`)

A passage may run across two or more pages. Intermediate pages can sit wholly inside the span.

The user may also name start and end words. Confirm those words against the marks. If a named word and a mark disagree, follow the mark and report the mismatch.

## Other marks

- **Exclusion brackets:** text between an inner start/end pair is omitted. Stitch the surrounding marked text.
- **A second opening mark** that the user says to ignore is not a new passage start.
- **Irregular marks** (arrows, checks, scribbles) are not span boundaries unless they clearly match the corner convention. Report them and keep the span between the clear start and end corners.
- If a whole page is marked as included, transcribe that page in full as part of the open span.

## Extraction method

1. Rotate the photo so the printed text is upright.
2. Transcribe the relevant page text first.
3. Keep only the marked span.
4. Crop start marks, end marks, and doubtful letters. If a tight crop misses the mark, recrop a wider band.
5. Stitch multi-page spans in reading order.
6. Preserve paragraph breaks from the print.

## Transcription rules

- Follow the photo. A public or digital edition may help reading; if it disagrees with the photo, keep the photo reading and note the disagreement.
- Preserve printed spelling and historical forms (`Daß`, `Gewußt`, `mußte`).
- Preserve printed quotation marks (`» «` or the marks actually printed).
- Join line-break hyphens (`überwin-` / `den` → `überwinden`).
- Keep genuine printed hyphens (`persönlich-differenzierten`).
- Keep poem line breaks. In blockquotes, end each verse with two spaces or a Markdown hard break so lines stay separate.
- Include punctuation that belongs to the marked sentence when it is printed and visible inside or immediately against the mark.
- Keep a footnote marker that sits inside the span. Omit the footnote body when it sits outside the marks.
- Do not invent a page number, running header, or essay title. If the number is cropped, say so.
- Confirm capitals, umlauts, `ß`, and quote punctuation on a crop when the first glance is unsure.

## Passage Markdown

```markdown
## <visible title or "p. N" or "pp. N–M">

> marked text…
>
> next paragraph if the print has one
```

Use only titles and page numbers that are visible. If neither is visible, use a short locator from the first marked words.

## Survey return

For each photo, report:

- Filename and reading order
- Visible page number, or `cropped`
- Each mark: type (start / end / exclusion / irregular), nearby words, punctuation inside or outside
- Whether the page continues an open span

## Extraction return

- Confirmed start and end, with surrounding words and punctuation
- Visible page numbers and titles
- Full marked passage as Markdown
- Marks treated as exclusions or irregular
- Uncertain readings, with what the photo shows
- Heading suggestion using only visible evidence
