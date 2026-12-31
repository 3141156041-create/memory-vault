"""memory-vault: a local, zero-dependency second brain."""

from .search import TFIDFIndex
from .vault import Note, Vault, VaultError

__version__ = "0.3.0"
__all__ = ["Note", "TFIDFIndex", "Vault", "VaultError", "__version__"]
