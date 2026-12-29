# Arabic and English Support Assistant (RAG)

Answers customer questions from a set of help documents, in Arabic or English, names its source, and says so when the documents do not cover the question.

**Demo project: the shop and its policies are made up.**

## Results

Measured on 45 test questions: 33 that the documents answer and 12 that they do not.

| Search | Right section first | In the top 3 |
|---|---|---|
| Keyword (BM25) | 61% | 70% |
| Meaning (embeddings) | 48% | 76% |
| **Both combined** | 58% | **85%** |

| Combined search, by language | In the top 3 |
|---|---|
| Formal Arabic (9 questions) | 100% |
| English (15) | 93% |
| Egyptian Arabic (9) | 56% |

It refused 10 of the 12 questions outside the documents, and wrongly refused 5 of the 33 it should answer. Every mistake is listed in [eval/results.md](eval/results.md).

**Main finding: Egyptian Arabic is the weak point.** The search model handles formal Arabic well but misses everyday words such as "عايز" and "أقسط". An average score alone would have hidden this.

## How it works

1. **Search.** Each section has an Arabic and an English version. Keyword search and meaning search each rank the sections, and the two rankings are combined.
2. **Check.** If nothing is similar enough, the assistant refuses instead of guessing.
3. **Answer.** Gemini writes a short answer from the three best sections and cites them. An answer without a valid source is not shown. Without an API key, the best passage is shown as written.

## How it was tested

The refusal limit was chosen on 67 tuning questions. The 45 test questions were written after the last change to the search and used once.

## Run it

```
pip install -r requirements.txt
python -m rag "when will I get my refund?"
python -m rag "كم تكلفة الشحن؟"
python -m eval.run        # repeat the measurements
python -m pytest
```

The first run downloads a language model (about 220 MB). To have Gemini write the answers, set `GEMINI_API_KEY` and add `--gemini`.

## Limits

- The test set is small, and the questions were written for this demo, not taken from real customers.
- The evaluation covers search and refusal. The Gemini step has been tested with simulated replies only, not yet with the live API.
- 24 sections fit in memory. A larger collection would need a vector database.

Built with the help of AI coding tools.
