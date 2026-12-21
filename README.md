# Daily Bible Devotional Skill

An agent skill that walks through YouVersion's Verse of the Day in the user's language: surrounding context, a theological frame, a psychological lens, Hebrew or Greek word study, an expanded literal rendering, and three MP3 clips embedded in one HTML page with native audio players.

## What this skill does

When someone asks for today's verse or a daily devotional, the agent:

1. Detects the user's language and confirms the exact YouVersion Verse of the Day for their local calendar date
2. Uses the NLT for English, or YouVersion's primary readable translation for other languages
3. Generates three spoken clips (verse, original language, expanded literal rendering) and encodes them to MP3
4. Builds one localized, light/dark-aware HTML page with all five devotional sections and `<audio controls>` players
5. Keeps the chat reply brief, then supports follow-up prayers, laments, or wider-passage renderings

## Install

### Cursor personal skills

```powershell
# Windows
Copy-Item -Recurse -Force ".\skill" "$env:USERPROFILE\.cursor\skills\daily-bible-devotional"
```

```bash
# macOS / Linux
cp -r skill ~/.cursor/skills/daily-bible-devotional
```

### Project skill

Copy `skill/` into `.cursor/skills/daily-bible-devotional/` at the project root.

Invoke it by asking for **verse of the day**, **today's verse**, **daily devotional**, or **Bible devotional time**.

## Prerequisites

- Web search, so the agent can confirm the dated YouVersion reference and the original-language text
- A text-to-speech tool that accepts BCP-47 language codes
- `ffmpeg` with `libmp3lame` for WAV-to-MP3 encoding
- Python 3 to embed the MP3 files in the HTML page
- A host that can display a local HTML file (Canvas or equivalent)

The skill text names Gemini-style tools (`text_to_speech:generate_speech`, `google:show_file`, `execute_bash`). On another runtime, map those to the host's speech, file-display, and shell tools. Keep the same outputs: three MP3 clips and one embedded HTML page.

## Repository layout

```
daily-bible-devotional-skill/
├── README.md
├── LICENSE
├── skill/
│   ├── SKILL.md                      # Agent instructions
│   ├── reference.md                  # Dates, translations, TTS, HTML rules
│   ├── examples.md                   # Sample triggers and chat replies
│   ├── templates/
│   │   └── devotional.html           # Light/dark HTML shell
│   └── scripts/
│       └── build_devotional.py       # Embed MP3s and write the page
└── docs/
    └── CREATION-PROCESS.md
```

## Build a page locally

```bash
python3 skill/scripts/build_devotional.py \
  --payload path/to/payload.json \
  --verse-mp3 path/to/verse.mp3 \
  --original-mp3 path/to/original.mp3 \
  --literal-mp3 path/to/literal.mp3 \
  --output path/to/ref_devotional.html
```

See [skill/reference.md](skill/reference.md) for the payload shape.

## License

MIT — see [LICENSE](LICENSE).

YouVersion, bible.com, and Bible translation texts remain the property of their respective publishers. This repository ships the skill and page template only.
