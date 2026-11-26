import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import run_benchmark
from src.dialect import classify_dialect
from src.keywords import top_keywords
from src.langid import detect_language
from src.normalize import normalize, strip_diacritics
from src.stats import text_stats


def test_normalize_pipeline():
    assert normalize("أهلاً") == "اهلا"
    assert strip_diacritics("مُحَمَّد") == "محمد"
    assert normalize("العدد ٤٢") == "العدد 42"
    assert normalize("مدرسة", taa_marbuta=True) == "مدرسه"


def test_langid():
    assert detect_language("هذا نص عربي")["language"] == "arabic"
    assert detect_language("this is english")["language"] == "english"
    assert detect_language("درست machine learning هنا")["language"] == "mixed"


def test_dialect_clear_cases():
    assert classify_dialect("انا عايز اروح دلوقتي")["dialect"] == "egyptian"
    assert classify_dialect("شلونك الحين")["dialect"] == "gulf"
    assert classify_dialect("شو بدك هلق")["dialect"] == "levantine"
    assert classify_dialect("اعلنت الحكومة عن الخطة الجديدة")["dialect"] == "msa"


def test_keywords_return_terms():
    docs = ["الطاقة الشمسية مهمة للكهرباء", "التعليم والمدارس والطلاب"]
    keys = top_keywords(docs, n=3)
    assert len(keys) == 2 and keys[0] and keys[1]
    assert all(term not in {"في", "من", "على"} for doc in keys for term, _ in doc)


def test_stats_and_benchmark():
    stats = text_stats("جملة اولى. جملة ثانية اطول قليلا.")
    assert stats["sentences"] == 2 and stats["tokens"] > 0
    report = run_benchmark()
    assert report["accuracy"] >= 0.85, report


if __name__ == "__main__":
    test_normalize_pipeline()
    test_langid()
    test_dialect_clear_cases()
    test_keywords_return_terms()
    test_stats_and_benchmark()
    print("toolkit tests passed")
