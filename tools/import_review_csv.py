"""Re-import an edited review.csv into dictionary.db and mark reviewed senses status=1.

Matching key: (entry_key, pos, sense_no).
A row is marked review_status = 1 if its `status` column is '1'/'reviewed'/'true'/'yes',
or if `bn_meaning` was edited compared to the existing database value.
"""

import argparse
import csv
import sqlite3
from pathlib import Path
from typing import Dict

from config import DEFAULT_DB_PATH, DEFAULT_REVIEW_CSV_PATH
from schema import finalize_database

REVIEWED_TOKENS = {"1", "reviewed", "true", "yes", "done", "ok"}


def import_review_csv(db_path: Path, csv_path: Path, mark_all_reviewed: bool = False) -> Dict[str, int]:
    conn = sqlite3.connect(str(db_path))
    stats = {"rows_read": 0, "updated_meaning": 0, "marked_reviewed": 0, "not_found": 0}
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                stats["rows_read"] += 1
                entry_key = (row.get("entry_key") or "").strip()
                pos = (row.get("pos") or "").strip()
                sense_no = int((row.get("sense_no") or "1").strip())
                new_bn = (row.get("bn_meaning") or "").strip()
                new_en = (row.get("en_definition") or "").strip()
                status_raw = (row.get("status") or "0").strip().lower()

                existing = conn.execute(
                    """
                    SELECT s.id, s.bn_meaning, s.en_definition, s.review_status
                    FROM senses s
                    JOIN entries e ON e.id = s.entry_id
                    WHERE e.entry_key = ? AND s.pos = ? AND s.sense_no = ?
                    """,
                    (entry_key, pos, sense_no),
                ).fetchone()

                if existing is None:
                    stats["not_found"] += 1
                    continue

                sense_id, old_bn, old_en, old_status = existing
                meaning_changed = bool(new_bn) and new_bn != old_bn
                en_changed = bool(new_en) and new_en != old_en
                explicitly_reviewed = mark_all_reviewed or (status_raw in REVIEWED_TOKENS)
                new_status = 1 if (explicitly_reviewed or meaning_changed) else old_status

                if meaning_changed or en_changed or new_status != old_status:
                    conn.execute(
                        """
                        UPDATE senses
                        SET bn_meaning = ?, en_definition = ?, review_status = ?
                        WHERE id = ?
                        """,
                        (new_bn or old_bn, new_en or old_en, new_status, sense_id),
                    )
                    if meaning_changed:
                        stats["updated_meaning"] += 1
                    if new_status == 1 and old_status != 1:
                        stats["marked_reviewed"] += 1

        reviewed_total = conn.execute(
            "SELECT COUNT(*) FROM senses WHERE review_status = 1"
        ).fetchone()[0]
        conn.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES('reviewed_senses_count', ?)",
            (str(reviewed_total),),
        )
        conn.commit()
        finalize_database(conn)
        return stats
    finally:
        conn.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Re-import reviewed Bangla meanings from review.csv")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--csv", type=Path, default=DEFAULT_REVIEW_CSV_PATH)
    parser.add_argument(
        "--mark-all-reviewed",
        action="store_true",
        help="Mark every matched row in review.csv as review_status=1",
    )
    args = parser.parse_args()

    stats = import_review_csv(args.db, args.csv, mark_all_reviewed=args.mark_all_reviewed)
    print(
        f"Imported {args.csv}: read={stats['rows_read']}, "
        f"updated_meaning={stats['updated_meaning']}, "
        f"marked_reviewed={stats['marked_reviewed']}, "
        f"not_found={stats['not_found']}"
    )


if __name__ == "__main__":
    main()
