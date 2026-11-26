"""Showcase + labelled dialect benchmark.

Usage: python demo.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.benchmark import run_benchmark
from src.dialect import classify_dialect
from src.keywords import top_keywords
from src.langid import detect_language
from src.normalize import normalize
from src.stats import text_stats

DOCS = [
    "تعد الطاقة الشمسية في مصر مصدرا واعدا للكهرباء النظيفة حيث تتمتع البلاد بسطوح شمسي عال معظم ايام السنة وتنتشر محطات الطاقة الشمسية في الصحراء",
    "يساعد الذكاء الاصطناعي في التعليم على تخصيص المحتوى لكل طالب فتتعلم الانظمة مستوى الطالب وتقترح تمارين مناسبة وتتابع تقدمه باستمرار",
    "تجذب واحة سيوة السياح من كل مكان بجمالها الطبيعي وعيون المياه العذبة وقلعة شالي القديمة ويطلق عليها عروس الصحراء المصرية",
]


def main() -> None:
    print("normalization:")
    raw = "أَهلاً بِكُم ١٢٣ مَرْحَباً"
    print(f"  in : {raw}")
    print(f"  out: {normalize(raw)}")

    print("\nlanguage id:")
    for text in ["الذكاء الاصطناعي يتطور بسرعة", "machine learning is fun",
                 "درست machine learning في الجامعة"]:
        print(f"  {detect_language(text)['language']:8} <- {text}")

    print("\ndialect examples:")
    for text in ["انا عايز كوباية شاي دلوقتي", "شلون الوضع الحين؟"]:
        outcome = classify_dialect(text)
        print(f"  {outcome['dialect']:10} ({outcome['confidence']}) <- {text}")

    print("\nkeywords per document:")
    for doc, keys in zip(DOCS, top_keywords(DOCS, n=4)):
        print(f"  {[k for k, _ in keys]}  <- {doc[:42]}...")

    print("\ntext stats (doc 1):", text_stats(DOCS[0]))

    report = run_benchmark()
    print(f"\ndialect benchmark: {report['correct']}/{report['total']} correct "
          f"(accuracy {report['accuracy']:.0%})  per-class: {report['per_class']}")
    for item in report["results"]:
        if not item["passed"]:
            print(f"  [MISS] expected {item['expected']}, got {item['predicted']}: "
                  f"{item['sentence']}")


if __name__ == "__main__":
    main()
