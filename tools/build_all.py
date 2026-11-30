"""Single-command reproducible entry point for the English to Bangla Dictionary pipeline.

Usage:
  # Offline starter build (no internet or external packages required):
  python3 tools/build_all.py --mode starter

  # Full 5,000+ headword build (requires pip packages + Kaikki JSONL + Tatoeba TSV):
  python3 tools/build_all.py --mode full \
      --kaikki /path/to/kaikki.org-dictionary-English.jsonl \
      --tatoeba /path/to/tatoeba_en_bn.tsv
"""

import argparse
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from config import (
    DEFAULT_ATTRIBUTIONS_PATH,
    DEFAULT_DB_PATH,
    DEFAULT_REPORT_PATH,
    DEFAULT_REVIEW_CSV_PATH,
    FULL_CONTENT_VERSION,
)
from export_review_csv import export_review_csv
from generate_attributions import generate_attributions
from generate_forms import generate_forms_for_entry, load_irregular_forms
from generate_starter_db import build_starter_database
from schema import finalize_database, init_database
from text_norm import make_entry_key, normalize_query
from validate_db import validate_database


def run_full_pipeline(
    db_path: Path,
    kaikki_path: Path,
    tatoeba_path: Path | None,
    cmudict_path: Path | None,
    target_count: int,
) -> None:
    from build_headwords import build_headwords
    from extract_examples import extract_tatoeba_examples
    from extract_relations import extract_wordnet_relations
    from parse_wiktionary import parse_kaikki_jsonl

    headwords = build_headwords(target_count=target_count)
    headword_list = [w for w, _ in headwords]
    headword_set = set(headword_list)

    parsed = parse_kaikki_jsonl(kaikki_path, headword_set, cmudict_path=cmudict_path)
    relations = extract_wordnet_relations(headword_list)
    examples = extract_tatoeba_examples(tatoeba_path, headword_set) if tatoeba_path else {}
    irregulars = load_irregular_forms()

    if db_path.exists():
        db_path.unlink()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    try:
        init_database(conn)
        entry_id_by_key = {}
        sense_id = 1
        example_id = 1

        for idx, (word, rank) in enumerate(headwords, start=1):
            data = parsed.get(word, {})
            ek = make_entry_key(word)
            entry_id_by_key[ek] = idx
            conn.execute(
                """
                INSERT INTO entries(
                    id, entry_key, headword, headword_norm, freq_rank,
                    ipa_us, ipa_uk, bn_phonetic,
                    audio_us_part, audio_us_off, audio_us_len,
                    audio_uk_part, audio_uk_off, audio_uk_len
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, 0, 0, 0, 0, 0)
                """,
                (
                    idx, ek, word, normalize_query(word), rank,
                    data.get("ipa_us"), data.get("ipa_uk"), data.get("bn_phonetic"),
                ),
            )

            senses = data.get("senses", [])
            pos_list = []
            first_sense_id = None
            for s in senses:
                pos_list.append(s["pos"])
                conn.execute(
                    """
                    INSERT INTO senses(
                        id, entry_id, pos, sense_no, bn_meaning, bn_alt,
                        en_definition, register_label, source, review_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sense_id, idx, s["pos"], s["sense_no"], s["bn_meaning"],
                        s.get("bn_alt"), s["en_definition"], s.get("register_label"),
                        s["source"], s.get("review_status", 0),
                    ),
                )
                if first_sense_id is None:
                    first_sense_id = sense_id
                sense_id += 1

            if first_sense_id is not None and ek in examples:
                for en_s, bn_s, src in examples[ek]:
                    conn.execute(
                        "INSERT INTO examples(id, sense_id, en, bn, source) VALUES (?, ?, ?, ?, ?)",
                        (example_id, first_sense_id, en_s, bn_s, src),
                    )
                    example_id += 1

            for form_norm, form_type in generate_forms_for_entry(word, pos_list, irregulars):
                conn.execute(
                    "INSERT OR IGNORE INTO forms(form_norm, entry_id, form_type) VALUES (?, ?, ?)",
                    (form_norm, idx, form_type),
                )

        for ek, rel_list in relations.items():
            eid = entry_id_by_key.get(ek)
            if not eid:
                continue
            for rel_text, rel_type, rank in rel_list:
                rel_eid = entry_id_by_key.get(make_entry_key(rel_text))
                conn.execute(
                    "INSERT INTO relations(entry_id, related_text, related_entry_id, type, rank) VALUES (?, ?, ?, ?, ?)",
                    (eid, rel_text, rel_eid, rel_type, rank),
                )

        now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        meta_rows = [
            ("content_version", FULL_CONTENT_VERSION),
            ("build_date", now),
            ("dataset_mode", "full"),
            ("headword_source", "wordfreq"),
            ("relations_source", "wordnet"),
            ("entries_count", str(len(headwords))),
        ]
        conn.executemany("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)", meta_rows)
        conn.commit()
        finalize_database(conn)
    finally:
        conn.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build dictionary.db, review.csv, report.md, and attributions.json")
    parser.add_argument("--mode", choices=["starter", "full"], default="starter")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--review-csv", type=Path, default=DEFAULT_REVIEW_CSV_PATH)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT_PATH)
    parser.add_argument("--attributions", type=Path, default=DEFAULT_ATTRIBUTIONS_PATH)
    parser.add_argument("--kaikki", type=Path, default=None)
    parser.add_argument("--tatoeba", type=Path, default=None)
    parser.add_argument("--cmudict", type=Path, default=None)
    parser.add_argument("--target-count", type=int, default=5200)
    args = parser.parse_args()

    if args.mode == "starter":
        build_starter_database(args.db)
    else:
        if not args.kaikki:
            raise SystemExit("--kaikki is required in --mode full")
        run_full_pipeline(args.db, args.kaikki, args.tatoeba, args.cmudict, args.target_count)

    exported = export_review_csv(args.db, args.review_csv)
    metrics = validate_database(args.db, args.report)
    generate_attributions(args.db, args.attributions)

    print(f"Build complete ({args.mode} mode): {metrics['total_headwords']} headwords -> {args.db}")
    print(f"Exported {exported} senses to {args.review_csv}")
    print(f"Report: {args.report} | Attributions: {args.attributions}")


if __name__ == "__main__":
    main()
