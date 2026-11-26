"""Arabic text normalization.

The unglamorous 80% of Arabic NLP: one text can write the same letter five
ways (ا أ إ آ ٱ), carry full diacritics, stretch words with tatweel, and use
Eastern Arabic numerals. Downstream tools that skip this step silently
treat "أهلا" and "اهلا" as different words.
"""

from __future__ import annotations

import re

DIACRITICS = re.compile(r"[ً-ْٰـ]")  # harakat, tanween, dagger alef, tatweel
ALEF_FORMS = re.compile("[أإآٱ]")
YAA_FORMS = re.compile("[ى]")
EASTERN_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
ARABIC_PUNCT = str.maketrans({"؟": "?", "،": ",", "؛": ";"})


def strip_diacritics(text: str) -> str:
    return DIACRITICS.sub("", text)


def normalize_alef(text: str) -> str:
    return ALEF_FORMS.sub("ا", text)


def normalize_yaa(text: str) -> str:
    return YAA_FORMS.sub("ي", text)


def eastern_to_western_digits(text: str) -> str:
    return text.translate(EASTERN_DIGITS)


def normalize(text: str, *, taa_marbuta: bool = False,
              western_digits: bool = True, arabic_punct: bool = True) -> str:
    """Full default pipeline; taa_marbuta folding is opt-in (it loses info)."""
    text = strip_diacritics(text)
    text = normalize_alef(text)
    text = normalize_yaa(text)
    if taa_marbuta:
        text = text.replace("ة", "ه")
    if western_digits:
        text = eastern_to_western_digits(text)
    if arabic_punct:
        text = text.translate(ARABIC_PUNCT)
    return re.sub(r"\s+", " ", text).strip()
