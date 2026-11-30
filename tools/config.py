"""Shared configuration for the English to Bangla Dictionary data pipeline."""

from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = TOOLS_DIR.parent
DATA_DIR = TOOLS_DIR / "data"
OUT_DIR = TOOLS_DIR / "out"
ASSETS_DIR = PROJECT_ROOT / "app" / "src" / "main" / "assets"

DEFAULT_DB_PATH = ASSETS_DIR / "dictionary.db"
DEFAULT_ATTRIBUTIONS_PATH = ASSETS_DIR / "attributions.json"
DEFAULT_REVIEW_CSV_PATH = OUT_DIR / "review.csv"
DEFAULT_REPORT_PATH = OUT_DIR / "report.md"

# Bump CONTENT_VERSION whenever dictionary.db content changes.
STARTER_CONTENT_VERSION = "0.1.0-starter"
FULL_CONTENT_VERSION = "1.0.0"

# GitHub web upload caps single files at 25 MB; keep each audio pack part <= 24 MB.
MAX_AUDIO_PACK_PART_BYTES = 24 * 1024 * 1024

# Validation targets from Section 10.9 of the app spec.
VALIDATION_TARGETS = {
    "pos_pct": 100.0,
    "bn_meaning_pct": 100.0,
    "ipa_pct": 100.0,
    "audio_pct": 100.0,
    "example_pct": 80.0,
    "synonym_pct": 60.0,
}

# Known data sources and verified license metadata for attributions.json generation.
SOURCE_CATALOG = {
    "starter_curated": {
        "name": "Starter Curated Entries (Unreviewed Draft)",
        "license": "CC BY-SA 4.0",
        "url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "notes": (
            "Initial 220-entry starter dataset bundled for offline testing. "
            "All Bangla fields are marked review_status=0 until reviewed via tools/out/review.csv."
        ),
    },
    "wiktionary": {
        "name": "English Wiktionary (via Kaikki.org / Wiktextract)",
        "license": "CC BY-SA 4.0 / GFDL",
        "url": "https://en.wiktionary.org/wiki/Wiktionary:Copyrights",
        "notes": (
            "Definitions, IPA pronunciations, and Bangla translations extracted from "
            "Wiktionary using Wiktextract (kaikki.org). Adapted dictionary data is "
            "redistributed under CC BY-SA 4.0."
        ),
    },
    "wordfreq": {
        "name": "wordfreq (Robyn Speer)",
        "license": "Apache 2.0 (code) / CC BY-SA 4.0 (data)",
        "url": "https://github.com/rspeer/wordfreq",
        "notes": (
            "Word frequency rankings derived from wordfreq. Includes credit to the "
            "SUBTLEX authors; SUBTLEX is freely available data."
        ),
    },
    "wordnet": {
        "name": "Princeton WordNet 3.1",
        "license": "Princeton WordNet License",
        "url": "https://wordnet.princeton.edu/",
        "notes": (
            "WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved. "
            "Provided as-is without warranties. Princeton University's name is not used "
            "in advertising or publicity."
        ),
    },
    "cmudict": {
        "name": "CMU Pronouncing Dictionary (CMUdict)",
        "license": "BSD-style License",
        "url": "https://github.com/cmusphinx/cmudict",
        "notes": "North American English pronunciation cross-check data from Carnegie Mellon University.",
    },
    "tatoeba": {
        "name": "Tatoeba Corpus (English–Bengali sentence pairs)",
        "license": "CC BY 2.0 FR",
        "url": "https://tatoeba.org/en/terms_of_use",
        "notes": "Example sentences sourced from Tatoeba contributors under CC BY 2.0 FR.",
    },
    "original": {
        "name": "Original Example Sentences",
        "license": "CC BY-SA 4.0",
        "url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "notes": "Short original English–Bangla example sentences authored for coverage gaps.",
    },
    "reviewed": {
        "name": "Native Bangla Speaker Review",
        "license": "CC BY-SA 4.0",
        "url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "notes": "Bangla meanings reviewed and approved through the review.csv workflow.",
    },
}

FONT_ATTRIBUTIONS = [
    {
        "name": "Inter",
        "license": "SIL Open Font License 1.1",
        "url": "https://github.com/rsms/inter/blob/master/LICENSE.txt",
        "notes": "Latin UI and dictionary typography.",
    },
    {
        "name": "Noto Sans Bengali",
        "license": "SIL Open Font License 1.1",
        "url": "https://fonts.google.com/noto/specimen/Noto+Sans+Bengali",
        "notes": "Bengali script typography with full conjunct (যুক্তাক্ষর) support.",
    },
]
