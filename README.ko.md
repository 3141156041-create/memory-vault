# memory-vault

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

> 로컬 두 번째 뇌: 노트를 가져오고, 검색하고, 질문하세요. 답은 당신 자신의 글에서 출처와 함께 추출됩니다. 네트워크 없음, 계정 없음, 의존성 없음.

## 기능

- **원클릭 가져오기** — `.txt` / `.md` 파일이나 폴더 전체(재귀). SHA-256 중복 제거로 다시 가져와도 안전하며 UTF-8과 GB18030을 처리합니다.
- **로컬 전문 검색** — 문단 단위 TF-IDF와 정확한 구절 가중치. 중국어/일본어는 유니그램+바이그램으로 색인해 단어 분리기가 필요 없습니다.
- **출처 있는 질문** — 추출형 Q&A: 답 문장은 노트에서 그대로 인용되고 각각 `파일:줄` 출처가 붙습니다. 쓰지 않은 기억을 지어내지 않습니다.
- **순수 Markdown 볼트** — 노트는 frontmatter(제목, 태그, 출처)가 있는 `.md` 파일 그대로입니다. 데이터베이스도, 종속도 없습니다.
- **10개 언어** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar`로 CLI 전체를 전환하고, 볼트가 선택을 기억합니다.
- **의존성 없음** — Python 3.10+ 표준 라이브러리만 사용합니다. 어떤 데이터도 컴퓨터를 떠나지 않습니다.

## 빠른 시작

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang ko init
python3 -m memory_vault --lang ko import examples/notes
python3 -m memory_vault --lang ko search "coffee water temperature"
python3 -m memory_vault --lang ko ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang ko stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## 명령어

| Command | |
|---|---|
| `memory-vault init` | 볼트 만들기 |
| `memory-vault import <path...>` | 파일/폴더 가져오기 |
| `memory-vault add <title> [content]` | 텍스트로 노트 추가(stdin 가능) |
| `memory-vault list` | 노트 목록(`--tag`, `--json`) |
| `memory-vault show <id>` | 노트 하나 보기 |
| `memory-vault remove <id>` | 노트 하나 삭제 |
| `memory-vault search <query...>` | TF-IDF 전문 검색(`-k`, `--json`) |
| `memory-vault ask <question...>` | 질문하기, 출처 있는 답변(`-k`, `--json`) |
| `memory-vault stats` | 노트/문자/태그 통계 |

## 작동 방식

노트는 제목을 고려한 문단 청크로 나뉩니다. 각 청크를 토큰화(공백 언어는 단어, 중국어/일본어는 유니그램+바이그램)하고 TF-IDF 가중치를 적용해 질의와의 코사인 유사도로 순위를 매깁니다. `ask`는 상위 청크에서 단어 겹침이 가장 큰 문장을 골라 정확한 파일과 줄을 인용합니다. 색인은 실행할 때마다 메모리에서 다시 만들어지므로 개인 볼트에서는 수 밀리초면 충분하고 오래될 일이 없습니다.

## 볼트 형식

볼트는 그냥 폴더입니다: `.memory-vault.json`(설정)과 `notes/*.md`. 어떤 Markdown 편집기로든 파일을 수정하면 memory-vault가 그대로 읽습니다.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## 개인정보와 한계

모든 것이 로컬에서 실행되며 텔레메트리도 네트워크 코드도 없습니다. 답은 생성이 아닌 추출입니다. 노트에 답이 없으면 추측하지 않고 그렇다고 말합니다. 의미/임베딩 검색과 PDF 가져오기는 이 MVP 범위 밖입니다.

## 개발

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — [LICENSE](LICENSE) 참조.
