# Daily Bible Devotional — Reference

Use this file after `SKILL.md` when you need lookup patterns, language codes, TTS rules, or the HTML payload.

## Local date and YouVersion lookup

Anchor to the **user's local calendar date**, not UTC, unless the user is clearly speaking from UTC.

Search with the exact date in the user's language when possible:

```
"<Month Day, Year>" "Verse of the Day" site:bible.com
"<Day Month Year>" site:bible.com/<lang>/verse-of-the-day
YouVersion Verse of the Day <Month Day, Year>
```

Useful pages:

| Language | Starting URL |
|---|---|
| English | `https://www.bible.com/verse-of-the-day` |
| Localized | `https://www.bible.com/<lang>/verse-of-the-day` |

Early morning in eastern time zones (Australia, New Zealand, much of Asia) can still show yesterday's verse on a cached landing page. Prefer a search hit that names today's date.

## Translations

| User language | Default text |
|---|---|
| English | NLT (New Living Translation) |
| Other languages | YouVersion's primary natural, readable translation in that language |

If the user asks for NLT in a non-English session, include NLT alongside the local translation. Always name the version you used.

Verify:

1. The verse wording in the target translation
2. The surrounding context passage in the same translation
3. Masoretic Hebrew for the Old Testament, or Koine Greek for the New Testament

Do not invent Hebrew or Greek. If a source cannot be confirmed, say so and stop before the word table and original-language audio.

## BCP-47 language codes

Use the spoken language of **that clip**, not the UI language of the host.

| Clip | Code |
|---|---|
| English verse / expanded literal | `en-US` |
| Spanish | `es-ES` |
| Portuguese (Brazil) | `pt-BR` |
| Korean | `ko-KR` |
| French | `fr-FR` |
| Chinese (Simplified) | `zh-CN` |
| Arabic | `ar-SA` (or the user's regional code) |
| Hebrew original | `he-IL` |
| Greek original | `el-GR` |

Set `<html lang="...">` to the user's language. Set `dir="rtl"` for Arabic, Hebrew, Persian, Urdu, and other RTL languages.

## Audio filenames and encoding

Generate the three clips in parallel with distinct `file_name` values:

- `<ref>_verse`
- `<ref>_hebrew` or `<ref>_greek`
- `<ref>_expanded_literal`

`<ref>` is a filesystem-safe slug, for example `john-3-16` or `psalm-23-1`.

TTS scripts are plain spoken text only: no Markdown, headings, or bullets. Spell chapter and verse numbers as they should be read aloud (`John chapter three, verse sixteen`).

Convert WAV to MP3:

```bash
ffmpeg -y -loglevel error -i "<input>.wav" -codec:a libmp3lame -qscale:a 4 "<output>.mp3"
```

On Gemini-style hosts, WAV files often land in `user_uploaded_files/ttl=63d/tool_generated/`. Write the finished HTML to `artifacts/file_generation/ttl=63d/output/<ref>_devotional.html`.

## HTML page requirements

One document contains every section and all three players:

1. Verse of the Day + player
2. Context and devotional insight (surrounding verses, Theological Frame, Psychological Lens)
3. Original language + transliteration + player + token/unique-root counts + lemma table
4. Expanded literal rendering + player
5. One reflection question

Localize headings, labels, and table headers. Embed audio as:

```html
<audio controls preload="metadata" src="data:audio/mpeg;base64,..."></audio>
```

Show the HTML in the host viewer (`google:show_file` on Gemini-style hosts). Do not replace the page with bare file chips.

Build the page with:

```bash
python3 skill/scripts/build_devotional.py \
  --payload payload.json \
  --verse-mp3 verse.mp3 \
  --original-mp3 original.mp3 \
  --literal-mp3 literal.mp3 \
  --output <ref>_devotional.html
```

The template lives at `skill/templates/devotional.html`.

## Payload shape

```json
{
  "lang": "en",
  "dir": "ltr",
  "title": "Daily Bible Devotional",
  "date_label": "Tuesday, 22 December 2026",
  "reference": "John 3:16",
  "translation": "NLT",
  "verse_text": "...",
  "context_text": "...",
  "theological_frame": "...",
  "psychological_lens": "...",
  "original_language_name": "Koine Greek",
  "original_text": "...",
  "transliteration": "...",
  "token_count": 0,
  "unique_root_count": 0,
  "word_table": [
    {
      "lemma": "...",
      "transliteration": "...",
      "form": "...",
      "meaning": "..."
    }
  ],
  "expanded_literal": "...",
  "reflection": "...",
  "labels": {
    "verse": "Verse of the Day",
    "context": "Context & Devotional Insight",
    "theology": "Theological Frame",
    "psychology": "Psychological Lens",
    "original": "Original Language",
    "literal": "Expanded Literal Rendering",
    "reflection": "Reflection",
    "listen": "Listen",
    "lemma": "Lemma",
    "transliteration": "Transliteration",
    "form": "Form",
    "meaning": "Meaning",
    "tokens": "Tokens",
    "unique_roots": "Unique roots"
  }
}
```

Translate every `labels` value into the user's language.

## Pastoral posture

Speak as a pastor fluent in biblical theology and psychology:

- Belonging over striving
- No spiritual bypassing of grief, fear, or anger
- Name attachment, nervous-system safety, lament, and tender presence when the text actually supports them
- One open reflection question, not a worksheet

Follow-ups (wider literal rendering, Psalm-like lament, expanded Lord's Prayer) keep the same posture, language, MP3 encoding, and embedded HTML player page.
