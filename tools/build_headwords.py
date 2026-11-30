"""Stage 1: Select 5,000–5,500 headword lemmas from wordfreq intersected with Princeton WordNet.

Excludes proper nouns, abbreviations, non-alphabetic tokens, and offensive terms.
"""

import re
from pathlib import Path
from typing import List, Set, Tuple

from text_norm import normalize_query

_VALID_HEADWORD_RE = re.compile(r"^[a-z]{2,24}$")

# Basic blocklist for slurs/vulgar terms; extend via tools/data/blocklist.txt if desired.
DEFAULT_BLOCKLIST: Set[str] = {
    "fuck", "shit", "bitch", "bastard", "cunt", "dick", "pussy", "slut", "whore",
    "asshole", "nigger", "faggot", "retard",
}


def load_blocklist(path: Path | None = None) -> Set[str]:
    words = set(DEFAULT_BLOCKLIST)
    if path and path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            w = normalize_query(line)
            if w and not w.startswith("#"):
                words.add(w)
    return words


def build_headwords(
    target_count: int = 5200,
    blocklist_path: Path | None = None,
) -> List[Tuple[str, int]]:
    """Return list of (lemma, freq_rank) pairs ordered by descending English frequency."""
    try:
        from wordfreq import top_n_list  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "wordfreq is required for full headword generation. Install via `pip install -r tools/requirements.txt`."
        ) from exc

    try:
        from nltk.corpus import wordnet as wn  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "nltk (with wordnet corpus) is required. Run `pip install nltk` and `python3 -m nltk.downloader wordnet`."
        ) from exc

    wn_lemmas: Set[str] = set()
    for synset in wn.all_synsets():
        # Skip proper nouns (instance hypernyms / capitalized-only lemmas)
        for lemma in synset.lemmas():
            name = lemma.name()
            if "_" in name or "-" in name:
                continue
            if name[0].isupper():
                continue
            wn_lemmas.add(name.lower())

    blocklist = load_blocklist(blocklist_path)
    candidates = top_n_list("en", n=40000, wordlist="best")

    selected: List[Tuple[str, int]] = []
    rank = 1
    for word in candidates:
        norm = normalize_query(word)
        if not _VALID_HEADWORD_RE.match(norm):
            continue
        if norm in blocklist:
            continue
        if norm not in wn_lemmas:
            continue
        selected.append((norm, rank))
        rank += 1
        if len(selected) >= target_count:
            break

    return selected
