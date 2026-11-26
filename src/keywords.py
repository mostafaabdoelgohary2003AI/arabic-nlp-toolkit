"""Keyword extraction with TF-IDF and an Arabic stopword list."""

from __future__ import annotations

STOPWORDS = {
    "في", "من", "على", "الي", "الى", "عن", "ان", "أن", "إن", "كان", "كانت",
    "هذا", "هذه", "ذلك", "التي", "الذي", "ما", "لا", "لم", "لن", "قد", "هو",
    "هي", "هم", "انا", "نحن", "انت", "مع", "او", "ثم", "كل", "بعد", "قبل",
    "عند", "بين", "حتي", "منذ", "غير", "بعض", "اي", "كما", "لقد", "اذا",
    "هناك", "حيث", "لكن", "بل", "يا", "الا", "وقد", "فقد", "مما", "فيه",
    "علي", "له", "لها", "به", "بها", "وا", "و", "أو", "إذا", "إلى",
    "عليها", "عليه", "عليهم", "لدي", "لدى", "دون", "نحو", "خلال",
    "لكل", "مكان", "ايضا", "الان", "ضمن", "عبر", "وفق", "حسب", "حول",
}


def _strip_conjunction(term: str) -> str:
    """Detach the clitic conjunctions و/ف from the start of an Arabic word."""
    if len(term) > 3 and term[0] in "وف" and any("؀" <= c <= "ۿ" for c in term[1:]):
        return term[1:]
    return term


def _arabic_analyzer(document: str) -> list[str]:
    """Analyzer: tokenize, detach clitics, drop stopwords, emit 1- and 2-grams."""
    from .tokenize import tokenize

    tokens = [_strip_conjunction(t) for t in tokenize(document)]
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 1]
    bigrams = [f"{a} {b}" for a, b in zip(tokens, tokens[1:])]
    return tokens + bigrams


def top_keywords(documents: list[str], n: int = 5) -> list[list[tuple[str, float]]]:
    """Return the top-n TF-IDF terms per document."""
    from sklearn.feature_extraction.text import TfidfVectorizer

    vectorizer = TfidfVectorizer(analyzer=_arabic_analyzer)
    matrix = vectorizer.fit_transform(documents)
    terms = vectorizer.get_feature_names_out()
    results = []
    for row in matrix.toarray():
        ranked = row.argsort()[::-1][:n]
        results.append([(terms[i], round(float(row[i]), 4)) for i in ranked if row[i] > 0])
    return results
