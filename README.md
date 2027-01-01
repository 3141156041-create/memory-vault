# Local Second Brain

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**English** · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `memory-vault-windows.exe`（Windows）/ `memory-vault-macos` / `memory-vault-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


> A local second brain: import your notes, search them, and ask questions — answered from your own words, with citations. No account, no dependencies; notes never leave your computer (the only network use is the optional update check).

## Features

- **One-click import** — `.txt` / `.md` files or whole folders (recursive), with SHA-256 de-duplication so re-importing is safe; UTF-8 and GB18030 encodings handled.
- **Local full-text search** — TF-IDF over paragraph chunks with an exact-phrase boost; Chinese/Japanese text is indexed as unigrams + bigrams, so no word segmentation is needed.
- **Ask with citations** — extractive Q&A: answer sentences are lifted verbatim from your notes, each cited as `file:line`. It cannot invent a memory you never wrote.
- **Plain Markdown vault** — notes stay as readable `.md` files with frontmatter (title, tags, source). No database, no lock-in.
- **10 languages** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` switches the whole CLI; the vault remembers your choice.
- **Clean window, auto-detect** — double-click opens a minimal window that auto-detects your existing vault and shows its stats; no vault yet? One click sets one up, then one-click import (files/folder/path), add, search and cited Q&A. 10 languages, dark mode follows the system.
- **Online updates** — the window checks GitHub Releases on open (banner + one-click download of your system's package; sidebar button re-checks; offline never blocks opening). CLI: `memory-vault update` (`--check` to only check).
- **Zero dependencies** — Python 3.10+ standard library only. Your notes never leave your machine.

## Quick start

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang en init
python3 -m memory_vault --lang en import examples/notes
python3 -m memory_vault --lang en search "coffee water temperature"
python3 -m memory_vault --lang en ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang en stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## Commands

| Command | |
|---|---|
| `memory-vault init` | Create a vault |
| `memory-vault import <path...>` | Import files/folders |
| `memory-vault add <title> [content]` | Add a note from text (or stdin) |
| `memory-vault list` | List notes (`--tag`, `--json`) |
| `memory-vault show <id>` | Show one note |
| `memory-vault remove <id>` | Delete one note |
| `memory-vault search <query...>` | TF-IDF full-text search (`-k`, `--json`) |
| `memory-vault ask <question...>` | Ask a question, cited answer (`-k`, `--json`) |
| `memory-vault stats` | Note / character / tag statistics |
| `memory-vault update` | Check GitHub Releases and download the new version (`--check` = check only) |

## How it works

Notes are split into heading-aware paragraph chunks. Each chunk is tokenised (words for space-separated scripts; unigrams + bigrams for Chinese/Japanese), weighted with TF-IDF, and ranked by cosine similarity against your query. `ask` then picks the sentences with the strongest term overlap from the top chunks and cites the exact file and line of each. The index is rebuilt in memory on every run — for a personal vault that takes milliseconds and can never go stale.

## Vault format

A vault is just a folder: `.memory-vault.json` (settings) plus `notes/*.md`. Edit the files in any Markdown editor; memory-vault reads them as they are.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## Privacy & limits

Everything runs locally; there is no telemetry, and the only network code is the optional software-update check against this project's GitHub Releases (notes are never uploaded). Answers are extractive, not generated — if your notes don't contain the answer, it says so instead of guessing. Semantic/embedding search and PDF import are intentionally out of scope for this MVP.

## Development

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — see [LICENSE](LICENSE).

## Copyright & License

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create). Licensed under the MIT License (see
`LICENSE`); copyright notice and watermark (`MUSE-WM-7c7262d2-9e0fa62d`) must be retained.
Name/icon are not licensed under MIT. See `NOTICE.md`; verify integrity
with `python pack_entry.py --verify-integrity`.
