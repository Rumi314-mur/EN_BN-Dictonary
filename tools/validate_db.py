"""Validate dictionary.db and emit an honest coverage report (tools/out/report.md)."""

import argparse
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

from config import DEFAULT_DB_PATH, DEFAULT_REPORT_PATH, VALIDATION_TARGETS


def compute_metrics(db_path: Path) -> Dict[str, Any]:
    conn = sqlite3.connect(str(db_path))
    try:
        meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
        total = conn.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
        total_senses = conn.execute("SELECT COUNT(*) FROM senses").fetchone()[0]
        total_examples = conn.execute("SELECT COUNT(*) FROM examples").fetchone()[0]
        total_relations = conn.execute("SELECT COUNT(*) FROM relations").fetchone()[0]
        total_forms = conn.execute("SELECT COUNT(*) FROM forms").fetchone()[0]

        def pct(count: int, denom: int) -> float:
            return round((count / denom) * 100.0, 2) if denom > 0 else 0.0

        with_pos = conn.execute(
            """
            SELECT COUNT(DISTINCT e.id) FROM entries e
            JOIN senses s ON s.entry_id = e.id
            WHERE TRIM(COALESCE(s.pos, '')) != ''
            """
        ).fetchone()[0]

        with_bn = conn.execute(
            """
            SELECT COUNT(DISTINCT e.id) FROM entries e
            JOIN senses s ON s.entry_id = e.id
            WHERE TRIM(COALESCE(s.bn_meaning, '')) != ''
            """
        ).fetchone()[0]

        with_ipa_us = conn.execute(
            "SELECT COUNT(*) FROM entries WHERE TRIM(COALESCE(ipa_us, '')) != ''"
        ).fetchone()[0]
        with_ipa_uk = conn.execute(
            "SELECT COUNT(*) FROM entries WHERE TRIM(COALESCE(ipa_uk, '')) != ''"
        ).fetchone()[0]
        with_ipa_any = conn.execute(
            "SELECT COUNT(*) FROM entries WHERE TRIM(COALESCE(ipa_us, '')) != '' OR TRIM(COALESCE(ipa_uk, '')) != ''"
        ).fetchone()[0]
        with_bn_phonetic = conn.execute(
            "SELECT COUNT(*) FROM entries WHERE TRIM(COALESCE(bn_phonetic, '')) != ''"
        ).fetchone()[0]

        with_example = conn.execute(
            """
            SELECT COUNT(DISTINCT e.id) FROM entries e
            JOIN senses s ON s.entry_id = e.id
            JOIN examples ex ON ex.sense_id = s.id
            WHERE TRIM(COALESCE(ex.en, '')) != '' AND TRIM(COALESCE(ex.bn, '')) != ''
            """
        ).fetchone()[0]

        with_synonym = conn.execute(
            """
            SELECT COUNT(DISTINCT entry_id) FROM relations
            WHERE type = 'syn' AND TRIM(COALESCE(related_text, '')) != ''
            """
        ).fetchone()[0]

        with_audio_us = conn.execute(
            "SELECT COUNT(*) FROM entries WHERE audio_us_len > 0"
        ).fetchone()[0]
        with_audio_uk = conn.execute(
            "SELECT COUNT(*) FROM entries WHERE audio_uk_len > 0"
        ).fetchone()[0]

        reviewed_senses = conn.execute(
            "SELECT COUNT(*) FROM senses WHERE review_status = 1"
        ).fetchone()[0]

        wotd_pool = conn.execute(
            """
            SELECT COUNT(DISTINCT e.id) FROM entries e
            JOIN senses s ON s.entry_id = e.id
            JOIN examples ex ON ex.sense_id = s.id
            WHERE e.freq_rank BETWEEN 1500 AND 5000
            """
        ).fetchone()[0]

        missing_required: List[Dict[str, str]] = []
        rows = conn.execute(
            """
            SELECT e.entry_key, e.ipa_us, e.ipa_uk, e.bn_phonetic, e.audio_us_len, e.audio_uk_len,
                   (SELECT COUNT(*) FROM senses s WHERE s.entry_id = e.id AND TRIM(COALESCE(s.pos, '')) != '') AS pos_cnt,
                   (SELECT COUNT(*) FROM senses s WHERE s.entry_id = e.id AND TRIM(COALESCE(s.bn_meaning, '')) != '') AS bn_cnt
            FROM entries e
            ORDER BY e.freq_rank ASC, e.entry_key ASC
            """
        ).fetchall()

        for ek, ipa_us, ipa_uk, bn_ph, aus_len, auk_len, pos_cnt, bn_cnt in rows:
            gaps: List[str] = []
            if pos_cnt == 0:
                gaps.append("pos")
            if bn_cnt == 0:
                gaps.append("bn_meaning")
            if not (ipa_us or "").strip() and not (ipa_uk or "").strip():
                gaps.append("ipa")
            if not (bn_ph or "").strip():
                gaps.append("bn_phonetic")
            if aus_len <= 0:
                gaps.append("audio_us")
            if auk_len <= 0:
                gaps.append("audio_uk")
            if gaps:
                missing_required.append({"entry_key": ek, "missing": ", ".join(gaps)})

        fk_violations = len(conn.execute("PRAGMA foreign_key_check;").fetchall())
        db_size_bytes = db_path.stat().st_size

        return {
            "meta": meta,
            "db_size_bytes": db_size_bytes,
            "fk_violations": fk_violations,
            "total_headwords": total,
            "total_senses": total_senses,
            "total_examples": total_examples,
            "total_relations": total_relations,
            "total_forms": total_forms,
            "wotd_pool_count": wotd_pool,
            "pos_count": with_pos,
            "pos_pct": pct(with_pos, total),
            "bn_meaning_count": with_bn,
            "bn_meaning_pct": pct(with_bn, total),
            "ipa_any_count": with_ipa_any,
            "ipa_pct": pct(with_ipa_any, total),
            "ipa_us_pct": pct(with_ipa_us, total),
            "ipa_uk_pct": pct(with_ipa_uk, total),
            "bn_phonetic_count": with_bn_phonetic,
            "bn_phonetic_pct": pct(with_bn_phonetic, total),
            "example_count": with_example,
            "example_pct": pct(with_example, total),
            "synonym_count": with_synonym,
            "synonym_pct": pct(with_synonym, total),
            "audio_us_count": with_audio_us,
            "audio_us_pct": pct(with_audio_us, total),
            "audio_uk_count": with_audio_uk,
            "audio_uk_pct": pct(with_audio_uk, total),
            "reviewed_senses_count": reviewed_senses,
            "reviewed_senses_pct": pct(reviewed_senses, total_senses),
            "missing_required": missing_required,
        }
    finally:
        conn.close()


def format_report(metrics: Dict[str, Any], db_path: Path) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    meta = metrics["meta"]
    size_kb = metrics["db_size_bytes"] / 1024.0

    def status_flag(actual: float, target: float) -> str:
        return "PASS" if actual >= target else f"BELOW TARGET ({target:.0f}%)"

    lines = [
        "# Dictionary Database Validation Report",
        "",
        f"- **Generated**: {now}",
        f"- **Database**: `{db_path.name}` ({size_kb:.1f} KB)",
        f"- **Content Version**: `{meta.get('content_version', 'unknown')}`",
        f"- **Dataset Mode**: `{meta.get('dataset_mode', 'unknown')}`",
        f"- **Foreign Key Violations**: {metrics['fk_violations']}",
        "",
        "## Table Counts",
        "",
        f"- **Headwords (`entries`)**: {metrics['total_headwords']}",
        f"- **Senses (`senses`)**: {metrics['total_senses']}",
        f"- **Examples (`examples`)**: {metrics['total_examples']}",
        f"- **Relations (`relations`)**: {metrics['total_relations']}",
        f"- **Inflected Forms (`forms`)**: {metrics['total_forms']}",
        f"- **Word of the Day Pool (`freq_rank` 1500–5000 with example)**: {metrics['wotd_pool_count']}",
        "",
        "## Coverage Metrics vs. Spec Targets",
        "",
        "| Metric | Count | Coverage | Target | Status |",
        "| --- | ---: | ---: | ---: | --- |",
        f"| Part of Speech (POS) | {metrics['pos_count']}/{metrics['total_headwords']} | {metrics['pos_pct']:.2f}% | {VALIDATION_TARGETS['pos_pct']:.0f}% | {status_flag(metrics['pos_pct'], VALIDATION_TARGETS['pos_pct'])} |",
        f"| Bangla Meaning | {metrics['bn_meaning_count']}/{metrics['total_headwords']} | {metrics['bn_meaning_pct']:.2f}% | {VALIDATION_TARGETS['bn_meaning_pct']:.0f}% | {status_flag(metrics['bn_meaning_pct'], VALIDATION_TARGETS['bn_meaning_pct'])} |",
        f"| IPA (US or UK) | {metrics['ipa_any_count']}/{metrics['total_headwords']} | {metrics['ipa_pct']:.2f}% (US {metrics['ipa_us_pct']:.1f}%, UK {metrics['ipa_uk_pct']:.1f}%) | {VALIDATION_TARGETS['ipa_pct']:.0f}% | {status_flag(metrics['ipa_pct'], VALIDATION_TARGETS['ipa_pct'])} |",
        f"| Bangla Phonetic | {metrics['bn_phonetic_count']}/{metrics['total_headwords']} | {metrics['bn_phonetic_pct']:.2f}% | — | Info |",
        f"| ≥1 Example (EN+BN) | {metrics['example_count']}/{metrics['total_headwords']} | {metrics['example_pct']:.2f}% | {VALIDATION_TARGETS['example_pct']:.0f}% | {status_flag(metrics['example_pct'], VALIDATION_TARGETS['example_pct'])} |",
        f"| ≥1 Synonym | {metrics['synonym_count']}/{metrics['total_headwords']} | {metrics['synonym_pct']:.2f}% | {VALIDATION_TARGETS['synonym_pct']:.0f}% | {status_flag(metrics['synonym_pct'], VALIDATION_TARGETS['synonym_pct'])} |",
        f"| Audio (US) | {metrics['audio_us_count']}/{metrics['total_headwords']} | {metrics['audio_us_pct']:.2f}% | {VALIDATION_TARGETS['audio_pct']:.0f}% | {status_flag(metrics['audio_us_pct'], VALIDATION_TARGETS['audio_pct'])} |",
        f"| Audio (UK) | {metrics['audio_uk_count']}/{metrics['total_headwords']} | {metrics['audio_uk_pct']:.2f}% | {VALIDATION_TARGETS['audio_pct']:.0f}% | {status_flag(metrics['audio_uk_pct'], VALIDATION_TARGETS['audio_pct'])} |",
        f"| Senses Reviewed (`review_status=1`) | {metrics['reviewed_senses_count']}/{metrics['total_senses']} | {metrics['reviewed_senses_pct']:.2f}% | — | Native review pending |" if metrics["reviewed_senses_pct"] < 100.0 else f"| Senses Reviewed (`review_status=1`) | {metrics['reviewed_senses_count']}/{metrics['total_senses']} | {metrics['reviewed_senses_pct']:.2f}% | — | Reviewed |",
        "",
        "## Entries Missing Required Fields",
        "",
    ]

    missing = metrics["missing_required"]
    if not missing:
        lines.append("None — all entries satisfy required text and audio fields.")
    else:
        non_audio_missing = [
            m for m in missing
            if any(f not in ("audio_us", "audio_uk") for f in m["missing"].split(", "))
        ]
        lines.append(
            f"- **Total entries with at least one missing required field**: {len(missing)} "
            f"(text/IPA gaps: {len(non_audio_missing)}; audio-only gaps: {len(missing) - len(non_audio_missing)})."
        )
        if non_audio_missing:
            lines.append("")
            lines.append("### Text / IPA Gaps")
            lines.append("")
            for item in non_audio_missing[:50]:
                lines.append(f"- `{item['entry_key']}`: missing {item['missing']}")
            if len(non_audio_missing) > 50:
                lines.append(f"- ... and {len(non_audio_missing) - 50} more.")
        else:
            lines.append(
                "- All text fields (POS, Bangla meaning, IPA, Bangla phonetic) are 100% populated. "
                "Audio offsets are 0 because offline audio packs have not been synthesized yet "
                "(the app falls back to Android TextToSpeech until `tools/build_audio_packs.py` is run)."
            )

    return "\n".join(lines) + "\n"


def validate_database(db_path: Path, report_path: Path) -> Dict[str, Any]:
    metrics = compute_metrics(db_path)
    report_text = format_report(metrics, db_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report_text, encoding="utf-8")
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate dictionary.db and write report.md")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--out", type=Path, default=DEFAULT_REPORT_PATH)
    args = parser.parse_args()

    metrics = validate_database(args.db, args.out)
    print(f"Validation report written to {args.out}")
    print(
        f"Headwords: {metrics['total_headwords']} | POS: {metrics['pos_pct']}% | "
        f"BN: {metrics['bn_meaning_pct']}% | IPA: {metrics['ipa_pct']}% | "
        f"Examples: {metrics['example_pct']}% | Synonyms: {metrics['synonym_pct']}% | "
        f"Audio US/UK: {metrics['audio_us_pct']}%/{metrics['audio_uk_pct']}% | "
        f"Reviewed senses: {metrics['reviewed_senses_pct']}%"
    )


if __name__ == "__main__":
    main()
