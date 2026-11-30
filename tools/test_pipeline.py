"""Unit and integration tests for the Milestone 1 Python data pipeline."""

import csv
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from export_review_csv import CSV_COLUMNS, export_review_csv
from generate_attributions import generate_attributions
from generate_starter_db import build_starter_database
from import_review_csv import import_review_csv
from text_norm import contains_bengali, normalize_query
from validate_db import validate_database


class TestPipeline(unittest.TestCase):
    def test_normalization_and_bengali_detection(self) -> None:
        self.assertEqual(normalize_query("  Café   "), "cafe")
        self.assertEqual(normalize_query("don’t—stop"), "don't-stop")
        self.assertEqual(normalize_query("  Run   Fast "), "run fast")
        self.assertTrue(contains_bengali("দৌড়ানো"))
        self.assertFalse(contains_bengali("running"))

    def test_starter_db_and_review_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            db_path = tmp_dir / "dictionary.db"
            csv_path = tmp_dir / "review.csv"
            report_path = tmp_dir / "report.md"
            attr_path = tmp_dir / "attributions.json"

            count = build_starter_database(db_path)
            self.assertGreaterEqual(count, 200)

            conn = sqlite3.connect(str(db_path))
            try:
                # Foreign key integrity
                self.assertEqual(conn.execute("PRAGMA foreign_key_check;").fetchall(), [])
                # Required test words exist
                for word in ("run", "receive", "bet", "better", "good"):
                    row = conn.execute("SELECT id FROM entries WHERE entry_key = ?", (word,)).fetchone()
                    self.assertIsNotNone(row, f"Missing required entry: {word}")
                # Irregular inflections exist
                ran_row = conn.execute(
                    """
                    SELECT e.entry_key, f.form_type FROM forms f
                    JOIN entries e ON e.id = f.entry_id
                    WHERE f.form_norm = 'ran'
                    """
                ).fetchone()
                self.assertEqual(ran_row, ("run", "past tense"))
                # All starter senses begin unreviewed (review_status = 0)
                reviewed = conn.execute("SELECT COUNT(*) FROM senses WHERE review_status = 1").fetchone()[0]
                self.assertEqual(reviewed, 0)
            finally:
                conn.close()

            # Export review.csv and verify exact columns
            exported = export_review_csv(db_path, csv_path)
            self.assertGreater(exported, 200)
            with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[0], CSV_COLUMNS)

            # Simulate native speaker reviewing first 2 rows
            rows[1][6] = "1"
            rows[2][4] = rows[2][4] + " (যাচাইকৃত)"
            rows[2][6] = "1"
            with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
                csv.writer(f).writerows(rows)

            stats = import_review_csv(db_path, csv_path)
            self.assertEqual(stats["marked_reviewed"], 2)
            self.assertEqual(stats["updated_meaning"], 1)

            # Validate report and attributions
            metrics = validate_database(db_path, report_path)
            self.assertEqual(metrics["pos_pct"], 100.0)
            self.assertEqual(metrics["bn_meaning_pct"], 100.0)
            self.assertEqual(metrics["ipa_pct"], 100.0)
            self.assertGreaterEqual(metrics["example_pct"], 80.0)
            self.assertGreaterEqual(metrics["synonym_pct"], 60.0)
            self.assertEqual(metrics["reviewed_senses_count"], 2)
            self.assertGreaterEqual(metrics["wotd_pool_count"], 80)
            self.assertTrue(report_path.exists())

            attr = generate_attributions(db_path, attr_path)
            self.assertTrue(attr_path.exists())
            parsed_attr = json.loads(attr_path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(parsed_attr["data_sources"]), 1)
            self.assertEqual(parsed_attr["dataset_mode"], "starter")


if __name__ == "__main__":
    unittest.main()
