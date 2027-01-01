# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Internationalisation for memory-vault.

Ten languages, zero dependencies. Every language must define exactly the
same keys; ``tests/test_i18n.py`` enforces parity so a missing translation
can never silently fall back in the CLI.
"""

from __future__ import annotations

LANGS = ("zh", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar")

LANG_NAMES = {
    "zh": "中文", "en": "English", "ja": "日本語", "ko": "한국어",
    "es": "Español", "fr": "Français", "de": "Deutsch",
    "pt": "Português", "ru": "Русский", "ar": "العربية",
}

_ALIASES = {
    "zh-cn": "zh", "zh-tw": "zh", "zh-hans": "zh", "cn": "zh", "中文": "zh",
    "en-us": "en", "en-gb": "en", "english": "en",
    "ja-jp": "ja", "jp": "ja", "日本語": "ja",
    "ko-kr": "ko", "kr": "ko", "한국어": "ko",
    "es-es": "es", "es-mx": "es", "fr-fr": "fr", "de-de": "de",
    "pt-br": "pt", "pt-pt": "pt", "ru-ru": "ru", "ar-eg": "ar", "ar-sa": "ar",
}


def normalize_lang(value: str | None) -> str:
    """Map ``zh-CN`` / ``pt_BR`` / ``中文`` style input to a supported code."""
    if not value:
        return "en"
    key = str(value).strip().lower().replace("_", "-")
    if key in LANGS:
        return key
    if key in _ALIASES:
        return _ALIASES[key]
    base = key.split("-")[0]
    return base if base in LANGS else "en"


# fmt: off
MESSAGES: dict[str, dict[str, str]] = {
"en": {
    "app_desc": "memory-vault - a local second brain: import notes, search and ask with citations. No network, no dependencies.",
    "help_init": "create a new memory vault", "help_import": "import .txt/.md files or folders",
    "help_add": "add a note from text", "help_list": "list notes in the vault",
    "help_show": "show one note", "help_remove": "delete one note",
    "help_search": "full-text search (TF-IDF)", "help_ask": "ask a question, answered from your notes with citations",
    "help_stats": "show vault statistics",
    "initialized": "Vault created at {path}", "already_initialized": "Vault already exists at {path}",
    "vault_not_found": "No vault at {path}. Run 'init' first.",
    "imported": "imported", "skipped_duplicate": "skipped (duplicate)",
    "import_summary": "Imported {imported}, skipped {skipped}, errors {errors}.",
    "note_added": "Note added: {title} ({id})", "removed": "Removed: {id}",
    "notes_header": "{count} note(s) in {path}", "no_notes": "The vault is empty. Import or add a note first.",
    "note_not_found": "Note not found: {id}", "file_not_found": "File not found: {path}",
    "unsupported": "Unsupported file type (only .txt/.md): {path}",
    "search_results": "{count} result(s) for: {query}", "no_results": "No results for: {query}",
    "answer_header": "Answer (extracted from your notes):", "sources_header": "Sources:",
    "no_answer": "Nothing in your vault answers that yet. Import more notes or rephrase.",
    "stats_notes": "Notes", "stats_chars": "Characters", "stats_tags": "Tags",
    "score": "score", "source": "source", "title": "Title", "tags": "Tags",
    "help_update": "check for a newer release and download it",
    "update_available": "New version {latest} available (you have {current}). Downloading…",
    "up_to_date": "Already up to date ({current}).",
    "update_failed": "Update check failed (offline?): {error}",
    "update_downloaded": "Downloaded to {path} — run it to replace this version.",
    "update_no_asset": "No download for this system; see {url}",
},
"zh": {
    "app_desc": "memory-vault —— 本地第二大脑：导入笔记、全文检索、带出处问答。不联网、零依赖。",
    "help_init": "创建新的记忆库", "help_import": "导入 .txt/.md 文件或文件夹",
    "help_add": "用文本新增一条笔记", "help_list": "列出记忆库中的笔记",
    "help_show": "查看一条笔记", "help_remove": "删除一条笔记",
    "help_search": "全文检索（TF-IDF）", "help_ask": "提问，答案来自你的笔记并带出处",
    "help_stats": "显示记忆库统计",
    "initialized": "记忆库已创建：{path}", "already_initialized": "记忆库已存在：{path}",
    "vault_not_found": "{path} 没有记忆库，请先运行 init。",
    "imported": "已导入", "skipped_duplicate": "已跳过（重复）",
    "import_summary": "导入 {imported} 条，跳过 {skipped} 条，失败 {errors} 条。",
    "note_added": "笔记已添加：{title}（{id}）", "removed": "已删除：{id}",
    "notes_header": "{path} 共 {count} 条笔记", "no_notes": "记忆库是空的，请先导入或添加笔记。",
    "note_not_found": "找不到笔记：{id}", "file_not_found": "找不到文件：{path}",
    "unsupported": "不支持的文件类型（仅 .txt/.md）：{path}",
    "search_results": "“{query}” 共 {count} 条结果", "no_results": "没有找到：{query}",
    "answer_header": "回答（摘自你的笔记）：", "sources_header": "出处：",
    "no_answer": "你的记忆库里还没有能回答这个的内容。可以多导入笔记，或换个问法。",
    "stats_notes": "笔记数", "stats_chars": "字符数", "stats_tags": "标签",
    "score": "相关度", "source": "出处", "title": "标题", "tags": "标签",
    "help_update": "检查新版并下载更新",
    "update_available": "有新版 {latest}（当前 {current}），正在下载…",
    "up_to_date": "已是最新版（{current}）。",
    "update_failed": "更新检查失败（可能离线）：{error}",
    "update_downloaded": "已下载到 {path}，运行它即可替换当前版本。",
    "update_no_asset": "没有适合本系统的下载包，请看 {url}",
},
"ja": {
    "app_desc": "memory-vault — ローカルの第二の脳：ノートを取り込み、出典付きで検索・質問。ネットワーク不要、依存ゼロ。",
    "help_init": "新しいメモリボールトを作成", "help_import": ".txt/.md ファイルやフォルダを取り込む",
    "help_add": "テキストからノートを追加", "help_list": "ボールト内のノート一覧",
    "help_show": "ノートを1件表示", "help_remove": "ノートを1件削除",
    "help_search": "全文検索（TF-IDF）", "help_ask": "質問する（出典付きでノートから回答）",
    "help_stats": "ボールトの統計を表示",
    "initialized": "ボールトを作成しました: {path}", "already_initialized": "ボールトは既にあります: {path}",
    "vault_not_found": "{path} にボールトがありません。先に init を実行してください。",
    "imported": "取り込み済み", "skipped_duplicate": "スキップ（重複）",
    "import_summary": "取り込み {imported} 件、スキップ {skipped} 件、エラー {errors} 件。",
    "note_added": "ノートを追加しました: {title} ({id})", "removed": "削除しました: {id}",
    "notes_header": "{path} に {count} 件のノート", "no_notes": "ボールトは空です。まずノートを取り込むか追加してください。",
    "note_not_found": "ノートが見つかりません: {id}", "file_not_found": "ファイルが見つかりません: {path}",
    "unsupported": "対応していないファイル形式です（.txt/.md のみ）: {path}",
    "search_results": "「{query}」の結果 {count} 件", "no_results": "結果がありません: {query}",
    "answer_header": "回答（あなたのノートから抽出）:", "sources_header": "出典:",
    "no_answer": "ボールト内に答えになる内容がまだありません。ノートを追加するか、言い換えてください。",
    "stats_notes": "ノート数", "stats_chars": "文字数", "stats_tags": "タグ",
    "score": "スコア", "source": "出典", "title": "タイトル", "tags": "タグ",
    "help_update": "新バージョンを確認してダウンロード",
    "update_available": "新バージョン {latest} があります（現在 {current}）。ダウンロード中…",
    "up_to_date": "最新版です（{current}）。",
    "update_failed": "更新確認に失敗しました（オフライン？）: {error}",
    "update_downloaded": "{path} にダウンロードしました。実行して置き換えてください。",
    "update_no_asset": "このシステム向けのダウンロードがありません: {url}",
},
"ko": {
    "app_desc": "memory-vault — 로컬 두 번째 뇌: 노트 가져오기, 출처와 함께 검색·질문. 네트워크 없음, 의존성 없음.",
    "help_init": "새 메모리 볼트 만들기", "help_import": ".txt/.md 파일이나 폴더 가져오기",
    "help_add": "텍스트로 노트 추가", "help_list": "볼트의 노트 목록",
    "help_show": "노트 하나 보기", "help_remove": "노트 하나 삭제",
    "help_search": "전문 검색(TF-IDF)", "help_ask": "질문하기(출처와 함께 노트에서 답변)",
    "help_stats": "볼트 통계 보기",
    "initialized": "볼트를 만들었습니다: {path}", "already_initialized": "볼트가 이미 있습니다: {path}",
    "vault_not_found": "{path}에 볼트가 없습니다. 먼저 init을 실행하세요.",
    "imported": "가져옴", "skipped_duplicate": "건너뜀(중복)",
    "import_summary": "가져오기 {imported}개, 건너뜀 {skipped}개, 오류 {errors}개.",
    "note_added": "노트를 추가했습니다: {title} ({id})", "removed": "삭제했습니다: {id}",
    "notes_header": "{path}에 노트 {count}개", "no_notes": "볼트가 비어 있습니다. 먼저 노트를 가져오거나 추가하세요.",
    "note_not_found": "노트를 찾을 수 없습니다: {id}", "file_not_found": "파일을 찾을 수 없습니다: {path}",
    "unsupported": "지원하지 않는 파일 형식입니다(.txt/.md만 가능): {path}",
    "search_results": "'{query}' 결과 {count}개", "no_results": "결과가 없습니다: {query}",
    "answer_header": "답변(노트에서 추출):", "sources_header": "출처:",
    "no_answer": "볼트 안에 아직 답이 없습니다. 노트를 더 가져오거나 다르게 질문해 보세요.",
    "stats_notes": "노트 수", "stats_chars": "문자 수", "stats_tags": "태그",
    "score": "점수", "source": "출처", "title": "제목", "tags": "태그",
    "help_update": "새 버전 확인 후 다운로드",
    "update_available": "새 버전 {latest}가 있습니다(현재 {current}). 다운로드 중…",
    "up_to_date": "최신 버전입니다({current}).",
    "update_failed": "업데이트 확인 실패(오프라인?): {error}",
    "update_downloaded": "{path}에 다운로드했습니다. 실행해 교체하세요.",
    "update_no_asset": "이 시스템용 다운로드가 없습니다: {url}",
},
"es": {
    "app_desc": "memory-vault: un segundo cerebro local. Importa notas, busca y pregunta con citas. Sin red ni dependencias.",
    "help_init": "crear una nueva bóveda de memoria", "help_import": "importar archivos .txt/.md o carpetas",
    "help_add": "añadir una nota desde texto", "help_list": "listar las notas de la bóveda",
    "help_show": "mostrar una nota", "help_remove": "eliminar una nota",
    "help_search": "búsqueda de texto completo (TF-IDF)", "help_ask": "preguntar; responde desde tus notas con citas",
    "help_stats": "mostrar estadísticas de la bóveda",
    "initialized": "Bóveda creada en {path}", "already_initialized": "La bóveda ya existe en {path}",
    "vault_not_found": "No hay bóveda en {path}. Ejecuta primero 'init'.",
    "imported": "importado", "skipped_duplicate": "omitido (duplicado)",
    "import_summary": "Importados {imported}, omitidos {skipped}, errores {errors}.",
    "note_added": "Nota añadida: {title} ({id})", "removed": "Eliminado: {id}",
    "notes_header": "{count} nota(s) en {path}", "no_notes": "La bóveda está vacía. Importa o añade una nota primero.",
    "note_not_found": "Nota no encontrada: {id}", "file_not_found": "Archivo no encontrado: {path}",
    "unsupported": "Tipo de archivo no admitido (solo .txt/.md): {path}",
    "search_results": "{count} resultado(s) para: {query}", "no_results": "Sin resultados para: {query}",
    "answer_header": "Respuesta (extraída de tus notas):", "sources_header": "Fuentes:",
    "no_answer": "Nada en tu bóveda responde eso todavía. Importa más notas o reformula.",
    "stats_notes": "Notas", "stats_chars": "Caracteres", "stats_tags": "Etiquetas",
    "score": "puntuación", "source": "fuente", "title": "Título", "tags": "Etiquetas",
    "help_update": "buscar una versión nueva y descargarla",
    "update_available": "Nueva versión {latest} disponible (tienes {current}). Descargando…",
    "up_to_date": "Ya está actualizado ({current}).",
    "update_failed": "Falló la comprobación (¿sin conexión?): {error}",
    "update_downloaded": "Descargado en {path}: ejecútalo para reemplazar esta versión.",
    "update_no_asset": "Sin descarga para este sistema; mira {url}",
},
"fr": {
    "app_desc": "memory-vault — un second cerveau local : importez des notes, cherchez et posez des questions avec sources. Sans réseau ni dépendances.",
    "help_init": "créer un nouveau coffre de mémoire", "help_import": "importer des fichiers .txt/.md ou des dossiers",
    "help_add": "ajouter une note depuis du texte", "help_list": "lister les notes du coffre",
    "help_show": "afficher une note", "help_remove": "supprimer une note",
    "help_search": "recherche plein texte (TF-IDF)", "help_ask": "poser une question, réponse tirée de vos notes avec sources",
    "help_stats": "afficher les statistiques du coffre",
    "initialized": "Coffre créé dans {path}", "already_initialized": "Le coffre existe déjà dans {path}",
    "vault_not_found": "Aucun coffre dans {path}. Lancez d'abord 'init'.",
    "imported": "importé", "skipped_duplicate": "ignoré (doublon)",
    "import_summary": "Importés : {imported}, ignorés : {skipped}, erreurs : {errors}.",
    "note_added": "Note ajoutée : {title} ({id})", "removed": "Supprimé : {id}",
    "notes_header": "{count} note(s) dans {path}", "no_notes": "Le coffre est vide. Importez ou ajoutez d'abord une note.",
    "note_not_found": "Note introuvable : {id}", "file_not_found": "Fichier introuvable : {path}",
    "unsupported": "Type de fichier non pris en charge (.txt/.md uniquement) : {path}",
    "search_results": "{count} résultat(s) pour : {query}", "no_results": "Aucun résultat pour : {query}",
    "answer_header": "Réponse (extraite de vos notes) :", "sources_header": "Sources :",
    "no_answer": "Rien dans votre coffre ne répond encore à cela. Importez plus de notes ou reformulez.",
    "stats_notes": "Notes", "stats_chars": "Caractères", "stats_tags": "Étiquettes",
    "score": "score", "source": "source", "title": "Titre", "tags": "Étiquettes",
    "help_update": "rechercher une nouvelle version et la télécharger",
    "update_available": "Nouvelle version {latest} disponible (vous avez {current}). Téléchargement…",
    "up_to_date": "Déjà à jour ({current}).",
    "update_failed": "Échec de la vérification (hors ligne ?) : {error}",
    "update_downloaded": "Téléchargé dans {path} — lancez-le pour remplacer cette version.",
    "update_no_asset": "Aucun téléchargement pour ce système ; voir {url}",
},
"de": {
    "app_desc": "memory-vault – ein lokales zweites Gehirn: Notizen importieren, mit Quellenangaben suchen und fragen. Kein Netzwerk, keine Abhängigkeiten.",
    "help_init": "einen neuen Memory-Vault erstellen", "help_import": ".txt/.md-Dateien oder Ordner importieren",
    "help_add": "eine Notiz aus Text hinzufügen", "help_list": "Notizen im Vault auflisten",
    "help_show": "eine Notiz anzeigen", "help_remove": "eine Notiz löschen",
    "help_search": "Volltextsuche (TF-IDF)", "help_ask": "eine Frage stellen, Antwort aus deinen Notizen mit Quellen",
    "help_stats": "Vault-Statistiken anzeigen",
    "initialized": "Vault erstellt unter {path}", "already_initialized": "Vault existiert bereits unter {path}",
    "vault_not_found": "Kein Vault unter {path}. Führe zuerst 'init' aus.",
    "imported": "importiert", "skipped_duplicate": "übersprungen (Duplikat)",
    "import_summary": "Importiert {imported}, übersprungen {skipped}, Fehler {errors}.",
    "note_added": "Notiz hinzugefügt: {title} ({id})", "removed": "Gelöscht: {id}",
    "notes_header": "{count} Notiz(en) in {path}", "no_notes": "Der Vault ist leer. Importiere oder füge zuerst eine Notiz hinzu.",
    "note_not_found": "Notiz nicht gefunden: {id}", "file_not_found": "Datei nicht gefunden: {path}",
    "unsupported": "Nicht unterstützter Dateityp (nur .txt/.md): {path}",
    "search_results": "{count} Ergebnis(se) für: {query}", "no_results": "Keine Ergebnisse für: {query}",
    "answer_header": "Antwort (aus deinen Notizen extrahiert):", "sources_header": "Quellen:",
    "no_answer": "In deinem Vault steht dazu noch nichts. Importiere mehr Notizen oder formuliere um.",
    "stats_notes": "Notizen", "stats_chars": "Zeichen", "stats_tags": "Tags",
    "score": "Score", "source": "Quelle", "title": "Titel", "tags": "Tags",
    "help_update": "nach neuer Version suchen und herunterladen",
    "update_available": "Neue Version {latest} verfügbar (du hast {current}). Lädt herunter…",
    "up_to_date": "Bereits aktuell ({current}).",
    "update_failed": "Update-Prüfung fehlgeschlagen (offline?): {error}",
    "update_downloaded": "Heruntergeladen nach {path} — ausführen, um diese Version zu ersetzen.",
    "update_no_asset": "Kein Download für dieses System; siehe {url}",
},
"pt": {
    "app_desc": "memory-vault — um segundo cérebro local: importe notas, pesquise e pergunte com citações. Sem rede e sem dependências.",
    "help_init": "criar um novo cofre de memória", "help_import": "importar arquivos .txt/.md ou pastas",
    "help_add": "adicionar uma nota a partir de texto", "help_list": "listar as notas do cofre",
    "help_show": "mostrar uma nota", "help_remove": "excluir uma nota",
    "help_search": "pesquisa de texto completo (TF-IDF)", "help_ask": "perguntar; responde a partir das suas notas com citações",
    "help_stats": "mostrar estatísticas do cofre",
    "initialized": "Cofre criado em {path}", "already_initialized": "O cofre já existe em {path}",
    "vault_not_found": "Não há cofre em {path}. Execute 'init' primeiro.",
    "imported": "importado", "skipped_duplicate": "ignorado (duplicado)",
    "import_summary": "Importados {imported}, ignorados {skipped}, erros {errors}.",
    "note_added": "Nota adicionada: {title} ({id})", "removed": "Excluído: {id}",
    "notes_header": "{count} nota(s) em {path}", "no_notes": "O cofre está vazio. Importe ou adicione uma nota primeiro.",
    "note_not_found": "Nota não encontrada: {id}", "file_not_found": "Arquivo não encontrado: {path}",
    "unsupported": "Tipo de arquivo não suportado (apenas .txt/.md): {path}",
    "search_results": "{count} resultado(s) para: {query}", "no_results": "Sem resultados para: {query}",
    "answer_header": "Resposta (extraída das suas notas):", "sources_header": "Fontes:",
    "no_answer": "Nada no seu cofre responde a isso ainda. Importe mais notas ou reformule.",
    "stats_notes": "Notas", "stats_chars": "Caracteres", "stats_tags": "Etiquetas",
    "score": "pontuação", "source": "fonte", "title": "Título", "tags": "Etiquetas",
    "help_update": "verificar nova versão e baixar",
    "update_available": "Nova versão {latest} disponível (você tem {current}). Baixando…",
    "up_to_date": "Já está atualizado ({current}).",
    "update_failed": "Falha na verificação (offline?): {error}",
    "update_downloaded": "Baixado em {path} — execute para substituir esta versão.",
    "update_no_asset": "Sem download para este sistema; veja {url}",
},
"ru": {
    "app_desc": "memory-vault — локальный второй мозг: импорт заметок, поиск и вопросы с источниками. Без сети и зависимостей.",
    "help_init": "создать новое хранилище памяти", "help_import": "импортировать файлы .txt/.md или папки",
    "help_add": "добавить заметку из текста", "help_list": "список заметок в хранилище",
    "help_show": "показать одну заметку", "help_remove": "удалить одну заметку",
    "help_search": "полнотекстовый поиск (TF-IDF)", "help_ask": "задать вопрос, ответ из ваших заметок с источниками",
    "help_stats": "показать статистику хранилища",
    "initialized": "Хранилище создано: {path}", "already_initialized": "Хранилище уже существует: {path}",
    "vault_not_found": "В {path} нет хранилища. Сначала выполните 'init'.",
    "imported": "импортировано", "skipped_duplicate": "пропущено (дубль)",
    "import_summary": "Импортировано {imported}, пропущено {skipped}, ошибок {errors}.",
    "note_added": "Заметка добавлена: {title} ({id})", "removed": "Удалено: {id}",
    "notes_header": "Заметок в {path}: {count}", "no_notes": "Хранилище пусто. Сначала импортируйте или добавьте заметку.",
    "note_not_found": "Заметка не найдена: {id}", "file_not_found": "Файл не найден: {path}",
    "unsupported": "Неподдерживаемый тип файла (только .txt/.md): {path}",
    "search_results": "Результатов по запросу «{query}»: {count}", "no_results": "Нет результатов по запросу: {query}",
    "answer_header": "Ответ (из ваших заметок):", "sources_header": "Источники:",
    "no_answer": "В хранилище пока нет ответа. Импортируйте больше заметок или переформулируйте.",
    "stats_notes": "Заметок", "stats_chars": "Символов", "stats_tags": "Теги",
    "score": "оценка", "source": "источник", "title": "Заголовок", "tags": "Теги",
    "help_update": "проверить новую версию и скачать её",
    "update_available": "Доступна новая версия {latest} (у вас {current}). Скачивание…",
    "up_to_date": "Уже последняя версия ({current}).",
    "update_failed": "Проверка обновлений не удалась (нет сети?): {error}",
    "update_downloaded": "Скачано в {path} — запустите, чтобы заменить эту версию.",
    "update_no_asset": "Нет загрузки для этой системы; см. {url}",
},
"ar": {
    "app_desc": "memory-vault — دماغ ثانٍ محلي: استورد الملاحظات وابحث واسأل مع ذكر المصادر. بلا شبكة وبلا تبعيات.",
    "help_init": "إنشاء خزنة ذاكرة جديدة", "help_import": "استيراد ملفات .txt/.md أو مجلدات",
    "help_add": "إضافة ملاحظة من نص", "help_list": "عرض ملاحظات الخزنة",
    "help_show": "عرض ملاحظة واحدة", "help_remove": "حذف ملاحظة واحدة",
    "help_search": "بحث في النص الكامل (TF-IDF)", "help_ask": "اطرح سؤالًا، والإجابة من ملاحظاتك مع المصادر",
    "help_stats": "عرض إحصاءات الخزنة",
    "initialized": "تم إنشاء الخزنة في {path}", "already_initialized": "الخزنة موجودة بالفعل في {path}",
    "vault_not_found": "لا توجد خزنة في {path}. شغّل 'init' أولًا.",
    "imported": "تم الاستيراد", "skipped_duplicate": "تم التخطي (مكرر)",
    "import_summary": "تم استيراد {imported}، وتخطي {skipped}، والأخطاء {errors}.",
    "note_added": "تمت إضافة الملاحظة: {title} ({id})", "removed": "تم الحذف: {id}",
    "notes_header": "{count} ملاحظة في {path}", "no_notes": "الخزنة فارغة. استورد ملاحظة أو أضفها أولًا.",
    "note_not_found": "الملاحظة غير موجودة: {id}", "file_not_found": "الملف غير موجود: {path}",
    "unsupported": "نوع ملف غير مدعوم (.txt/.md فقط): {path}",
    "search_results": "{count} نتيجة عن: {query}", "no_results": "لا نتائج عن: {query}",
    "answer_header": "الإجابة (مستخرجة من ملاحظاتك):", "sources_header": "المصادر:",
    "no_answer": "لا يوجد في خزنتك ما يجيب عن هذا بعد. استورد ملاحظات أكثر أو أعد الصياغة.",
    "stats_notes": "الملاحظات", "stats_chars": "الأحرف", "stats_tags": "الوسوم",
    "score": "الدرجة", "source": "المصدر", "title": "العنوان", "tags": "الوسوم",
    "help_update": "التحقق من إصدار جديد وتنزيله",
    "update_available": "يتوفر إصدار جديد {latest} (لديك {current}). جارٍ التنزيل…",
    "up_to_date": "أنت على أحدث إصدار ({current}).",
    "update_failed": "فشل التحقق من التحديث (غير متصل؟): {error}",
    "update_downloaded": "تم التنزيل إلى {path} — شغّله لاستبدال هذا الإصدار.",
    "update_no_asset": "لا تنزيل لهذا النظام؛ انظر {url}",
},
}
# fmt: on


def t(lang: str, key: str, **kwargs: object) -> str:
    """Translate ``key`` for ``lang``, formatting any ``{placeholders}``."""
    table = MESSAGES.get(normalize_lang(lang), MESSAGES["en"])
    text = table.get(key) or MESSAGES["en"].get(key, key)
    return text.format(**kwargs) if kwargs else text

# 应用名随语言切换：与 LANGS 同序。
APP_NAMES = (
    "本地第二大脑",
    "Local Second Brain",
    "ローカル第二の脳",
    "로컬 두 번째 뇌",
    "Segundo cerebro local",
    "Second cerveau local",
    "Lokales Zweitgehirn",
    "Segundo cérebro local",
    "Локальный второй мозг",
    "العقل الثاني المحلي",
)


def app_name(lang=None):
    """按语言返回应用名；未知/空语言回退中文名，不抛错。"""
    if lang:
        key = str(lang).strip().lower().replace("_", "-")
        for index, code in enumerate(LANGS):
            if key == code.lower():
                return APP_NAMES[index]
        base = key.split("-")[0]
        if base == "zh":
            return APP_NAMES[0]
        for index, code in enumerate(LANGS):
            if base == code.lower().split("-")[0]:
                return APP_NAMES[index]
    return APP_NAMES[0]
