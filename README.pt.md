# Segundo cérebro local

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md) · [العربية](README.ar.md)

> Um segundo cérebro local: importe suas notas, pesquise nelas e faça perguntas — respostas extraídas das suas próprias palavras, com citações. Sem rede, sem conta, sem dependências.

## Recursos

- **Importação em um clique** — arquivos `.txt` / `.md` ou pastas inteiras (recursivo), com deduplicação SHA-256 para reimportar com segurança; UTF-8 e GB18030 tratados.
- **Pesquisa local de texto completo** — TF-IDF por parágrafos com impulso de frase exata; chinês/japonês indexado em unigramas + bigramas, sem segmentador.
- **Pergunte com citações** — Q&A extrativo: as frases da resposta são citadas literalmente das suas notas, cada uma como `arquivo:linha`. Nunca inventa uma memória que você não escreveu.
- **Cofre Markdown puro** — as notas continuam arquivos `.md` legíveis com frontmatter (título, etiquetas, fonte). Sem banco de dados, sem aprisionamento.
- **10 idiomas** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` muda toda a CLI; o cofre lembra a sua escolha.
- **Zero dependências** — apenas a biblioteca padrão do Python 3.10+. Nada sai da sua máquina.

## Início rápido

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang pt init
python3 -m memory_vault --lang pt import examples/notes
python3 -m memory_vault --lang pt search "coffee water temperature"
python3 -m memory_vault --lang pt ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang pt stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## Comandos

| Command | |
|---|---|
| `memory-vault init` | Criar um cofre |
| `memory-vault import <path...>` | Importar arquivos/pastas |
| `memory-vault add <title> [content]` | Adicionar nota a partir de texto (ou stdin) |
| `memory-vault list` | Listar notas (`--tag`, `--json`) |
| `memory-vault show <id>` | Mostrar uma nota |
| `memory-vault remove <id>` | Excluir uma nota |
| `memory-vault search <query...>` | Pesquisa TF-IDF (`-k`, `--json`) |
| `memory-vault ask <question...>` | Perguntar, resposta com citações (`-k`, `--json`) |
| `memory-vault stats` | Estatísticas de notas/caracteres/etiquetas |

## Como funciona

As notas são divididas em trechos por parágrafo respeitando os títulos. Cada trecho é tokenizado (palavras nos idiomas com espaços; unigramas + bigramas em chinês/japonês), ponderado com TF-IDF e ordenado por similaridade de cosseno com a sua consulta. O `ask` escolhe então as frases com maior sobreposição de termos dos melhores trechos e cita o arquivo e a linha exatos. O índice é reconstruído na memória a cada execução — milissegundos para um cofre pessoal, e nunca fica desatualizado.

## Formato do cofre

Um cofre é só uma pasta: `.memory-vault.json` (configurações) e `notes/*.md`. Edite os arquivos em qualquer editor Markdown; o memory-vault os lê como estão.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## Privacidade e limites

Tudo roda localmente; sem telemetria e sem código de rede. As respostas são extrativas, não geradas — se as suas notas não contêm a resposta, ele diz isso em vez de adivinhar. Pesquisa semântica e importação de PDF estão fora deste MVP.

## Desenvolvimento

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — veja [LICENSE](LICENSE).
