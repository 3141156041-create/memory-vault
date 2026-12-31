# memory-vault

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

> ローカルの第二の脳：ノートを取り込み、検索し、質問できます。答えはあなた自身の文章から出典付きで抽出。ネットワーク不要、アカウント不要、依存ゼロ。

## 機能

- **ワンクリック取り込み** — `.txt` / `.md` ファイルやフォルダ全体（再帰）。SHA-256 で重複を除くので再取り込みも安全。UTF-8 と GB18030 に対応。
- **ローカル全文検索** — 段落単位の TF-IDF＋完全一致フレーズのブースト。日本語・中国語はユニグラム＋バイグラムで索引化し、形態素解析は不要。
- **出典付き質問** — 抽出型 Q&A：回答文はノートからそのまま引用され、各文に `ファイル:行` の出典が付きます。書いていない記憶を捏造しません。
- **プレーンな Markdown ボールト** — ノートは frontmatter（タイトル、タグ、出典）付きの `.md` ファイルのまま。データベースなし、ロックインなし。
- **10 言語** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` で CLI 全体を切り替え。ボールトが選択を記憶します。
- **依存ゼロ** — Python 3.10+ 標準ライブラリのみ。データがマシンの外に出ることはありません。

## クイックスタート

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang ja init
python3 -m memory_vault --lang ja import examples/notes
python3 -m memory_vault --lang ja search "coffee water temperature"
python3 -m memory_vault --lang ja ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang ja stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## コマンド

| Command | |
|---|---|
| `memory-vault init` | ボールトを作成 |
| `memory-vault import <path...>` | ファイル/フォルダを取り込む |
| `memory-vault add <title> [content]` | テキストからノート追加（stdin 可） |
| `memory-vault list` | ノート一覧（`--tag`、`--json`） |
| `memory-vault show <id>` | ノートを1件表示 |
| `memory-vault remove <id>` | ノートを1件削除 |
| `memory-vault search <query...>` | TF-IDF 全文検索（`-k`、`--json`） |
| `memory-vault ask <question...>` | 質問する（出典付き回答、`-k`、`--json`） |
| `memory-vault stats` | ノート数/文字数/タグの統計 |

## 仕組み

ノートは見出しを考慮した段落チャンクに分割されます。各チャンクをトークン化（空白区切りの言語は単語、日本語・中国語はユニグラム＋バイグラム）し、TF-IDF で重み付けしてクエリとのコサイン類似度で順位付けします。`ask` は上位チャンクから語の重なりが最も大きい文を選び、正確なファイルと行を引用します。索引は実行のたびにメモリ上で再構築されるため、個人用ボールトでは数ミリ秒で、古くなることもありません。

## ボールト形式

ボールトはただのフォルダです：`.memory-vault.json`（設定）と `notes/*.md`。好きな Markdown エディタで編集でき、memory-vault はそのまま読み取ります。

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## プライバシーと制限

すべてローカルで動作し、テレメトリもネットワークコードもありません。回答は生成ではなく抽出です。ノートに答えがなければ、推測せずその旨を伝えます。意味検索（埋め込み）と PDF 取り込みはこの MVP の範囲外です。

## 開発

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — [LICENSE](LICENSE) を参照。
