"""Export senses from dictionary.db to review.csv for native Bangla speaker review.

Columns match Section 10.7:
entry_key, pos, sense_no, en_definition, bn_meaning, source, status
"""

import argparse
import csv
import sqlite3
from pathlib import Path

from config import DEFAULT_DB_PATH, DEFAULT_REVIEW_CSV_PATH

CSV_COLUMNS = [
    "entry_key",
    "pos",
    "sense_no",
    "en_definition",
    "bn_meaning",
    "source",
    "status",
]


def export_review_csv(db_path: Path, out_csv: Path, only_unreviewed: bool = False) -> int:
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    try:
        where_clause = "WHERE s.review_status = 0" if only_unreviewed else ""
        rows = conn.execute(
            f"""
            SELECT e.entry_key, s.pos, s.sense_no, s.en_definition, s.bn_meaning, s.source, s.review_status
            FROM senses s
            JOIN entries e ON e.id = s.entry_id
            {where_clause}
            ORDER BY e.freq_rank ASC, e.entry_key ASC, s.pos ASC, s.sense_no ASC
            """
        ).fetchall()

        # UTF-8 with BOM so Microsoft Excel / Google Sheets render Bengali script cleanly.
        with out_csv.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_COLUMNS)
            for row in rows:
                writer.writerow(row)
        return len(rows)
    finally:
        conn.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Export dictionary senses to review.csv")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--out", type=Path, default=DEFAULT_REVIEW_CSV_PATH)
    parser.add_argument("--only-unreviewed", action="store_true")
    args = parser.parse_args()

    count = export_review_csv(args.db, args.out, only_unreviewed=args.only_unreviewed)
    print(f"Exported {count} senses to {args.out}")


if __name__ == "__main__":
    main()
