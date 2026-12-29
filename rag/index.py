"""Load the documents and search them by keyword, by meaning, or both."""
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from rank_bm25 import BM25Okapi

from rag.text import tokenize

DOCS = Path(__file__).resolve().parents[1] / "docs"
MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
Embed = Callable[[list[str]], np.ndarray]


@dataclass(frozen=True)
class Chunk:
    section: str  # for example "returns/refund-time"; the same in both languages
    lang: str
    title: str
    text: str


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float
    similarity: float  # cosine similarity, used to decide whether to answer at all


def load_chunks(root: Path = DOCS) -> list[Chunk]:
    chunks = []
    for path in sorted(root.glob("*/*.md")):
        for block in path.read_text(encoding="utf-8").split("## ")[1:]:
            heading, body = block.split("\n", 1)
            name, title = heading.split(" | ", 1)
            chunks.append(Chunk(f"{path.stem}/{name}", path.parent.name, title.strip(), body.strip()))
    return chunks


def default_embed() -> Embed:
    from fastembed import TextEmbedding

    model = TextEmbedding(MODEL)
    return lambda texts: np.array(list(model.embed(texts)))


def unit(vectors: np.ndarray) -> np.ndarray:
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


class Index:
    def __init__(self, chunks: list[Chunk], embed: Embed):
        self.chunks = chunks
        self.embed = embed
        texts = [f"{c.title}. {c.text}" for c in chunks]
        self.bm25 = BM25Okapi([tokenize(t) for t in texts])
        # Titles read like questions and texts hold the details, so each gets its own vector.
        self.title_vectors = unit(embed([c.title for c in chunks]))
        self.text_vectors = unit(embed([c.text for c in chunks]))

    def search(self, question: str, mode: str = "hybrid", k: int = 3) -> list[Hit]:
        vector = unit(self.embed([question]))[0]
        similarity = np.maximum(self.title_vectors @ vector, self.text_vectors @ vector)
        keyword = self.bm25.get_scores(tokenize(question))
        if mode == "meaning":
            scores = similarity
        elif mode == "keyword":
            scores = keyword
        elif mode == "hybrid":
            scores = reciprocal_rank(similarity) + reciprocal_rank(keyword)
        else:
            raise ValueError(f"Unknown mode: {mode}")

        # Both languages describe the same sections, so keep the best chunk of each.
        hits, seen = [], set()
        for i in np.argsort(-scores, kind="stable"):
            chunk = self.chunks[i]
            if chunk.section not in seen:
                seen.add(chunk.section)
                hits.append(Hit(chunk, float(scores[i]), float(similarity[i])))
            if len(hits) == k:
                break
        return hits


def reciprocal_rank(scores: np.ndarray, constant: int = 60) -> np.ndarray:
    """Turn scores into rank points, so two different scales can be added.

    Chunks with no keyword match get no points.
    """
    ranks = np.empty(len(scores))
    ranks[np.argsort(-scores, kind="stable")] = np.arange(1, len(scores) + 1)
    return np.where(scores > 0, 1 / (constant + ranks), 0)
