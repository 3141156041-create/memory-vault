# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""memory-vault: a local, zero-dependency second brain."""

from .search import TFIDFIndex
from .vault import Note, Vault, VaultError

__version__ = "0.3.2"
__all__ = ["Note", "TFIDFIndex", "Vault", "VaultError", "__version__"]
