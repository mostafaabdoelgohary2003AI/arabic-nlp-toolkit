"""Labelled dialect benchmark.

24 sentences, six per class (MSA, Egyptian, Gulf, Levantine), written to
be unambiguous to a native reader. Small on purpose and disclosed as
such: this measures the marker-lexicon baseline, not a claim about
state-of-the-art dialect identification.
"""

from __future__ import annotations

from .dialect import classify_dialect

CASES = [
    # Modern Standard Arabic
    ("msa", "اعلنت الوزارة عن نتائج الامتحانات مساء امس"),
    ("msa", "يعد التعليم من اهم ركائز التنمية في المجتمع"),
    ("msa", "تشير الدراسات الي ان القراءة تنمي القدرات العقلية"),
    ("msa", "وقع الطرفان اتفاقية تعاون في مجال الطاقة المتجددة"),
    ("msa", "استقبل الرئيس الوفد الزائر في القصر الرئاسي"),
    ("msa", "تتوقع الارصاد الجوية انخفاض درجات الحرارة غدا"),
    # Egyptian
    ("egyptian", "انا عايز اروح السوق دلوقتي مش بكرة"),
    ("egyptian", "الكتاب ده بتاعي مش بتاعك"),
    ("egyptian", "لسه مخلصتش الشغل بتاع المدرسة"),
    ("egyptian", "ايه رايك في الفيلم ده؟ كان حلو اوي"),
    ("egyptian", "معايا فلوس كتير النهارده خالص"),
    ("egyptian", "هو لسه جاي؟ لا مش جاي لسه"),
    # Gulf
    ("gulf", "شلونك اليوم؟ عساك بخير"),
    ("gulf", "الجو وايد حار الحين"),
    ("gulf", "شني اخبار المشروع؟ مب زين"),
    ("gulf", "ابغي قهوة ترى المحل قريب"),
    ("gulf", "خوش خبر شنو رايك نروح"),
    ("gulf", "وايد ناس حضروا الاجتماع امس"),
    # Levantine
    ("levantine", "شو اخبارك؟ منيح الحمدلله"),
    ("levantine", "هلق لازم نمشي بكرا منكمل"),
    ("levantine", "الجو هون كتير برد بهالوقت"),
    ("levantine", "بدي احكي معك شوي اذا مناسب"),
    ("levantine", "هيك قالولي بس ما متاكد"),
    ("levantine", "لسا ما وصل عم يستني المواصلات"),
]


def run_benchmark() -> dict:
    results = []
    for expected, sentence in CASES:
        outcome = classify_dialect(sentence)
        passed = outcome["dialect"] == expected
        results.append({"sentence": sentence, "expected": expected,
                        "predicted": outcome["dialect"], "passed": passed,
                        "markers": outcome["markers"]})
    correct = sum(r["passed"] for r in results)
    per_class = {}
    for label in ("msa", "egyptian", "gulf", "levantine"):
        subset = [r for r in results if r["expected"] == label]
        per_class[label] = f"{sum(r['passed'] for r in subset)}/{len(subset)}"
    return {"total": len(results), "correct": correct,
            "accuracy": round(correct / len(results), 4),
            "per_class": per_class, "results": results}
