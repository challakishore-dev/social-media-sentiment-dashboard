#!/usr/bin/env python3
"""Convert TweetClaw-style exports into the dashboard CSV shape."""

from __future__ import annotations

import argparse
import csv
import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any


TEXT_FIELDS = (
    "text",
    "tweet_text",
    "tweetText",
    "full_text",
    "fullText",
    "content",
    "message",
)
LABEL_FIELDS = (
    "label",
    "sentiment",
    "sentiment_label",
    "sentimentLabel",
    "polarity",
)
ID_FIELDS = ("id", "tweet_id", "tweetId", "post_id", "postId")
LABELS = {
    "positive": "positive",
    "pos": "positive",
    "1": "positive",
    "negative": "negative",
    "neg": "negative",
    "-1": "negative",
    "neutral": "neutral",
    "neu": "neutral",
    "0": "neutral",
}


def load_records(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            return [dict(row) for row in csv.DictReader(handle)]

    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return []

    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        records: list[dict[str, Any]] = []
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            if isinstance(item, dict):
                records.append(item)
        return records

    if isinstance(value, list):
        return [item for item in value if isinstance(item, dict)]
    if isinstance(value, dict):
        for key in ("tweets", "items", "results", "data", "records"):
            items = value.get(key)
            if isinstance(items, list):
                return [item for item in items if isinstance(item, dict)]
        return [value]
    return []


def first_value(record: dict[str, Any], fields: Iterable[str]) -> str:
    for field in fields:
        value = record.get(field)
        if value is None:
            continue
        text = str(value).strip()
        if text:
            return text
    return ""


def normalize_label(value: str, default_label: str | None) -> str:
    if not value:
        return default_label or ""
    return LABELS.get(value.lower(), "")


def convert_records(
    records: Iterable[dict[str, Any]], default_label: str | None
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    seen: set[str] = set()

    for record in records:
        text = first_value(record, TEXT_FIELDS)
        if not text:
            continue

        label = normalize_label(first_value(record, LABEL_FIELDS), default_label)
        dedupe_key = first_value(record, ID_FIELDS) or text
        if dedupe_key in seen:
            continue

        seen.add(dedupe_key)
        rows.append({"text": text, "label": label})

    return rows


def write_rows(path: Path, rows: Iterable[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("text", "label"))
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert TweetClaw exports to the dashboard CSV format."
    )
    parser.add_argument("input", type=Path, help="TweetClaw JSON, JSONL, or CSV export")
    parser.add_argument(
        "output",
        type=Path,
        nargs="?",
        default=Path("data/raw/social_comments.csv"),
        help="Output CSV path, defaults to data/raw/social_comments.csv",
    )
    parser.add_argument(
        "--default-label",
        choices=("positive", "neutral", "negative"),
        help="Use this label when a row has text but no sentiment",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = convert_records(load_records(args.input), args.default_label)
    write_rows(args.output, rows)
    print(f"Wrote {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
