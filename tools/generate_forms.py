"""Generate inflected forms -> lemma mappings for the forms table.

Uses lemminflect when installed (full mode) and always layers hand-curated
irregular forms from tools/data/irregular_forms.json plus deterministic
regular inflection rules for offline/starter builds.
"""

import json
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple

from config import DATA_DIR
from text_norm import normalize_query

try:
    import lemminflect  # type: ignore
except ImportError:
    lemminflect = None

VOWELS = set("aeiou")


def load_irregular_forms(path: Path | None = None) -> Dict[str, List[Tuple[str, str]]]:
    json_path = path or (DATA_DIR / "irregular_forms.json")
    raw = json.loads(json_path.read_text(encoding="utf-8"))
    return {
        normalize_query(lemma): [(normalize_query(f), ftype) for f, ftype in pairs]
        for lemma, pairs in raw.items()
    }


def _regular_noun_plural(word: str) -> str:
    if word.endswith(("s", "x", "z", "ch", "sh")):
        return word + "es"
    if len(word) > 1 and word.endswith("y") and word[-2] not in VOWELS:
        return word[:-1] + "ies"
    return word + "s"


def _regular_verb_forms(word: str) -> List[Tuple[str, str]]:
    forms: List[Tuple[str, str]] = []
    # 3rd person singular
    if word.endswith(("s", "x", "z", "ch", "sh", "o")):
        forms.append((word + "es", "3rd person singular"))
    elif len(word) > 1 and word.endswith("y") and word[-2] not in VOWELS:
        forms.append((word[:-1] + "ies", "3rd person singular"))
    else:
        forms.append((word + "s", "3rd person singular"))

    # Past tense / past participle
    if word.endswith("e"):
        forms.append((word + "d", "past tense"))
    elif len(word) > 1 and word.endswith("y") and word[-2] not in VOWELS:
        forms.append((word[:-1] + "ied", "past tense"))
    else:
        forms.append((word + "ed", "past tense"))

    # Present participle
    if word.endswith("ie"):
        forms.append((word[:-2] + "ying", "present participle"))
    elif word.endswith("e") and not word.endswith(("ee", "ye", "oe")):
        forms.append((word[:-1] + "ing", "present participle"))
    else:
        forms.append((word + "ing", "present participle"))
    return forms


def _regular_adj_forms(word: str) -> List[Tuple[str, str]]:
    if len(word) > 6 or " " in word or "-" in word:
        return []
    if word.endswith("e"):
        return [(word + "r", "comparative"), (word + "st", "superlative")]
    if len(word) > 1 and word.endswith("y") and word[-2] not in VOWELS:
        return [(word[:-1] + "ier", "comparative"), (word[:-1] + "iest", "superlative")]
    return [(word + "er", "comparative"), (word + "est", "superlative")]


def generate_forms_for_entry(
    headword: str,
    pos_list: Iterable[str],
    irregulars: Dict[str, List[Tuple[str, str]]],
) -> List[Tuple[str, str]]:
    """Return deduplicated (form_norm, form_type) pairs excluding the lemma itself."""
    norm = normalize_query(headword)
    if not norm or " " in norm:
        return []

    seen: Set[Tuple[str, str]] = set()
    results: List[Tuple[str, str]] = []

    def add(form: str, form_type: str) -> None:
        fn = normalize_query(form)
        if not fn or fn == norm:
            return
        pair = (fn, form_type)
        if pair not in seen:
            seen.add(pair)
            results.append(pair)

    if norm in irregulars:
        for f, ftype in irregulars[norm]:
            add(f, ftype)

    pos_set = {p.lower() for p in pos_list}

    if lemminflect is not None:
        tag_map = {
            "noun": [("NNS", "plural")],
            "verb": [
                ("VBZ", "3rd person singular"),
                ("VBD", "past tense"),
                ("VBN", "past participle"),
                ("VBG", "present participle"),
            ],
            "adjective": [("JJR", "comparative"), ("JJS", "superlative")],
        }
        for pos, tags in tag_map.items():
            if pos in pos_set:
                for tag, label in tags:
                    for inflected in lemminflect.getInflection(norm, tag=tag):
                        add(inflected, label)
    else:
        if norm not in irregulars:
            if "noun" in pos_set:
                add(_regular_noun_plural(norm), "plural")
            if "verb" in pos_set:
                for f, ftype in _regular_verb_forms(norm):
                    add(f, ftype)
            if "adjective" in pos_set:
                for f, ftype in _regular_adj_forms(norm):
                    add(f, ftype)

    return results
