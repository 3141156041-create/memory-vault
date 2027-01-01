# Локальный второй мозг

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский** · [العربية](README.ar.md)

> Локальный второй мозг: импортируйте заметки, ищите по ним и задавайте вопросы — ответы из ваших собственных слов, с источниками. Без сети, без аккаунта, без зависимостей.

## Возможности

- **Импорт в один клик** — файлы `.txt` / `.md` или целые папки (рекурсивно), дедупликация по SHA-256 для безопасного повторного импорта; UTF-8 и GB18030 обрабатываются.
- **Локальный полнотекстовый поиск** — TF-IDF по абзацам с бонусом за точную фразу; китайский/японский индексируется униграммами + биграммами, сегментатор не нужен.
- **Вопросы с источниками** — экстрактивный Q&A: предложения ответа цитируются дословно из ваших заметок, каждое как `файл:строка`. Никаких выдуманных воспоминаний.
- **Чистое Markdown-хранилище** — заметки остаются читаемыми файлами `.md` с frontmatter (заголовок, теги, источник). Без базы данных и привязки.
- **10 языков** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` переключает весь CLI; хранилище запоминает выбор.
- **Ноль зависимостей** — только стандартная библиотека Python 3.10+. Ничего не покидает вашу машину.

## Быстрый старт

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang ru init
python3 -m memory_vault --lang ru import examples/notes
python3 -m memory_vault --lang ru search "coffee water temperature"
python3 -m memory_vault --lang ru ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang ru stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## Команды

| Command | |
|---|---|
| `memory-vault init` | Создать хранилище |
| `memory-vault import <path...>` | Импортировать файлы/папки |
| `memory-vault add <title> [content]` | Добавить заметку из текста (или stdin) |
| `memory-vault list` | Список заметок (`--tag`, `--json`) |
| `memory-vault show <id>` | Показать одну заметку |
| `memory-vault remove <id>` | Удалить одну заметку |
| `memory-vault search <query...>` | Полнотекстовый поиск TF-IDF (`-k`, `--json`) |
| `memory-vault ask <question...>` | Задать вопрос, ответ с источниками (`-k`, `--json`) |
| `memory-vault stats` | Статистика: заметки/символы/теги |

## Как это работает

Заметки делятся на абзацные фрагменты с учётом заголовков. Каждый фрагмент токенизируется (слова для языков с пробелами; униграммы + биграммы для китайского/японского), взвешивается TF-IDF и ранжируется по косинусной близости к запросу. Затем `ask` выбирает предложения с наибольшим пересечением терминов из лучших фрагментов и цитирует точный файл и строку. Индекс пересобирается в памяти при каждом запуске — для личного хранилища это миллисекунды, и он никогда не устаревает.

## Формат хранилища

Хранилище — просто папка: `.memory-vault.json` (настройки) и `notes/*.md`. Редактируйте файлы в любом Markdown-редакторе; memory-vault читает их как есть.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## Конфиденциальность и ограничения

Всё работает локально; нет телеметрии и сетевого кода. Ответы экстрактивные, а не генерируемые: если в заметках нет ответа, программа так и скажет, а не будет гадать. Семантический поиск и импорт PDF вне рамок этого MVP.

## Разработка

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — см. [LICENSE](LICENSE).
