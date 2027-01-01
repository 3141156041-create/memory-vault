# Second cerveau local

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

> Un second cerveau local : importez vos notes, cherchez-y et posez des questions — réponses tirées de vos propres mots, avec sources. Sans réseau, sans compte, sans dépendances.

## Fonctionnalités

- **Import en un clic** — fichiers `.txt` / `.md` ou dossiers entiers (récursif), déduplication SHA-256 pour réimporter sans risque ; UTF-8 et GB18030 gérés.
- **Recherche locale plein texte** — TF-IDF par paragraphes avec bonus d'expression exacte ; chinois/japonais indexés en unigrammes + bigrammes, sans segmenteur.
- **Questions avec sources** — Q&R extractive : les phrases de réponse sont citées mot pour mot de vos notes, chacune avec `fichier:ligne`. Aucun souvenir inventé.
- **Coffre Markdown pur** — les notes restent des fichiers `.md` lisibles avec frontmatter (titre, étiquettes, source). Pas de base de données, pas d'enfermement.
- **10 langues** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` bascule toute la CLI ; le coffre retient votre choix.
- **Zéro dépendance** — bibliothèque standard Python 3.10+ uniquement. Rien ne quitte votre machine.

## Démarrage rapide

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang fr init
python3 -m memory_vault --lang fr import examples/notes
python3 -m memory_vault --lang fr search "coffee water temperature"
python3 -m memory_vault --lang fr ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang fr stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## Commandes

| Command | |
|---|---|
| `memory-vault init` | Créer un coffre |
| `memory-vault import <path...>` | Importer fichiers/dossiers |
| `memory-vault add <title> [content]` | Ajouter une note depuis du texte (ou stdin) |
| `memory-vault list` | Lister les notes (`--tag`, `--json`) |
| `memory-vault show <id>` | Afficher une note |
| `memory-vault remove <id>` | Supprimer une note |
| `memory-vault search <query...>` | Recherche TF-IDF (`-k`, `--json`) |
| `memory-vault ask <question...>` | Poser une question, réponse sourcée (`-k`, `--json`) |
| `memory-vault stats` | Statistiques notes/caractères/étiquettes |

## Fonctionnement

Les notes sont découpées en fragments par paragraphe en tenant compte des titres. Chaque fragment est tokenisé (mots pour les langues à espaces ; unigrammes + bigrammes pour le chinois/japonais), pondéré en TF-IDF et classé par similarité cosinus avec votre requête. `ask` choisit ensuite les phrases au plus fort recouvrement de termes dans les meilleurs fragments et cite le fichier et la ligne exacts. L'index est reconstruit en mémoire à chaque exécution : quelques millisecondes pour un coffre personnel, jamais périmé.

## Format du coffre

Un coffre n'est qu'un dossier : `.memory-vault.json` (réglages) et `notes/*.md`. Modifiez les fichiers dans n'importe quel éditeur Markdown ; memory-vault les lit tels quels.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## Confidentialité et limites

Tout tourne en local ; aucune télémétrie, aucun code réseau. Les réponses sont extractives, pas générées : si vos notes ne contiennent pas la réponse, il le dit au lieu de deviner. Recherche sémantique et import PDF sont hors périmètre de ce MVP.

## Développement

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — voir [LICENSE](LICENSE).
