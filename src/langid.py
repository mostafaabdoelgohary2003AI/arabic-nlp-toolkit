"""Lightweight language identification by script, per document."""

from __future__ import annotations

from .tokenize import tokenize


def detect_language(text: str) -> dict:
    tokens = tokenize(text)
    arabic = sum(1 for t in tokens if any("؀" <= c <= "ۿ" for c in t))
    latin = sum(1 for t in tokens if t.isascii() and t.isalpha())
    total = arabic + latin
    if total == 0:
        return {"language": "unknown", "arabic_ratio": 0.0}
    ratio = round(arabic / total, 3)
    if ratio >= 0.9:
        label = "arabic"
    elif ratio <= 0.1:
        label = "english"
    else:
        label = "mixed"
    return {"language": label, "arabic_ratio": ratio, "tokens": total}
