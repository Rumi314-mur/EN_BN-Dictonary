"""Generate app/src/main/assets/attributions.json from sources actually used in dictionary.db."""

import argparse
import json
import sqlite3
from pathlib import Path
from typing import Dict, List

from config import (
    DEFAULT_ATTRIBUTIONS_PATH,
    DEFAULT_DB_PATH,
    FONT_ATTRIBUTIONS,
    SOURCE_CATALOG,
)


def generate_attributions(db_path: Path, out_path: Path) -> Dict[str, object]:
    conn = sqlite3.connect(str(db_path))
    try:
        used_sources = set()
        for table in ("senses", "examples"):
            for (src,) in conn.execute(f"SELECT DISTINCT source FROM {table}"):
                if src:
                    used_sources.add(src.strip())
        meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
        if meta.get("headword_source"):
            used_sources.add(meta["headword_source"].strip())
        if meta.get("relations_source"):
            used_sources.add(meta["relations_source"].strip())
    finally:
        conn.close()

    data_sources: List[Dict[str, str]] = []
    for src in sorted(used_sources):
        base_key = src.split(":", 1)[0]
        if base_key in SOURCE_CATALOG:
            entry = dict(SOURCE_CATALOG[base_key])
            entry["id"] = src
            data_sources.append(entry)
        else:
            data_sources.append(
                {
                    "id": src,
                    "name": src,
                    "license": "See source documentation",
                    "url": "",
                    "notes": "Recorded directly from dictionary.db provenance column.",
                }
            )

    audio_sources: List[Dict[str, str]] = []
    if meta.get("audio_us_voice"):
        audio_sources.append(
            {
                "accent": "US",
                "voice": meta["audio_us_voice"],
                "license": meta.get("audio_us_license", "Verify voice MODEL_CARD"),
                "url": meta.get("audio_us_url", ""),
            }
        )
    if meta.get("audio_uk_voice"):
        audio_sources.append(
            {
                "accent": "UK",
                "voice": meta["audio_uk_voice"],
                "license": meta.get("audio_uk_license", "Verify voice MODEL_CARD"),
                "url": meta.get("audio_uk_url", ""),
            }
        )

    payload = {
        "content_version": meta.get("content_version", "unknown"),
        "build_date": meta.get("build_date", ""),
        "dataset_mode": meta.get("dataset_mode", "unknown"),
        "database_license": "CC BY-SA 4.0 (adapted dictionary content)",
        "data_sources": data_sources,
        "audio_sources": audio_sources,
        "fonts": FONT_ATTRIBUTIONS,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate attributions.json from dictionary.db")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--out", type=Path, default=DEFAULT_ATTRIBUTIONS_PATH)
    args = parser.parse_args()

    payload = generate_attributions(args.db, args.out)
    print(f"Wrote {args.out} with {len(payload['data_sources'])} data source(s)")


if __name__ == "__main__":
    main()
