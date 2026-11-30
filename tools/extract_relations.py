"""Stage 3: Extract synonyms and antonyms from Princeton WordNet, keeping common words."""

from typing import Dict, List, Set, Tuple

from text_norm import normalize_query


def extract_wordnet_relations(
    headwords: List[str],
    max_per_type: int = 6,
) -> Dict[str, List[Tuple[str, str, int]]]:
    """Return mapping of entry_key -> list of (related_text, type ['syn'|'ant'], rank)."""
    try:
        from nltk.corpus import wordnet as wn  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "nltk with wordnet is required for full relation extraction."
        ) from exc

    vocab: Set[str] = {normalize_query(w) for w in headwords}
    output: Dict[str, List[Tuple[str, str, int]]] = {}

    for word in headwords:
        norm = normalize_query(word)
        syns: List[str] = []
        ants: List[str] = []
        seen_syn: Set[str] = {norm}
        seen_ant: Set[str] = {norm}

        for synset in wn.synsets(norm):
            for lemma in synset.lemmas():
                candidate = normalize_query(lemma.name().replace("_", " "))
                if " " not in candidate and candidate in vocab and candidate not in seen_syn:
                    seen_syn.add(candidate)
                    syns.append(candidate)
                for ant in lemma.antonyms():
                    acand = normalize_query(ant.name().replace("_", " "))
                    if " " not in acand and acand in vocab and acand not in seen_ant:
                        seen_ant.add(acand)
                        ants.append(acand)

        rels: List[Tuple[str, str, int]] = []
        for idx, s in enumerate(syns[:max_per_type], start=1):
            rels.append((s, "syn", idx))
        for idx, a in enumerate(ants[:max_per_type], start=1):
            rels.append((a, "ant", idx))
        if rels:
            output[norm] = rels

    return output
