"""Stage 4: Extract English-Bengali example sentence pairs from Tatoeba exports (CC BY 2.0 FR).

Expects a tab-separated file of EN-BN pairs (for example exported from Tatoeba downloads:
eng_id <tab> eng_text <tab> ben_id <tab> ben_text [<tab> author]).
"""

import re
from pathlib import Path
from typing import Dict, List, Set, Tuple

from text_norm import normalize_query

_WORD_RE = re.compile(r"[a-z]+")


def extract_tatoeba_examples(
    tsv_path: Path,
    headword_set: Set[str],
    max_per_word: int = 2,
    max_en_chars: int = 90,
) -> Dict[str, List[Tuple[str, str, str]]]:
    """Return mapping entry_key -> list of (en_sentence, bn_sentence, source_tag)."""
    if not tsv_path.exists():
        return {}

    examples: Dict[str, List[Tuple[str, str, str]]] = {}

    with tsv_path.open("r", encoding="utf-8") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 4:
                continue
            en_text = parts[1].strip()
            bn_text = parts[3].strip()
            author = parts[4].strip() if len(parts) > 4 else ""
            if not en_text or not bn_text or len(en_text) > max_en_chars:
                continue

            tokens = set(_WORD_RE.findall(normalize_query(en_text)))
            source_tag = f"tatoeba:{author}" if author else "tatoeba"
            for tok in tokens:
                if tok not in headword_set:
                    continue
                bucket = examples.setdefault(tok, [])
                if len(bucket) < max_per_word:
                    bucket.append((en_text, bn_text, source_tag))

    return examples
