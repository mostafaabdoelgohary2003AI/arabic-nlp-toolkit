"""Quick corpus statistics."""

from __future__ import annotations

from .normalize import strip_diacritics
from .tokenize import sentence_split, tokenize


def text_stats(text: str) -> dict:
    sentences = sentence_split(text)
    tokens = tokenize(text)
    unique = {t.lower() for t in tokens if any(c.isalpha() for c in t)}
    diacritic_chars = len(text) - len(strip_diacritics(text))
    return {
        "sentences": len(sentences),
        "tokens": len(tokens),
        "unique_words": len(unique),
        "avg_sentence_length": round(len(tokens) / max(len(sentences), 1), 2),
        "type_token_ratio": round(len(unique) / max(len(tokens), 1), 3),
        "diacritics_density": round(diacritic_chars / max(len(text), 1), 4),
    }
