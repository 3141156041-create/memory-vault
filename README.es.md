# Segundo cerebro local

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

> Un segundo cerebro local: importa tus notas, búscalas y haz preguntas; las respuestas salen de tus propias palabras, con citas. Sin red, sin cuenta, sin dependencias.

## Funciones

- **Importación en un clic**: archivos `.txt` / `.md` o carpetas enteras (recursivo), con deduplicación SHA-256 para reimportar sin riesgo; admite UTF-8 y GB18030.
- **Búsqueda local de texto completo**: TF-IDF por párrafos con impulso a la frase exacta; el chino/japonés se indexa en unigramas + bigramas, sin segmentador.
- **Pregunta con citas**: Q&A extractivo; las frases de la respuesta se citan literalmente de tus notas como `archivo:línea`. Nunca inventa un recuerdo que no escribiste.
- **Bóveda Markdown pura**: las notas siguen siendo archivos `.md` legibles con frontmatter (título, etiquetas, fuente). Sin base de datos ni encierro.
- **10 idiomas**: `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` cambia toda la CLI; la bóveda recuerda tu elección.
- **Cero dependencias**: solo la biblioteca estándar de Python 3.10+. Nada sale de tu máquina.

## Inicio rápido

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang es init
python3 -m memory_vault --lang es import examples/notes
python3 -m memory_vault --lang es search "coffee water temperature"
python3 -m memory_vault --lang es ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang es stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## Comandos

| Command | |
|---|---|
| `memory-vault init` | Crear una bóveda |
| `memory-vault import <path...>` | Importar archivos/carpetas |
| `memory-vault add <title> [content]` | Añadir una nota desde texto (o stdin) |
| `memory-vault list` | Listar notas (`--tag`, `--json`) |
| `memory-vault show <id>` | Mostrar una nota |
| `memory-vault remove <id>` | Eliminar una nota |
| `memory-vault search <query...>` | Búsqueda TF-IDF (`-k`, `--json`) |
| `memory-vault ask <question...>` | Preguntar, respuesta con citas (`-k`, `--json`) |
| `memory-vault stats` | Estadísticas de notas/caracteres/etiquetas |

## Cómo funciona

Las notas se dividen en fragmentos por párrafo respetando los encabezados. Cada fragmento se tokeniza (palabras en idiomas con espacios; unigramas + bigramas en chino/japonés), se pondera con TF-IDF y se ordena por similitud coseno con tu consulta. `ask` elige luego las frases con mayor solapamiento de términos de los mejores fragmentos y cita el archivo y la línea exactos. El índice se reconstruye en memoria en cada ejecución: milisegundos para una bóveda personal, y nunca queda obsoleto.

## Formato de la bóveda

Una bóveda es solo una carpeta: `.memory-vault.json` (ajustes) y `notes/*.md`. Edita los archivos en cualquier editor Markdown; memory-vault los lee tal cual.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## Privacidad y límites

Todo se ejecuta en local; no hay telemetría ni código de red. Las respuestas son extractivas, no generadas: si tus notas no contienen la respuesta, lo dice en lugar de adivinar. La búsqueda semántica y la importación de PDF quedan fuera de este MVP.

## Desarrollo

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — ver [LICENSE](LICENSE).
