"""SQLite schema definition for dictionary.db.

Matches Room @Entity definitions in app/src/main/java/.../data/dictionary/Entities.kt
so Room's createFromAsset() schema verification passes strictly.
"""

import sqlite3

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
    key TEXT NOT NULL PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS entries (
    id INTEGER NOT NULL PRIMARY KEY,
    entry_key TEXT NOT NULL,
    headword TEXT NOT NULL,
    headword_norm TEXT NOT NULL,
    freq_rank INTEGER NOT NULL,
    ipa_us TEXT,
    ipa_uk TEXT,
    bn_phonetic TEXT,
    audio_us_part INTEGER NOT NULL DEFAULT 0,
    audio_us_off INTEGER NOT NULL DEFAULT 0,
    audio_us_len INTEGER NOT NULL DEFAULT 0,
    audio_uk_part INTEGER NOT NULL DEFAULT 0,
    audio_uk_off INTEGER NOT NULL DEFAULT 0,
    audio_uk_len INTEGER NOT NULL DEFAULT 0
);

CREATE UNIQUE INDEX IF NOT EXISTS index_entries_entry_key ON entries(entry_key);
CREATE INDEX IF NOT EXISTS index_entries_headword_norm ON entries(headword_norm);
CREATE INDEX IF NOT EXISTS index_entries_freq_rank ON entries(freq_rank);

CREATE TABLE IF NOT EXISTS senses (
    id INTEGER NOT NULL PRIMARY KEY,
    entry_id INTEGER NOT NULL,
    pos TEXT NOT NULL,
    sense_no INTEGER NOT NULL,
    bn_meaning TEXT NOT NULL,
    bn_alt TEXT,
    en_definition TEXT NOT NULL,
    register_label TEXT,
    source TEXT NOT NULL,
    review_status INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (entry_id) REFERENCES entries(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS index_senses_entry_id ON senses(entry_id);

CREATE TABLE IF NOT EXISTS examples (
    id INTEGER NOT NULL PRIMARY KEY,
    sense_id INTEGER NOT NULL,
    en TEXT NOT NULL,
    bn TEXT NOT NULL,
    source TEXT NOT NULL,
    FOREIGN KEY (sense_id) REFERENCES senses(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS index_examples_sense_id ON examples(sense_id);

CREATE TABLE IF NOT EXISTS relations (
    id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    entry_id INTEGER NOT NULL,
    related_text TEXT NOT NULL,
    related_entry_id INTEGER,
    type TEXT NOT NULL,
    rank INTEGER NOT NULL,
    FOREIGN KEY (entry_id) REFERENCES entries(id) ON DELETE CASCADE,
    FOREIGN KEY (related_entry_id) REFERENCES entries(id) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS index_relations_entry_id ON relations(entry_id);
CREATE INDEX IF NOT EXISTS index_relations_related_entry_id ON relations(related_entry_id);

CREATE TABLE IF NOT EXISTS forms (
    form_norm TEXT NOT NULL,
    entry_id INTEGER NOT NULL,
    form_type TEXT NOT NULL,
    PRIMARY KEY (form_norm, entry_id, form_type),
    FOREIGN KEY (entry_id) REFERENCES entries(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS index_forms_form_norm ON forms(form_norm);
CREATE INDEX IF NOT EXISTS index_forms_entry_id ON forms(entry_id);
"""


def init_database(conn: sqlite3.Connection) -> None:
    """Create all tables and indexes for dictionary.db."""
    conn.executescript(SCHEMA_SQL)
    conn.commit()


def finalize_database(conn: sqlite3.Connection) -> None:
    """Run integrity check, ANALYZE, and VACUUM for minimal APK size."""
    conn.execute("PRAGMA foreign_keys = ON;")
    fk_errors = conn.execute("PRAGMA foreign_key_check;").fetchall()
    if fk_errors:
        raise RuntimeError(f"Foreign key violations found: {fk_errors[:5]}")
    conn.execute("ANALYZE;")
    conn.commit()
    conn.execute("VACUUM;")
