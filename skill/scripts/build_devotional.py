#!/usr/bin/env python3
"""Build a self-contained daily devotional HTML page with embedded MP3 players."""

from __future__ import annotations

import argparse
import base64
import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = ROOT / "templates" / "devotional.html"

DEFAULT_LABELS = {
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
    "unique_roots": "Unique roots",
}


def audio_tag(mp3_path: Path) -> str:
    data = base64.b64encode(mp3_path.read_bytes()).decode("ascii")
    return (
        '<audio controls preload="metadata" '
        f'src="data:audio/mpeg;base64,{data}"></audio>'
    )


def word_table(rows: list[dict], labels: dict[str, str]) -> str:
    head = (
        "<table><thead><tr>"
        f"<th>{html.escape(labels['lemma'])}</th>"
        f"<th>{html.escape(labels['transliteration'])}</th>"
        f"<th>{html.escape(labels['form'])}</th>"
        f"<th>{html.escape(labels['meaning'])}</th>"
        "</tr></thead><tbody>"
    )
    body = []
    for row in rows:
        body.append(
            "<tr>"
            f"<td>{html.escape(str(row.get('lemma', '')))}</td>"
            f"<td>{html.escape(str(row.get('transliteration', '')))}</td>"
            f"<td>{html.escape(str(row.get('form', '')))}</td>"
            f"<td>{html.escape(str(row.get('meaning', '')))}</td>"
            "</tr>"
        )
    return head + "".join(body) + "</tbody></table>"


def fill(template: str, mapping: dict[str, str]) -> str:
    out = template
    for key, value in mapping.items():
        out = out.replace("{{" + key + "}}", value)
    leftover = [part for part in out.split("{{")[1:] if "}}" in part]
    if leftover:
        missing = ", ".join(sorted({item.split("}}", 1)[0] for item in leftover}))
        raise SystemExit(f"Template placeholders left unfilled: {missing}")
    return out


def build(payload: dict, verse_mp3: Path, original_mp3: Path, literal_mp3: Path) -> str:
    labels = {**DEFAULT_LABELS, **payload.get("labels", {})}
    direction = payload.get("dir", "ltr")
    if direction not in {"ltr", "rtl"}:
        raise SystemExit("payload.dir must be 'ltr' or 'rtl'")

    mapping = {
        "LANG": html.escape(str(payload.get("lang", "en"))),
        "DIR": direction,
        "TITLE": html.escape(str(payload.get("title", "Daily Bible Devotional"))),
        "DATE_LABEL": html.escape(str(payload.get("date_label", ""))),
        "REFERENCE": html.escape(str(payload.get("reference", ""))),
        "TRANSLATION": html.escape(str(payload.get("translation", ""))),
        "VERSE_TEXT": html.escape(str(payload.get("verse_text", ""))),
        "CONTEXT_TEXT": html.escape(str(payload.get("context_text", ""))),
        "THEOLOGICAL_FRAME": html.escape(str(payload.get("theological_frame", ""))),
        "PSYCHOLOGICAL_LENS": html.escape(str(payload.get("psychological_lens", ""))),
        "ORIGINAL_LANGUAGE_NAME": html.escape(str(payload.get("original_language_name", ""))),
        "ORIGINAL_TEXT": html.escape(str(payload.get("original_text", ""))),
        "TRANSLITERATION": html.escape(str(payload.get("transliteration", ""))),
        "TOKEN_COUNT": html.escape(str(payload.get("token_count", ""))),
        "UNIQUE_ROOT_COUNT": html.escape(str(payload.get("unique_root_count", ""))),
        "EXPANDED_LITERAL": html.escape(str(payload.get("expanded_literal", ""))),
        "REFLECTION": html.escape(str(payload.get("reflection", ""))),
        "LABEL_VERSE": html.escape(labels["verse"]),
        "LABEL_CONTEXT": html.escape(labels["context"]),
        "LABEL_THEOLOGY": html.escape(labels["theology"]),
        "LABEL_PSYCHOLOGY": html.escape(labels["psychology"]),
        "LABEL_ORIGINAL": html.escape(labels["original"]),
        "LABEL_LITERAL": html.escape(labels["literal"]),
        "LABEL_REFLECTION": html.escape(labels["reflection"]),
        "LABEL_LISTEN": html.escape(labels["listen"]),
        "LABEL_TOKENS": html.escape(labels["tokens"]),
        "LABEL_UNIQUE_ROOTS": html.escape(labels["unique_roots"]),
        "VERSE_AUDIO": audio_tag(verse_mp3),
        "ORIGINAL_AUDIO": audio_tag(original_mp3),
        "LITERAL_AUDIO": audio_tag(literal_mp3),
        "WORD_TABLE": word_table(payload.get("word_table") or [], labels),
    }
    return fill(TEMPLATE_PATH.read_text(encoding="utf-8"), mapping)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--payload", required=True, type=Path)
    parser.add_argument("--verse-mp3", required=True, type=Path)
    parser.add_argument("--original-mp3", required=True, type=Path)
    parser.add_argument("--literal-mp3", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    payload = json.loads(args.payload.read_text(encoding="utf-8"))
    html_doc = build(payload, args.verse_mp3, args.original_mp3, args.literal_mp3)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html_doc, encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()
