"""Stage 2: Parse Kaikki.org / Wiktextract English Wiktionary JSONL for Bangla translations,
English definitions, POS, register labels, and US/UK IPA (cross-checked with CMUdict).
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

from text_norm import normalize_query

ALLOWED_POS = {
    "noun", "verb", "adj", "adjective", "adv", "adverb",
    "prep", "preposition", "conj", "conjunction", "pron", "pronoun", "intj", "interjection",
}

POS_NORMALIZE = {
    "adj": "adjective",
    "adv": "adverb",
    "prep": "preposition",
    "conj": "conjunction",
    "pron": "pronoun",
    "intj": "interjection",
}


def load_cmudict(cmudict_path: Optional[Path]) -> Dict[str, str]:
    """Load optional CMUdict file for US pronunciation cross-checking."""
    if not cmudict_path or not cmudict_path.exists():
        return {}
    mapping: Dict[str, str] = {}
    for line in cmudict_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line or line.startswith(";;;"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            continue
        word = parts[0].split("(")[0].lower()
        if word not in mapping:
            mapping[word] = parts[1].strip()
    return mapping


def _extract_ipa(sounds: List[Dict[str, Any]]) -> tuple[Optional[str], Optional[str]]:
    ipa_us: Optional[str] = None
    ipa_uk: Optional[str] = None
    fallback: Optional[str] = None
    for s in sounds:
        ipa = s.get("ipa")
        if not ipa:
            continue
        tags = {t.lower() for t in s.get("tags", [])}
        if not fallback:
            fallback = ipa
        if ("us" in tags or "general-american" in tags) and not ipa_us:
            ipa_us = ipa
        if ("uk" in tags or "received-pronunciation" in tags) and not ipa_uk:
            ipa_uk = ipa
    return ipa_us or fallback, ipa_uk or fallback


def _extract_bn_translations(record: Dict[str, Any]) -> List[str]:
    bn_words: List[str] = []
    for tr in record.get("translations", []):
        lang_code = (tr.get("code") or tr.get("lang_code") or "").lower()
        lang_name = (tr.get("lang") or "").lower()
        if lang_code == "bn" or "bengali" in lang_name or "bangla" in lang_name:
            word = (tr.get("word") or "").strip()
            if word and word not in bn_words:
                bn_words.append(word)
    return bn_words


def parse_kaikki_jsonl(
    jsonl_path: Path,
    headword_set: Set[str],
    cmudict_path: Optional[Path] = None,
) -> Dict[str, Dict[str, Any]]:
    """Stream-parse a Kaikki.org English Wiktionary JSONL dump for the selected headwords."""
    if not jsonl_path.exists():
        raise FileNotFoundError(
            f"Kaikki Wiktionary JSONL not found at {jsonl_path}. "
            "Download `kaikki.org-dictionary-English.jsonl` from https://kaikki.org/dictionary/English/"
        )

    cmu = load_cmudict(cmudict_path)
    entries: Dict[str, Dict[str, Any]] = {}

    with jsonl_path.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec.get("lang_code") not in ("en", None) and rec.get("lang") != "English":
                continue
            word = normalize_query(rec.get("word", ""))
            if word not in headword_set:
                continue
            raw_pos = (rec.get("pos") or "").lower()
            if raw_pos not in ALLOWED_POS:
                continue
            pos = POS_NORMALIZE.get(raw_pos, raw_pos)

            bucket = entries.setdefault(
                word,
                {
                    "headword": word,
                    "ipa_us": None,
                    "ipa_uk": None,
                    "bn_phonetic": None,
                    "senses": [],
                    "cmu_arpabet": cmu.get(word),
                },
            )

            ipa_us, ipa_uk = _extract_ipa(rec.get("sounds", []))
            if ipa_us and not bucket["ipa_us"]:
                bucket["ipa_us"] = ipa_us
            if ipa_uk and not bucket["ipa_uk"]:
                bucket["ipa_uk"] = ipa_uk

            entry_bn_translations = _extract_bn_translations(rec)
            sense_no = 1
            for sense in rec.get("senses", []):
                glosses = sense.get("glosses") or sense.get("raw_glosses") or []
                if not glosses:
                    continue
                en_def = glosses[0].strip()
                if not en_def:
                    continue
                tags = [t for t in sense.get("tags", []) if t in ("formal", "informal", "slang", "literary", "archaic")]
                register_label = tags[0] if tags else None

                bn_primary = entry_bn_translations[0] if entry_bn_translations else ""
                bn_alt = ", ".join(entry_bn_translations[1:4]) if len(entry_bn_translations) > 1 else None

                bucket["senses"].append(
                    {
                        "pos": pos,
                        "sense_no": sense_no,
                        "bn_meaning": bn_primary,
                        "bn_alt": bn_alt,
                        "en_definition": en_def,
                        "register_label": register_label,
                        "source": "wiktionary",
                        "review_status": 0,
                    }
                )
                sense_no += 1
                if sense_no > 4:
                    break

    return entries
