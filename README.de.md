# Lokales Zweitgehirn

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

> Ein lokales zweites Gehirn: Notizen importieren, durchsuchen und Fragen stellen — Antworten aus deinen eigenen Worten, mit Quellenangaben. Kein Netzwerk, kein Konto, keine Abhängigkeiten.

## Funktionen

- **Import mit einem Klick** — `.txt`-/`.md`-Dateien oder ganze Ordner (rekursiv), SHA-256-Deduplizierung für sicheres Re-Importieren; UTF-8 und GB18030 werden verarbeitet.
- **Lokale Volltextsuche** — TF-IDF über Absatz-Chunks mit Exakt-Phrasen-Boost; Chinesisch/Japanisch wird als Unigramme + Bigramme indexiert, kein Segmentierer nötig.
- **Fragen mit Quellen** — extraktives Q&A: Antwortsätze werden wörtlich aus deinen Notizen zitiert, jeder als `Datei:Zeile`. Es erfindet keine Erinnerung, die du nie geschrieben hast.
- **Reiner Markdown-Vault** — Notizen bleiben lesbare `.md`-Dateien mit Frontmatter (Titel, Tags, Quelle). Keine Datenbank, kein Lock-in.
- **10 Sprachen** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` schaltet die gesamte CLI um; der Vault merkt sich deine Wahl.
- **Null Abhängigkeiten** — nur Python-3.10+-Standardbibliothek. Nichts verlässt deinen Rechner.

## Schnellstart

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang de init
python3 -m memory_vault --lang de import examples/notes
python3 -m memory_vault --lang de search "coffee water temperature"
python3 -m memory_vault --lang de ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang de stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## Befehle

| Command | |
|---|---|
| `memory-vault init` | Vault erstellen |
| `memory-vault import <path...>` | Dateien/Ordner importieren |
| `memory-vault add <title> [content]` | Notiz aus Text hinzufügen (oder stdin) |
| `memory-vault list` | Notizen auflisten (`--tag`, `--json`) |
| `memory-vault show <id>` | Eine Notiz anzeigen |
| `memory-vault remove <id>` | Eine Notiz löschen |
| `memory-vault search <query...>` | TF-IDF-Volltextsuche (`-k`, `--json`) |
| `memory-vault ask <question...>` | Frage stellen, Antwort mit Quellen (`-k`, `--json`) |
| `memory-vault stats` | Statistik: Notizen/Zeichen/Tags |

## So funktioniert es

Notizen werden in überschriftenbewusste Absatz-Chunks zerlegt. Jeder Chunk wird tokenisiert (Wörter bei Sprachen mit Leerzeichen; Unigramme + Bigramme bei Chinesisch/Japanisch), per TF-IDF gewichtet und nach Kosinus-Ähnlichkeit zur Anfrage sortiert. `ask` wählt dann die Sätze mit der größten Begriffsüberlappung aus den Top-Chunks und zitiert exakte Datei und Zeile. Der Index wird bei jedem Lauf im Speicher neu aufgebaut — bei einem persönlichen Vault Millisekunden, und er kann nie veralten.

## Vault-Format

Ein Vault ist nur ein Ordner: `.memory-vault.json` (Einstellungen) plus `notes/*.md`. Bearbeite die Dateien in jedem Markdown-Editor; memory-vault liest sie, wie sie sind.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## Privatsphäre & Grenzen

Alles läuft lokal; keine Telemetrie, kein Netzwerkcode. Antworten sind extraktiv, nicht generiert — steht die Antwort nicht in deinen Notizen, sagt es das, statt zu raten. Semantische Suche und PDF-Import sind bewusst nicht Teil dieses MVP.

## Entwicklung

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — siehe [LICENSE](LICENSE).
