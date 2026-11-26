"""Tokenization and sentence splitting for Arabic + mixed text."""

from __future__ import annotations

import re

WORD = re.compile(r"[؀-ۿ]+|[a-zA-Z]+|\d+(?:\.\d+)?")
SENTENCE_END = re.compile(r"(?<=[.!?؟])\s+|(?<=\n)\s*")


def tokenize(text: str) -> list[str]:
    return WORD.findall(text)


def sentence_split(text: str) -> list[str]:
    parts = SENTENCE_END.split(text.strip())
    return [p.strip() for p in parts if p and p.strip()]
