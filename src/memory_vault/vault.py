# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Markdown memory-vault storage.

A vault is a plain folder you own::

    my-vault/
      .memory-vault.json     # {"version": 1, "lang": "zh", "created_at": ...}
      notes/
        my-first-note.md     # YAML-ish frontmatter + Markdown body
        ...

No database, no lock-in: every note stays readable (and editable) in any
Markdown editor, and deleting the tool never deletes your memory.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

SUPPORTED_SUFFIXES = {".txt", ".md", ".markdown"}
CONFIG_NAME = ".memory-vault.json"


class VaultError(Exception):
    """Raised for user-facing vault problems (missing vault, bad id, ...)."""


@dataclass
class Note:
    id: str                 # filename stem, stable identifier
    title: str
    path: Path
    body: str               # Markdown body without frontmatter
    tags: list[str] = field(default_factory=list)
    source: str = ""        # original file the note was imported from
    created_at: str = ""
    body_start_line: int = 1  # 1-based line where body starts in the file

    @property
    def char_count(self) -> int:
        return len(self.body)


@dataclass
class ImportReport:
    imported: list[Note] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)   # duplicates
    errors: list[tuple[Path, str]] = field(default_factory=list)


def slugify(title: str, fallback_seed: str = "") -> str:
    """Filesystem-safe slug that keeps CJK / Cyrillic / Arabic letters."""
    slug = re.sub(r"[^\w]+", "-", title.strip().lower(), flags=re.UNICODE)
    slug = slug.strip("-_")[:60].strip("-")
    if not slug:
        digest = hashlib.sha256((title + fallback_seed).encode()).hexdigest()[:8]
        slug = f"note-{digest}"
    return slug


def read_text_file(path: Path) -> str:
    """Read a note file, tolerating the encodings people actually have.

    UTF-8 first, then GB18030 (common for Chinese .txt exports), then a
    lossy UTF-8 read so one bad byte never blocks an import.
    """
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str, int]:
    """Split a leading ``---`` frontmatter block from the body.

    Returns ``(meta, body, body_start_line)`` where the line number is
    1-based in the original file, so citations point at real lines.
    Only flat ``key: value`` pairs are understood — enough for our notes
    and for most hand-written ones.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, 1
    meta: dict[str, str] = {}
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            body = "\n".join(lines[idx + 1:])
            return meta, body.lstrip("\n"), idx + 2
        if ":" in lines[idx]:
            key, _, value = lines[idx].partition(":")
            meta[key.strip().lower()] = value.strip().strip("\"'")
    return {}, text, 1  # unterminated block: treat everything as body


def _parse_tags(raw: str) -> list[str]:
    raw = raw.strip().strip("[]")
    return [t.strip().strip("\"'") for t in re.split(r"[,，]", raw) if t.strip()]


def extract_title(body: str, fallback: str) -> str:
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip() or fallback
        return stripped[:80]
    return fallback


def _content_hash(body: str) -> str:
    normalised = re.sub(r"\s+", " ", body.strip().lower())
    return hashlib.sha256(normalised.encode("utf-8")).hexdigest()


class Vault:
    def __init__(self, root: str | Path):
        self.root = Path(root).expanduser()
        self.notes_dir = self.root / "notes"

    # -- lifecycle ---------------------------------------------------------
    @property
    def config_path(self) -> Path:
        return self.root / CONFIG_NAME

    def exists(self) -> bool:
        return self.config_path.is_file() and self.notes_dir.is_dir()

    def init(self, lang: str = "en") -> bool:
        """Create the vault. Returns False if it already existed."""
        if self.exists():
            return False
        self.notes_dir.mkdir(parents=True, exist_ok=True)
        config = {
            "version": 1,
            "lang": lang,
            "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        self.config_path.write_text(
            json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        return True

    def config(self) -> dict:
        if not self.config_path.is_file():
            return {}
        try:
            return json.loads(self.config_path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            return {}

    def require(self) -> None:
        if not self.exists():
            raise VaultError(f"vault_not_found:{self.root}")

    # -- reading -----------------------------------------------------------
    def _load_note(self, path: Path) -> Note:
        text = read_text_file(path)
        meta, body, start_line = parse_frontmatter(text)
        return Note(
            id=path.stem,
            title=meta.get("title") or extract_title(body, path.stem),
            path=path,
            body=body,
            tags=_parse_tags(meta.get("tags", "")),
            source=meta.get("source", ""),
            created_at=meta.get("created_at", "") or meta.get("imported_at", ""),
            body_start_line=start_line,
        )

    def list_notes(self) -> list[Note]:
        self.require()
        notes = [self._load_note(p) for p in sorted(self.notes_dir.glob("*.md"))]
        return sorted(notes, key=lambda n: n.title.lower())

    def get_note(self, note_id: str) -> Note | None:
        """Look up by id, or by exact title (case-insensitive)."""
        self.require()
        # Refuse path traversal: an id is a filename stem, never a path.
        if "/" in note_id or "\\" in note_id or note_id in ("", ".", ".."):
            return None
        candidate = self.notes_dir / f"{note_id}.md"
        if candidate.is_file():
            return self._load_note(candidate)
        for note in self.list_notes():
            if note.title.lower() == note_id.lower():
                return note
        return None

    def stats(self) -> dict:
        notes = self.list_notes()
        tags: dict[str, int] = {}
        for note in notes:
            for tag in note.tags:
                tags[tag] = tags.get(tag, 0) + 1
        return {
            "path": str(self.root),
            "notes": len(notes),
            "characters": sum(n.char_count for n in notes),
            "tags": dict(sorted(tags.items(), key=lambda kv: -kv[1])),
        }

    # -- writing -----------------------------------------------------------
    def _unique_path(self, slug: str) -> Path:
        candidate = self.notes_dir / f"{slug}.md"
        counter = 2
        while candidate.exists():
            candidate = self.notes_dir / f"{slug}-{counter}.md"
            counter += 1
        return candidate

    def _write_note(self, title: str, body: str, tags: list[str], source: str) -> Note:
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        path = self._unique_path(slugify(title, body[:200]))
        safe_title = title.replace("\n", " ").strip() or path.stem
        frontmatter = [
            "---",
            f"title: {safe_title}",
            f"tags: [{', '.join(tags)}]",
            f"source: {source}",
            f"created_at: {now}",
            "---",
            "",
        ]
        content = "\n".join(frontmatter) + body.strip() + "\n"
        path.write_text(content, encoding="utf-8")
        return self._load_note(path)

    def add_note(self, title: str, content: str, tags: list[str] | None = None) -> Note:
        self.require()
        body = content.strip()
        if not body:
            raise VaultError("empty_note")
        if not title.strip():
            title = extract_title(body, "Untitled")
        return self._write_note(title, body, tags or [], source="manual")

    def remove_note(self, note_id: str) -> Note | None:
        note = self.get_note(note_id)
        if note is None:
            return None
        # Belt and braces: only ever delete inside notes/.
        if note.path.resolve().parent != self.notes_dir.resolve():
            raise VaultError("unsafe_path")
        note.path.unlink()
        return note

    # -- import ------------------------------------------------------------
    def import_texts(
        self,
        items: list[tuple[str, str]],
        tags: list[str] | None = None,
    ) -> ImportReport:
        """Import ``(filename, text)`` pairs (window file picker upload).

        Same duplicate rules as :meth:`import_paths`; the original
        filename is kept as the note's source.
        """
        self.require()
        report = ImportReport()
        known_hashes = {_content_hash(n.body) for n in self.list_notes()}
        for name, text in items:
            path = Path(name)
            if path.suffix.lower() not in SUPPORTED_SUFFIXES:
                report.errors.append((path, "unsupported"))
                continue
            meta, body, _ = parse_frontmatter(text)
            body = body.strip()
            if not body:
                report.skipped.append(path)
                continue
            digest = _content_hash(body)
            if digest in known_hashes:
                report.skipped.append(path)
                continue
            title = meta.get("title") or extract_title(body, path.stem)
            note_tags = list(dict.fromkeys(
                (tags or []) + _parse_tags(meta.get("tags", ""))))
            note = self._write_note(title, body, note_tags, source=name)
            known_hashes.add(digest)
            report.imported.append(note)
        return report

    def import_paths(
        self,
        paths: list[str | Path],
        tags: list[str] | None = None,
        recursive: bool = True,
    ) -> ImportReport:
        """One-click import of .txt/.md files or whole folders.

        Duplicates (same normalised body, by SHA-256) are skipped, so
        re-importing the same folder is safe and idempotent.
        """
        self.require()
        report = ImportReport()
        known_hashes = {_content_hash(n.body) for n in self.list_notes()}

        files: list[Path] = []
        for raw in paths:
            path = Path(raw).expanduser()
            if not path.exists():
                report.errors.append((path, "file_not_found"))
            elif path.is_dir():
                pattern = "**/*" if recursive else "*"
                files.extend(
                    sorted(p for p in path.glob(pattern)
                           if p.is_file() and p.suffix.lower() in SUPPORTED_SUFFIXES)
                )
            elif path.suffix.lower() in SUPPORTED_SUFFIXES:
                files.append(path)
            else:
                report.errors.append((path, "unsupported"))

        for path in files:
            try:
                text = read_text_file(path)
            except OSError as exc:
                report.errors.append((path, str(exc)))
                continue
            meta, body, _ = parse_frontmatter(text)
            body = body.strip()
            if not body:
                report.skipped.append(path)
                continue
            digest = _content_hash(body)
            if digest in known_hashes:
                report.skipped.append(path)
                continue
            title = meta.get("title") or extract_title(body, path.stem)
            note_tags = list(dict.fromkeys((tags or []) + _parse_tags(meta.get("tags", ""))))
            note = self._write_note(title, body, note_tags, source=str(path))
            known_hashes.add(digest)
            report.imported.append(note)
        return report
