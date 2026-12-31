# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Unicode-aware tokenizer tuned for TF-IDF over personal notes.

- Space-separated scripts (English, Spanish, Russian, Arabic, Korean, ...)
  tokenise on word boundaries.
- Scripts written without spaces (Chinese hanzi, Japanese kana) emit
  unigrams *and* bigrams, so a query for ``记忆库`` still matches a note
  containing ``本地记忆库管理`` without needing a segmentation dictionary.
"""

from __future__ import annotations

import re

_WORD = re.compile(r"[^\W_]+", re.UNICODE)

# Small stopword set: removing these keeps TF-IDF focused on content words.
# Deliberately tiny — aggressive stopword lists hurt recall on short notes.
STOPWORDS = frozenset(
    """
    the a an and or of to in is are was were be been for on with as at by it
    this that from what which who whom how when where why can could should
    would do does did i you he she we they my your his her our their me him
    的 了 是 在 和 与 及 或 我 你 他 她 它 我们 你们 他们 这 那 有 没有 一个
    """.split()
)


def _is_cjk(char: str) -> bool:
    code = ord(char)
    return (
        0x4E00 <= code <= 0x9FFF      # CJK unified ideographs
        or 0x3400 <= code <= 0x4DBF   # extension A
        or 0x3040 <= code <= 0x30FF   # hiragana + katakana
        or 0xF900 <= code <= 0xFAFF   # compatibility ideographs
    )


def tokenize(text: str, *, keep_stopwords: bool = False) -> list[str]:
    """Split ``text`` into lowercase search tokens."""
    tokens: list[str] = []
    for match in _WORD.finditer(text.lower()):
        word = match.group(0)
        if any(_is_cjk(c) for c in word):
            # Emit each CJK run as unigrams + bigrams; keep any embedded
            # latin/digit run as a whole word (e.g. "用python写" -> python).
            run: list[str] = []
            runs: list[tuple[bool, str]] = []
            for char in word:
                cjk = _is_cjk(char)
                if run and runs and runs[-1][0] == cjk:
                    runs[-1] = (cjk, runs[-1][1] + char)
                else:
                    runs.append((cjk, char))
                run.append(char)
            for cjk, segment in runs:
                if not cjk:
                    tokens.append(segment)
                elif len(segment) == 1:
                    tokens.append(segment)
                else:
                    tokens.extend(segment)  # unigrams
                    tokens.extend(
                        segment[i:i + 2] for i in range(len(segment) - 1)
                    )  # bigrams
        else:
            tokens.append(word)
    if not keep_stopwords:
        tokens = [tok for tok in tokens if tok not in STOPWORDS]
    return tokens
