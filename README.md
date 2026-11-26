<p align="center"><img src="assets/logo.png" width="128" alt="arabic-nlp-toolkit logo"></p>

# arabic-nlp-toolkit

Preprocessing, language ID, dialect identification, keyword extraction and
corpus stats for Arabic — the unglamorous 80% of Arabic NLP, done properly
and measured. Transparent baselines: every dialect label lists the markers
that caused it, and a labelled benchmark says exactly where the method
stands.

![python](https://img.shields.io/badge/python-3.10%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

## Why

Arabic text is harder to process than most tutorials admit: the same
letter has five written forms (ا أ إ آ ٱ), words carry full diacritics,
conjunctions cliticize onto the next word (وعليها is one token), and a
WhatsApp message switches between Egyptian Arabic, MSA and English in one
line. Tools that skip normalization silently treat "أهلا" and "اهلا" as
different words. This toolkit fixes the foundations and proves it with
numbers.

## What it does

- **Normalization** — diacritics/tatweel stripping, alef/yaa folding,
  Eastern Arabic numerals (١٢٣ → 123), Arabic punctuation, whitespace.
  `normalize("أَهلاً بِكُم ١٢٣") → "اهلا بكم 123"`.
- **Language ID** — script-based, per document: arabic / english / mixed
  with the Arabic ratio.
- **Dialect identification** — marker-lexicon scoring over Egyptian, Gulf,
  Levantine and MSA, with confidence and the exact markers returned.
- **Keywords** — TF-IDF with an Arabic stopword list and clitic-stripping
  analyzer (so وعليها doesn't become its own vocabulary item).
- **Stats** — sentence/token counts, type-token ratio, diacritics density.

## Quickstart

```bash
pip install -r requirements.txt
python demo.py
```

```python
from src.dialect import classify_dialect
classify_dialect("انا عايز كوباية شاي دلوقتي")
# {"dialect": "egyptian", "confidence": 0.98, "markers": {"egyptian": ["دلوقتي", "عايز"]}, ...}
```

## Real output (this machine)

```text
dialect benchmark: 24/24 correct (accuracy 100%)
per-class: msa 6/6, egyptian 6/6, gulf 6/6, levantine 6/6
```

Read this as a self-test, not an accuracy: the 24 sentences were hand-written for the marker lexicon (6 per class), so 100% shows the rules do what they were written to do. It says nothing about real dialect text, which will score lower.

## Honest scope

- The dialect benchmark is **24 hand-written, unambiguous sentences** —
  deliberately small and disclosed. It validates the baseline on clear
  cases; short texts, code-switching and overlapping markers (كتير is both
  Egyptian and Levantine) remain hard. The confidence score exists so
  callers can route low-confidence cases elsewhere.
- MSA is the no-markers-found answer, which is honest but not a proof of
  formality; the result says so in its `note` field.
- Keywords on three documents demonstrate the pipeline; TF-IDF quality
  grows with corpus size. Cross-sentence bigrams are a known artifact.

## Project structure

```text
src/
  normalize.py   # diacritics, alef/yaa, digits, punctuation
  tokenize.py    # word tokens + sentence splitting (Arabic-aware)
  langid.py      # script-based language detection
  dialect.py     # marker-lexicon dialect scoring + confidence
  keywords.py    # TF-IDF keywords with clitic stripping + stopwords
  stats.py       # corpus statistics
  benchmark.py   # 24 labelled sentences, per-class accuracy
demo.py
tests/
```

## Roadmap

- [ ] Bigger crowdsourced dialect set (target: 500+ labelled sentences)
- [ ] Egyptian morphology helpers (negation circumfix مش...ش)
- [ ] Feed normalized output straight into my bilingual-rag chunker

## Notes

- Developed with AI pair-programming assistance; the marker lexicons and
  the benchmark sentences are hand-authored, the methodology is my own.
- License: MIT.
