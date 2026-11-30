"""Generate the clearly labelled 220-entry starter dictionary.db offline (Section 14E)."""

import argparse
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from config import DEFAULT_DB_PATH, STARTER_CONTENT_VERSION
from generate_forms import generate_forms_for_entry, load_irregular_forms
from schema import finalize_database, init_database
from starter_data_part1 import STARTER_ENTRIES_PART1
from starter_data_part2 import STARTER_ENTRIES_PART2
from text_norm import make_entry_key, normalize_query


def build_starter_database(db_path: Path = DEFAULT_DB_PATH) -> int:
    all_entries = STARTER_ENTRIES_PART1 + STARTER_ENTRIES_PART2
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
        pending_relations = []

        for entry_id, item in enumerate(all_entries, start=1):
            headword, freq_rank, ipa_us, ipa_uk, bn_phonetic, senses, syns, ants = item
            ek = make_entry_key(headword)
            entry_id_by_key[ek] = entry_id

            conn.execute(
                """
                INSERT INTO entries(
                    id, entry_key, headword, headword_norm, freq_rank,
                    ipa_us, ipa_uk, bn_phonetic,
                    audio_us_part, audio_us_off, audio_us_len,
                    audio_uk_part, audio_uk_off, audio_uk_len
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, 0, 0, 0, 0, 0)
                """,
                (entry_id, ek, headword, normalize_query(headword), freq_rank, ipa_us, ipa_uk, bn_phonetic),
            )

            pos_counters = {}
            pos_list = []
            for pos, bn_meaning, bn_alt, en_def, register_label, examples in senses:
                pos_counters[pos] = pos_counters.get(pos, 0) + 1
                sense_no = pos_counters[pos]
                pos_list.append(pos)
                conn.execute(
                    """
                    INSERT INTO senses(
                        id, entry_id, pos, sense_no, bn_meaning, bn_alt,
                        en_definition, register_label, source, review_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
                    """,
                    (
                        sense_id, entry_id, pos, sense_no, bn_meaning, bn_alt,
                        en_def, register_label, "starter_curated",
                    ),
                )
                for ex_en, ex_bn in examples:
                    conn.execute(
                        "INSERT INTO examples(id, sense_id, en, bn, source) VALUES (?, ?, ?, ?, ?)",
                        (example_id, sense_id, ex_en, ex_bn, "original"),
                    )
                    example_id += 1
                sense_id += 1

            for form_norm, form_type in generate_forms_for_entry(headword, pos_list, irregulars):
                conn.execute(
                    "INSERT OR IGNORE INTO forms(form_norm, entry_id, form_type) VALUES (?, ?, ?)",
                    (form_norm, entry_id, form_type),
                )

            for rank, syn in enumerate(syns, start=1):
                pending_relations.append((entry_id, syn, "syn", rank))
            for rank, ant in enumerate(ants, start=1):
                pending_relations.append((entry_id, ant, "ant", rank))

        for entry_id, rel_text, rel_type, rank in pending_relations:
            rel_eid = entry_id_by_key.get(make_entry_key(rel_text))
            conn.execute(
                "INSERT INTO relations(entry_id, related_text, related_entry_id, type, rank) VALUES (?, ?, ?, ?, ?)",
                (entry_id, rel_text, rel_eid, rel_type, rank),
            )

        senses_cnt = conn.execute("SELECT COUNT(*) FROM senses").fetchone()[0]
        examples_cnt = conn.execute("SELECT COUNT(*) FROM examples").fetchone()[0]
        forms_cnt = conn.execute("SELECT COUNT(*) FROM forms").fetchone()[0]
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        meta_rows = [
            ("content_version", STARTER_CONTENT_VERSION),
            ("build_date", now),
            ("dataset_mode", "starter"),
            ("entries_count", str(len(all_entries))),
            ("senses_count", str(senses_cnt)),
            ("examples_count", str(examples_cnt)),
            ("forms_count", str(forms_cnt)),
            ("reviewed_senses_count", "0"),
        ]
        conn.executemany("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)", meta_rows)
        conn.commit()
        finalize_database(conn)
        return len(all_entries)
    finally:
        conn.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the 220-entry starter dictionary.db")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    args = parser.parse_args()
    count = build_starter_database(args.db)
    print(f"Generated starter database with {count} entries at {args.db}")


if __name__ == "__main__":
    main()
