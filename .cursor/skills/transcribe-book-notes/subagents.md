# Subagent prompts

Fill the placeholders. Attach every photo the subagent must see. Require a Markdown reply to the parent.

## Handwritten batch

```text
Transcribe handwritten notebook pages into Markdown. Return the result to the parent.
Do not edit the website, the source folder, or `index.md`.

Photos, in reading order:
1. <absolute path>
2. <absolute path>

Rules:
- Read the skill notes at <repo>/.cursor/skills/transcribe-book-notes/handwritten.md
- Rotate each photo upright. Crop and upscale unclear lines.
- Transcribe the main handwriting. Omit crossed-out words and use the replacements.
- Leave second-color editorial notes out unless they are the only text.
- Keep the writer's spelling and wording.
- Italicize book titles. Use blockquotes for quoted passages.
- If a word is illegible, write [unclear] and describe the strokes.

Return:
- Markdown for these pages
- Replacements applied
- Second-color notes omitted
- Uncertain readings
```

## Book-page survey

```text
Survey marked book-page photos. Do not extract full passages yet.
Return a mark map to the parent. Do not edit any files.

Photos, in filename order:
1. <absolute path>
...

Rules:
- Read <repo>/.cursor/skills/transcribe-book-notes/markings.md
- Rotate each photo upright.
- Right-handed corners start a passage; left-handed corners end it.
- Report exclusion brackets, extra opening marks, and irregular marks separately.
- Do not invent page numbers or titles.

Return, for each photo:
- filename
- visible page number or "cropped"
- visible title / running header or "not visible"
- each mark with nearby words
- whether the page looks like a continuation of an open span
```

## Passage extraction

```text
Extract the marked passage(s) from these book-page photos.
Return Markdown to the parent. Do not edit the website, the source folder, or `index.md`.

Photos, in reading order:
1. <absolute path> — <survey notes>
2. <absolute path> — <survey notes>

User / survey locators:
- start: <word or "from the start mark">
- end: <word or "at the end mark">
- exclusions: <none, or inner words>
- ignore: <none, or extra marks>

Rules:
- Read <repo>/.cursor/skills/transcribe-book-notes/markings.md
- Rotate upright. Transcribe the page first, then keep only the marked span.
- Confirm every mark with a crop. Recrop wider if a tight crop misses.
- Preserve printed spelling, quotes, poem line breaks, and genuine hyphens.
- Join line-break hyphens.
- Follow the photo if any external text disagrees.
- Do not invent page numbers or titles.

Return:
- confirmed start and end, with punctuation
- visible page numbers and titles
- full marked passage as Markdown
- irregular or exclusion marks and how you treated them
- uncertain readings
- heading suggestion
```
