"""Text normalization utilities shared by the Python pipeline and Android search engine.

Must stay 100% aligned with domain/search/TextNormalizer.kt:
1. Unify curly apostrophes and dashes.
2. Strip combining diacritics (NFKD decomposition, removing Unicode Mn marks on Latin text).
3. Lowercase, trim, and collapse consecutive whitespace to a single space.
"""

import re
import unicodedata

_APOSTROPHE_RE = re.compile(r"[\u2018\u2019\u201B\u02BC\u0060\u00B4]")
_HYPHEN_RE = re.compile(r"[\u2010\u2011\u2012\u2013\u2014\u2212]")
_WHITESPACE_RE = re.compile(r"\s+")


def normalize_query(text: str) -> str:
    """Normalize an English headword, inflected form, or search query."""
    if not text:
        return ""
    s = _APOSTROPHE_RE.sub("'", text)
    s = _HYPHEN_RE.sub("-", s)
    # Strip diacritics via NFKD decomposition
    decomposed = unicodedata.normalize("NFKD", s)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    lowered = stripped.lower().strip()
    return _WHITESPACE_RE.sub(" ", lowered)


def contains_bengali(text: str) -> bool:
    """Return True if the text contains any Bengali Unicode code point (U+0980..U+09FF)."""
    return any("\u0980" <= ch <= "\u09FF" for ch in text)


def make_entry_key(headword: str) -> str:
    """Generate a stable, URL/DB-safe entry_key from a headword."""
    return normalize_query(headword)
