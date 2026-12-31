# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Command-line interface.

Language resolution order: ``--lang`` flag > ``MEMORY_VAULT_LANG``
environment variable > the vault's saved language > English.
Vault location: ``--vault`` flag > ``MEMORY_VAULT_HOME`` > ``./memory-vault``.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import __version__
from .i18n import LANGS, normalize_lang, t
from .search import TFIDFIndex
from .vault import Vault, VaultError


def _prescan_lang(argv: list[str]) -> str | None:
    for i, arg in enumerate(argv):
        if arg == "--lang" and i + 1 < len(argv):
            return argv[i + 1]
        if arg.startswith("--lang="):
            return arg.split("=", 1)[1]
    return None


def _default_vault() -> str:
    return os.environ.get("MEMORY_VAULT_HOME") or str(Path.cwd() / "memory-vault")


def build_parser(lang: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="memory-vault", description=t(lang, "app_desc"))
    parser.add_argument("--version", action="version", version=f"memory-vault {__version__}")
    parser.add_argument("--lang", default=None,
                        help=f"UI language: {', '.join(LANGS)} (e.g. --lang zh)")
    parser.add_argument("--vault", default=None, help="vault folder (default: ./memory-vault)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help=t(lang, "help_init"))

    p_import = sub.add_parser("import", help=t(lang, "help_import"))
    p_import.add_argument("paths", nargs="+", help=".txt/.md files or folders")
    p_import.add_argument("--tags", default="", help="comma-separated tags for imported notes")
    p_import.add_argument("--no-recursive", action="store_true",
                          help="do not descend into sub-folders")

    p_add = sub.add_parser("add", help=t(lang, "help_add"))
    p_add.add_argument("title")
    p_add.add_argument("content", nargs="?", default="",
                       help="note text (omit to read from stdin)")
    p_add.add_argument("--tags", default="", help="comma-separated tags")

    p_list = sub.add_parser("list", help=t(lang, "help_list"))
    p_list.add_argument("--tag", default=None, help="only notes with this tag")
    p_list.add_argument("--json", action="store_true")

    p_show = sub.add_parser("show", help=t(lang, "help_show"))
    p_show.add_argument("id", help="note id (filename stem) or exact title")

    p_remove = sub.add_parser("remove", help=t(lang, "help_remove"))
    p_remove.add_argument("id")

    for name, key in (("search", "help_search"), ("ask", "help_ask")):
        p = sub.add_parser(name, help=t(lang, key))
        p.add_argument("query", nargs="+")
        p.add_argument("-k", "--top-k", type=int, default=5)
        p.add_argument("--json", action="store_true")

    p_stats = sub.add_parser("stats", help=t(lang, "help_stats"))
    p_stats.add_argument("--json", action="store_true")

    p_update = sub.add_parser("update", help=t(lang, "help_update"))
    p_update.add_argument("--check", action="store_true",
                          help="only check, do not download")
    return parser


def _split_tags(raw: str) -> list[str]:
    return [tag.strip() for tag in raw.replace("，", ",").split(",") if tag.strip()]


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    # Language for --help text must be known before argparse runs.
    help_lang = normalize_lang(
        _prescan_lang(argv) or os.environ.get("MEMORY_VAULT_LANG")
    )
    args = build_parser(help_lang).parse_args(argv)

    vault = Vault(args.vault or _default_vault())
    lang = normalize_lang(
        args.lang
        or os.environ.get("MEMORY_VAULT_LANG")
        or vault.config().get("lang")
    )

    try:
        return _dispatch(args, vault, lang)
    except VaultError as exc:
        message = str(exc)
        if message.startswith("vault_not_found:"):
            print(t(lang, "vault_not_found", path=message.split(":", 1)[1]),
                  file=sys.stderr)
        else:
            print(message, file=sys.stderr)
        return 2


def _dispatch(args: argparse.Namespace, vault: Vault, lang: str) -> int:
    command = args.command

    if command == "update":
        from . import updates
        info = updates.check_software_update()
        if info["error"]:
            print(t(lang, "update_failed", error=info["error"]),
                  file=sys.stderr)
            return 1
        if not info["update"]:
            print(t(lang, "up_to_date", current=info["current"]))
            return 0
        print(t(lang, "update_available", latest=info["latest"],
                current=info["current"]))
        if args.check:
            print(info["url"])
            return 0
        if not info["asset"]:
            print(t(lang, "update_no_asset", url=info["url"]),
                  file=sys.stderr)
            return 1
        path = updates.download_update(info["asset"])
        print(t(lang, "update_downloaded", path=path))
        return 0

    if command == "init":
        created = vault.init(lang=lang)
        key = "initialized" if created else "already_initialized"
        print(t(lang, key, path=vault.root))
        return 0

    if command == "import":
        report = vault.import_paths(
            args.paths, tags=_split_tags(args.tags),
            recursive=not args.no_recursive,
        )
        for note in report.imported:
            print(f"  + {note.title} ({note.id}) — {t(lang, 'imported')}")
        for path in report.skipped:
            print(f"  = {path} — {t(lang, 'skipped_duplicate')}")
        for path, reason in report.errors:
            key = reason if reason in ("file_not_found", "unsupported") else None
            print(f"  ! {t(lang, key, path=path) if key else f'{path}: {reason}'}",
                  file=sys.stderr)
        print(t(lang, "import_summary", imported=len(report.imported),
                skipped=len(report.skipped), errors=len(report.errors)))
        return 0 if not report.errors else 1

    if command == "add":
        content = args.content or sys.stdin.read()
        note = vault.add_note(args.title, content, tags=_split_tags(args.tags))
        print(t(lang, "note_added", title=note.title, id=note.id))
        return 0

    if command == "list":
        notes = vault.list_notes()
        if args.tag:
            notes = [n for n in notes if args.tag in n.tags]
        if args.json:
            print(json.dumps(
                [{"id": n.id, "title": n.title, "tags": n.tags,
                  "path": str(n.path), "characters": n.char_count} for n in notes],
                ensure_ascii=False, indent=2))
            return 0
        if not notes:
            print(t(lang, "no_notes"))
            return 0
        print(t(lang, "notes_header", count=len(notes), path=vault.root))
        for note in notes:
            tags = f"  [{', '.join(note.tags)}]" if note.tags else ""
            print(f"  {note.id}  —  {note.title}{tags}")
        return 0

    if command == "show":
        note = vault.get_note(args.id)
        if note is None:
            print(t(lang, "note_not_found", id=args.id), file=sys.stderr)
            return 2
        print(f"# {note.title}")
        if note.tags:
            print(f"{t(lang, 'tags')}: {', '.join(note.tags)}")
        if note.source:
            print(f"{t(lang, 'source')}: {note.source}")
        print()
        print(note.body)
        return 0

    if command == "remove":
        note = vault.remove_note(args.id)
        if note is None:
            print(t(lang, "note_not_found", id=args.id), file=sys.stderr)
            return 2
        print(t(lang, "removed", id=note.id))
        return 0

    if command in ("search", "ask"):
        query = " ".join(args.query)
        index = TFIDFIndex(vault.list_notes())
        if command == "search":
            results = index.search(query, top_k=args.top_k)
            if args.json:
                print(json.dumps(
                    [{"title": r.chunk.title, "note_id": r.chunk.note_id,
                      "score": r.score, "snippet": r.snippet,
                      "citation": r.chunk.citation} for r in results],
                    ensure_ascii=False, indent=2))
                return 0
            if not results:
                print(t(lang, "no_results", query=query))
                return 0
            print(t(lang, "search_results", count=len(results), query=query))
            for i, result in enumerate(results, 1):
                print(f"\n[{i}] {result.chunk.title}  "
                      f"({t(lang, 'score')} {result.score})")
                print(f"    {result.snippet}")
                print(f"    {t(lang, 'source')}: {result.chunk.citation}")
            return 0
        answer = index.ask(query, top_k=args.top_k)
        if args.json:
            print(json.dumps(
                {"question": query,
                 "answer": [{"sentence": s, "citation": c.citation,
                             "title": c.title} for s, c in answer.sentences]},
                ensure_ascii=False, indent=2))
            return 0
        if not answer.found:
            print(t(lang, "no_answer"))
            return 0
        print(t(lang, "answer_header"))
        for i, (sentence, _chunk) in enumerate(answer.sentences, 1):
            print(f"  {sentence} [{i}]")
        print(f"\n{t(lang, 'sources_header')}")
        for i, (_sentence, chunk) in enumerate(answer.sentences, 1):
            print(f"  [{i}] {chunk.title} — {chunk.citation}")
        return 0

    if command == "stats":
        stats = vault.stats()
        if args.json:
            print(json.dumps(stats, ensure_ascii=False, indent=2))
            return 0
        print(f"{t(lang, 'stats_notes')}: {stats['notes']}")
        print(f"{t(lang, 'stats_chars')}: {stats['characters']}")
        tag_line = ", ".join(f"{k} ({v})" for k, v in stats["tags"].items()) or "-"
        print(f"{t(lang, 'stats_tags')}: {tag_line}")
        return 0

    return 2  # pragma: no cover - argparse restricts commands


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
