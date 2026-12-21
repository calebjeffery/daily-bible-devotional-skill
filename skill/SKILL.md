---
name: daily-bible-devotional
description: Delivers a daily Bible devotional in the user's language using YouVersion's Verse of the Day (NLT by default for English, or a well-regarded modern equivalent for other languages), combining biblical theology, psychology, original-language word study (Hebrew or Greek), an expanded literal rendering, and MP3-encoded audio clips inside an embedded HTML devotional page with media players. Use in any language when the user asks for "verse of the day", "today's verse", "daily devotional", "Bible devotional time", or wants to walk through a daily Scripture passage with context, original language, and audio.
---

# Daily Bible Devotional

A multilingual guided daily Scripture devotional delivered in the voice of a pastor well-versed in biblical theology and psychology. It responds in the user's language, pairing YouVersion's daily verse with surrounding context, devotional insight (theological frame and psychological lens), original-language word study (Hebrew or Greek), an expanded literal rendering in the user's language, and MP3-encoded spoken audio clips inside an embedded HTML devotional page with native `<audio controls>` players.

## When to Use

  - The user asks (in any language) for "verse of the day", "today's verse", "daily devotional", or "Bible devotional time".
  - The user wants a theological and psychological walkthrough of YouVersion's daily verse with Hebrew or Greek word studies and audio.
  - The user follows up asking for an expanded literal translation of the surrounding passage or an audio recording of a prayer.

## Steps

1.  **Detect the user's language and identify today's exact YouVersion Verse of the Day:**
    - Respond in the same language the user used (or explicitly requested).
    - For English, use the **NLT** (New Living Translation). For other languages, use YouVersion's primary natural, readable translation in that language (or note the version used, and include NLT if requested).
    - Anchor to the user's current local date.
    - Run targeted web searches including the exact local date (for example, `"<Month Day, Year>" "Verse of the Day" site:bible.com`, localized `bible.com/<lang>/verse-of-the-day` pages, or YouVersion Verse of the Day reading plans) to confirm the exact reference for that calendar day rather than relying solely on cached landing pages that may still display the previous day.
    - Verify the exact wording of the verse and its surrounding context in the target translation, plus the original Koine Greek (NT) or Masoretic Hebrew (OT) text.

2.  **Generate all three audio clips and encode them to MP3:**
    - Expand `text_to_speech:generate_speech` if not yet loaded, then generate all three warm, unhurried pastoral audio clips in parallel:
        - `<ref>_verse` using the BCP-47 language code matching the user's language (for example, `en-US`, `es-ES`, `pt-BR`, `ko-KR`, `fr-FR`, `zh-CN`, etc.) and a natural pastoral voice such as `Charon`.
        - `<ref>_hebrew` (`he-IL`) or `<ref>_greek` (`el-GR`) for the original-language passage.
        - `<ref>_expanded_literal` using the BCP-47 language code matching the user's language.
    - Convert each generated WAV file from `user_uploaded_files/ttl=63d/tool_generated/` to MP3 using `ffmpeg` via `execute_bash`: `ffmpeg -y -loglevel error -i "<input>.wav" -codec:a libmp3lame -qscale:a 4 "<output>.mp3"`.

3.  **Build and display the embedded HTML devotional page with MP3 players:**
    - Base64-encode the three `.mp3` files using Python and embed them inside native HTML5 `<audio controls preload="metadata" src="data:audio/mpeg;base64,..."></audio>` players in a single clean, responsive, light/dark-aware HTML document saved to `artifacts/file_generation/ttl=63d/output/<ref>_devotional.html` (setting `<html lang="...">` and `dir="rtl"` when appropriate for RTL languages like Arabic or Hebrew).
    - Localize all headings, labels, and UI text into the user's language and include ALL devotional sections together inside that HTML page:
        1. **Verse of the Day** (in the target translation) with its `<audio controls>` player.
        2. **Context & Devotional Insight:** the surrounding verses in the target translation, a **Theological Frame** (historical setting, literary flow, and core gospel truth), and a **Psychological Lens** (human dynamics such as secure vs. anxious attachment, nervous system safety, avoiding spiritual bypassing, raw lament, or tender presence).
        3. **Original Language (Biblical Hebrew or Koine Greek)** with transliteration, `<audio controls>` player, token vs. unique root word count, and a clean table of every unique word/lemma with transliteration, grammatical form/note, and meaning in the user's language.
        4. **Expanded Literal Rendering** (in the user's language) with its `<audio controls>` player.
        5. **Reflection** with one grounded, open-ended question in the user's language inviting honest engagement or prayer from belonging rather than striving.
    - Call `google:show_file` on that HTML file so the complete devotional and embedded MP3 media players render together in Canvas. Do not substitute bare file chips for the HTML player.

4.  **Keep the accompanying chat message brief and warm:**
    - In the user's language, briefly announce today's date, verse reference, and confirm the embedded devotional page with all three MP3 players and insights is ready in Canvas.

5.  **Support Follow-Ups:**
    - If the user asks to expand the literal translation to the wider context passage, write or pray a Psalm-like lament, or expand the Lord's Prayer, maintain the same pastoral, theology-plus-psychology posture in the user's language and encode any requested audio clips to MP3 inside an embedded HTML `<audio controls>` devotional page.

## Gotchas

  - **Timezone lag on YouVersion:** Early in the morning in eastern time zones (such as Australia), `bible.com/verse-of-the-day` can still serve the previous day's verse. Always verify by searching for the user's exact local calendar date.
  - **Avoid fabricating original-language text:** Verify the exact Hebrew or Greek wording via search before generating the word table and audio script.
  - **Match TTS language codes:** Always set `language_code` to match the spoken language of each clip (`he-IL` for Hebrew, `el-GR` for Greek, and the appropriate BCP-47 code for the user's language on the verse and expanded literal clips).
  - **Bundle insights with audio:** Always place the full devotional insight (context, theology, psychology, word table, reflection) inside the same embedded HTML document as the three `<audio controls>` MP3 players.
  - **Distinct audio filenames:** Give each `text_to_speech:generate_speech` call a unique `file_name` and generate the three clips in parallel.
  - **Plain-text TTS scripts:** Pass only plain spoken text to `text_to_speech:generate_speech` (no Markdown, headers, or bullets), spelling out chapter and verse numbers as they should be read aloud.
