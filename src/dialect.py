"""Dialect identification by marker-lexicon scoring.

Dialects announce themselves through function words and everyday verbs:
"عايز/كده/دلوقتي" is Egyptian, "شلون/وايد/الحين" is Gulf, "شو/هلق/هيك" is
Levantine. A sentence with no markers at all is most plausibly Modern
Standard Arabic - which is also the honest answer to give, with low
confidence, rather than forcing a dialect label.

This is a transparent baseline, not a neural classifier: every decision
lists the markers that caused it, and the benchmark in this repo measures
exactly where it stands.
"""

from __future__ import annotations

from .normalize import normalize
from .tokenize import tokenize

MARKERS: dict[str, set[str]] = {
    "egyptian": {
        "عايز", "عايزه", "عاوز", "كده", "كدا", "اوي", "قوي", "لسه", "دلوقتي",
        "دلوقت", "ايه", "نهارده", "النهارده", "نهاردا", "النهاردا", "معايا",
        "معاك", "خالص", "بقى", "بقا", "مش", "ليه", "عشان", "كويس", "حاجه",
        "بتاع", "بتاعي", "بتاعك", "بتاعه", "بتاعت", "بتاعتك", "بتوع",
        "مخلصتش", "بكره",
    },
    "gulf": {
        "شلون", "شنو", "شني", "وايد", "الحين", "مب", "ترى", "خوش", "عساك",
        "ابغي", "ابغى", "بغيت", "يبغي", "زين", "عيل", "يالا", "بعدني",
        "چذي", "هالحين",
    },
    "levantine": {
        "شو", "هلق", "هيك", "كتير", "بدي", "بدك", "هون", "هونيك", "منيح",
        "لسا", "عم", "إيمتى", "ايمتى", "شوي", "بكرا", "هلأ",
    },
}


def classify_dialect(text: str) -> dict:
    tokens = tokenize(normalize(text))
    hits = {label: sorted({t for t in tokens if t in words})
            for label, words in MARKERS.items()}
    hits = {k: v for k, v in hits.items() if v}
    if not hits:
        return {"dialect": "msa", "confidence": 0.5, "markers": {},
                "note": "no dialect markers found; most plausibly Modern Standard Arabic"}
    winner = max(hits, key=lambda k: len(hits[k]))
    total_hits = sum(len(v) for v in hits.values())
    confidence = round(0.6 + 0.4 * (len(hits[winner]) / max(total_hits, 1))
                       - 0.05 * (len(hits) - 1), 3)
    return {"dialect": winner, "confidence": min(confidence, 0.98),
            "markers": hits, "note": ""}
