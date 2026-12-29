"""Measure the search on labelled questions.

The refusal limit is chosen on the "tune" questions. All reported numbers come
from the "test" questions, which play no part in that choice.
"""
import json
from pathlib import Path

import numpy as np

from rag.index import Index, default_embed, load_chunks

HERE = Path(__file__).parent
MODES = ("keyword", "meaning", "hybrid")
LANGS = {"en": "English", "ar": "Formal Arabic", "arz": "Egyptian Arabic"}


def read_questions(split: str) -> list[dict]:
    lines = (HERE / "questions.jsonl").read_text(encoding="utf-8").splitlines()
    return [q for q in map(json.loads, lines) if q["split"] == split]


def found_at(index: Index, question: dict, mode: str, k: int = 3) -> int | None:
    sections = [h.chunk.section for h in index.search(question["question"], mode, k)]
    gold = question["answer_section"]
    return sections.index(gold) + 1 if gold in sections else None


def hit_rate(ranks: list[int | None], k: int) -> float:
    return sum(r is not None and r <= k for r in ranks) / len(ranks)


def similarity(index: Index, question: dict) -> float:
    return max(h.similarity for h in index.search(question["question"]))


def accuracy_at(limit: float, scores: list[float], covered: list[bool]) -> float:
    """Average of 'covered questions answered' and 'other questions refused'."""
    s, c = np.array(scores), np.array(covered)
    return float(((s[c] >= limit).mean() + (s[~c] < limit).mean()) / 2)


def main() -> None:
    index = Index(load_chunks(), default_embed())
    lines = ["# Results on the test questions", "", "| Search | Language | Questions | Right section first | In top 3 |", "|---|---|---|---|---|"]
    test = read_questions("test")
    covered = [q for q in test if q["answer_section"]]
    for mode in MODES:
        for lang, name in {**LANGS, None: "**All**"}.items():
            questions = [q for q in covered if lang in (None, q["lang"])]
            ranks = [found_at(index, q, mode) for q in questions]
            lines.append(f"| {mode} | {name} | {len(ranks)} | {hit_rate(ranks, 1):.0%} | {hit_rate(ranks, 3):.0%} |")

    tune = read_questions("tune")
    tune_scores = [similarity(index, q) for q in tune]
    tune_covered = [bool(q["answer_section"]) for q in tune]
    limits = np.round(np.arange(0.2, 0.8, 0.01), 2)
    best = [x for x in limits if accuracy_at(x, tune_scores, tune_covered)
            == max(accuracy_at(y, tune_scores, tune_covered) for y in limits)]
    limit = float(best[len(best) // 2])

    scores = {q["question"]: similarity(index, q) for q in test}
    answered = [q for q in covered if scores[q["question"]] >= limit]
    others = [q for q in test if not q["answer_section"]]
    refused = [q for q in others if scores[q["question"]] < limit]
    lines += ["", f"Refusal limit chosen on the tune questions: {limit:.2f}", "",
              f"- Covered questions answered: {len(answered)} of {len(covered)}",
              f"- Other questions refused: {len(refused)} of {len(others)}", "",
              "## Mistakes (hybrid search)", ""]
    for q in covered:
        rank = found_at(index, q, "hybrid")
        if rank != 1:
            top = index.search(q["question"])[0].chunk.section
            lines.append(f"- {q['question']} - expected `{q['answer_section']}`, got `{top}`"
                         f" ({'in top 3' if rank else 'not in top 3'})")
    lines += [f"- Wrongly refused: {q['question']}" for q in covered if q not in answered]
    lines += [f"- Should have been refused: {q['question']}" for q in others if q not in refused]
    (HERE / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Saved eval/results.md, limit", limit)


if __name__ == "__main__":
    main()
