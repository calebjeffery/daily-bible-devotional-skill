# How this skill was packaged

**daily-bible-devotional** is an agent skill for a multilingual daily Scripture walkthrough built around YouVersion's Verse of the Day.

## Starting point

The skill text was authored as a complete `SKILL.md`: language detection, dated Verse of the Day lookup, three TTS clips, MP3 encoding, and one embedded HTML page with theology, psychology, original-language study, and reflection.

## Packaging choices

1. **Keep `SKILL.md` intact** — the published skill matches the authored instructions, including tool names from the original runtime.
2. **Move lookup tables and page rules to `reference.md`** — BCP-47 codes, YouVersion URL patterns, TTS script rules, and the HTML payload stay one hop from `SKILL.md`.
3. **Ship a template and builder** — `templates/devotional.html` and `scripts/build_devotional.py` produce a single self-contained page with base64 MP3 players.
4. **Document runtime mapping** — hosts without Gemini tool names still follow the same outputs: three MP3 files and one HTML document shown in the host viewer.

## Validation

- [x] `SKILL.md` includes name, description, steps, and gotchas
- [x] HTML builder embeds three MP3 players and all five sections
- [x] RTL languages can set `dir="rtl"`
- [x] No secrets or copyrighted Bible corpora are stored in the repo
