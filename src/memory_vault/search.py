# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Local full-text retrieval and extractive Q&A.

Everything runs in-process on your own notes: TF-IDF over paragraph-sized
chunks, no embeddings service, no network, no API key. Answers are
*extractive* — sentences lifted verbatim from your notes, each with a
``file:line`` citation — so the tool can never hallucinate a "memory"
you never wrote down.
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass, field

from .tokenizer import tokenize
from .vault import Note

_SENTENCE = re.compile(r"[^。！？.!?\n]+[。！？.!?]?")


@dataclass
class Chunk:
    note_id: str
    title: str
    path: str
    start_line: int   # 1-based, in the note file on disk
    end_line: int
    heading: str
    text: str

    @property
    def citation(self) -> str:
        return f"{self.path}:{self.start_line}"


@dataclass
class SearchResult:
    chunk: Chunk
    score: float
    snippet: str


@dataclass
class Answer:
    question: str
    sentences: list[tuple[str, Chunk]] = field(default_factory=list)

    @property
    def found(self) -> bool:
        return bool(self.sentences)


def chunk_note(note: Note) -> list[Chunk]:
    """Split a note into heading-aware paragraph chunks with line numbers."""
    chunks: list[Chunk] = []
    heading = note.title
    buffer: list[str] = []
    buffer_start = note.body_start_line

    def flush(end_line: int) -> None:
        text = "\n".join(buffer).strip()
        if text:
            chunks.append(Chunk(
                note_id=note.id, title=note.title, path=str(note.path),
                start_line=buffer_start, end_line=end_line,
                heading=heading, text=text,
            ))

    lines = note.body.splitlines()
    for offset, line in enumerate(lines):
        lineno = note.body_start_line + offset
        stripped = line.strip()
        if stripped.startswith("#"):
            flush(lineno - 1)
            buffer = []
            heading = stripped.lstrip("#").strip() or heading
            buffer_start = lineno + 1
        elif not stripped:
            flush(lineno - 1)
            buffer = []
            buffer_start = lineno + 1
        else:
            if not buffer:
                buffer_start = lineno
            buffer.append(stripped)
    flush(note.body_start_line + len(lines) - 1)
    # The title itself is searchable even if it never appears in the body.
    chunks.append(Chunk(
        note_id=note.id, title=note.title, path=str(note.path),
        start_line=1, end_line=1, heading=note.title, text=note.title,
    ))
    return chunks


class TFIDFIndex:
    """In-memory TF-IDF index; rebuilt from the notes on each run.

    For a personal vault (hundreds to a few thousand notes) rebuilding is
    milliseconds and removes any stale-index class of bugs.
    """

    def __init__(self, notes: list[Note]):
        self.chunks: list[Chunk] = []
        for note in notes:
            self.chunks.extend(chunk_note(note))
        self._term_freqs: list[Counter] = []
        doc_freq: Counter = Counter()
        for chunk in self.chunks:
            # Heading terms count double: a section title is a strong signal.
            tokens = tokenize(chunk.text) + tokenize(chunk.heading)
            freq = Counter(tokens)
            self._term_freqs.append(freq)
            doc_freq.update(freq.keys())
        total = max(len(self.chunks), 1)
        self._idf = {
            term: math.log((total + 1) / (df + 1)) + 1.0
            for term, df in doc_freq.items()
        }
        self._norms = [
            math.sqrt(sum((self._weight(tf, term)) ** 2 for term, tf in freq.items())) or 1.0
            for freq in self._term_freqs
        ]

    def _weight(self, tf: int, term: str) -> float:
        return (1.0 + math.log(tf)) * self._idf.get(term, 1.0) if tf else 0.0

    def search(self, query: str, top_k: int = 5) -> list[SearchResult]:
        query_tokens = tokenize(query)
        if not query_tokens or not self.chunks:
            return []
        query_freq = Counter(query_tokens)
        query_norm = math.sqrt(
            sum(self._weight(tf, term) ** 2 for term, tf in query_freq.items())
        ) or 1.0
        phrase = query.strip().lower()

        scored: list[tuple[float, int]] = []
        for idx, freq in enumerate(self._term_freqs):
            dot = sum(
                self._weight(query_freq[term], term) * self._weight(freq[term], term)
                for term in query_freq if term in freq
            )
            if dot <= 0:
                continue
            score = dot / (query_norm * self._norms[idx])
            if len(phrase) >= 3 and phrase in self.chunks[idx].text.lower():
                score *= 1.5  # exact-phrase boost
            scored.append((score, idx))

        scored.sort(reverse=True)
        results: list[SearchResult] = []
        seen_notes: Counter = Counter()
        for score, idx in scored:
            chunk = self.chunks[idx]
            # Keep results diverse: at most two chunks per note.
            if seen_notes[chunk.note_id] >= 2:
                continue
            seen_notes[chunk.note_id] += 1
            results.append(SearchResult(
                chunk=chunk, score=round(score, 4),
                snippet=_snippet(chunk.text, set(query_tokens)),
            ))
            if len(results) >= top_k:
                break
        return results

    def ask(self, question: str, top_k: int = 5, max_sentences: int = 3) -> Answer:
        """Extractive answer: best sentences from the best chunks, cited."""
        results = self.search(question, top_k=top_k)
        query_terms = set(tokenize(question))
        candidates: list[tuple[float, str, Chunk]] = []
        seen: set[str] = set()
        for rank, result in enumerate(results):
            for raw in _SENTENCE.findall(result.chunk.text):
                sentence = raw.strip(" -*#>\t")
                if len(sentence) < 4 or sentence in seen:
                    continue
                overlap = len(query_terms & set(tokenize(sentence)))
                if overlap == 0:
                    continue
                seen.add(sentence)
                # Rank by term overlap, then by chunk relevance.
                candidates.append((overlap + result.score - rank * 0.01,
                                   sentence, result.chunk))
        candidates.sort(key=lambda c: -c[0])
        picked = [(sentence, chunk) for _, sentence, chunk in candidates[:max_sentences]]
        return Answer(question=question, sentences=picked)


def _snippet(text: str, query_terms: set[str], width: int = 220) -> str:
    flat = re.sub(r"\s+", " ", text).strip()
    if len(flat) <= width:
        return flat
    lower = flat.lower()
    positions = [lower.find(term) for term in query_terms if lower.find(term) >= 0]
    centre = min(positions) if positions else 0
    start = max(0, centre - width // 3)
    end = min(len(flat), start + width)
    prefix = "…" if start > 0 else ""
    suffix = "…" if end < len(flat) else ""
    return f"{prefix}{flat[start:end]}{suffix}"
