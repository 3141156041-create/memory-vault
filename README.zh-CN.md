# memory-vault

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · **中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `memory-vault-windows.exe`（Windows）/ `memory-vault-macos` / `memory-vault-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


> 本地第二大脑：导入你的笔记、全文检索、提问问答——答案摘自你自己的文字，并带出处。不要账号、零依赖；笔记永不离开本机（唯一联网是可选的软件更新检查）。

## 功能

- **一键导入**——`.txt` / `.md` 文件或整个文件夹（递归），SHA-256 去重，重复导入也安全；兼容 UTF-8 与 GB18030 编码。
- **本地全文检索**——段落级 TF-IDF + 精确短语加权；中日文按单字+双字切分索引，无需分词词典。
- **带出处问答**——抽取式问答：答案句子原样摘自你的笔记，每句标注 `文件:行号`，绝不编造你没写过的记忆。
- **纯 Markdown 记忆库**——笔记就是带 frontmatter（标题、标签、来源）的 `.md` 文件，没有数据库、不被锁定。
- **10 种语言**——`--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` 切换整个命令行界面，记忆库会记住你的选择。
- **简约窗口，自动检测**——双击打开简约窗口，自动检测本机已有记忆库并显示统计；没有库一键初始化，之后一键导入（文件/文件夹/路径）、新增笔记、搜索、带出处问答。10 种语言，深色模式跟随系统。
- **在线更新**——窗口打开时自动查 GitHub Releases，有新版横幅提示并一键下载对应系统包；侧边栏可手动检查，离线不影响打开。命令行：`memory-vault update`（`--check` 只检查）。
- **零依赖**——仅用 Python 3.10+ 标准库，你的笔记永不离开本机。

## 快速开始

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang zh init
python3 -m memory_vault --lang zh import examples/notes
python3 -m memory_vault --lang zh search "coffee water temperature"
python3 -m memory_vault --lang zh ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang zh stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## 命令

| Command | |
|---|---|
| `memory-vault init` | 创建记忆库 |
| `memory-vault import <path...>` | 导入文件/文件夹 |
| `memory-vault add <title> [content]` | 用文本新增笔记（或从 stdin 读） |
| `memory-vault list` | 列出笔记（`--tag`、`--json`） |
| `memory-vault show <id>` | 查看一条笔记 |
| `memory-vault remove <id>` | 删除一条笔记 |
| `memory-vault search <query...>` | TF-IDF 全文检索（`-k`、`--json`） |
| `memory-vault ask <question...>` | 提问，带出处回答（`-k`、`--json`） |
| `memory-vault stats` | 笔记/字符/标签统计 |
| `memory-vault update` | 查 GitHub Releases 并下载新版（`--check` 只检查） |

## 工作原理

笔记按标题切成段落块；每块分词（空格分隔的语言按词，中日文按单字+双字），用 TF-IDF 加权，与查询做余弦相似度排序。`ask` 再从最相关的块里挑出关键词重合度最高的句子，并标注每句的确切文件与行号。索引每次运行都在内存中重建——对个人记忆库只需几毫秒，也永远不会过期。

## 记忆库格式

记忆库就是一个文件夹：`.memory-vault.json`（设置）加 `notes/*.md`。用任何 Markdown 编辑器改文件都行，memory-vault 直接按现状读取。

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## 隐私与限制

全部在本机运行，没有遥测；唯一联网代码是向本项目 GitHub Releases 检查软件更新（笔记永不上传）。答案是抽取式的而非生成的——笔记里没有答案时它会直说，不会瞎猜。语义/向量检索与 PDF 导入不在本 MVP 范围内。

## 开发

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT —— 见 [LICENSE](LICENSE)。

## 版权与许可证

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)。MIT 许可证（见 `LICENSE`）；使用与分发
必须保留版权声明与水印（`MUSE-WM-7c7262d2-9e0fa62d`），名称/图标不随 MIT 授权。详见
`NOTICE.md`；防篡改校验：`python pack_entry.py --verify-integrity`。
