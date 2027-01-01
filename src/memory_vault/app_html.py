# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Clean minimal window page for the local memory vault.

White, quiet, lots of whitespace: light sidebar, hairline separators,
rounded app icon and pill buttons. Same visual language as our other apps.
``__UI_JSON__`` / ``__ICON_SVG__`` are replaced at render time.
"""

# key order matters only for readability; every language has every key.
_KEYS = [
    "title", "sub", "nav_notes", "nav_search", "nav_ask",
    "detecting", "redetect", "vault_head", "vault_found", "vault_missing",
    "stat_notes", "stat_chars", "stat_tags", "init_title", "init_body",
    "init_btn", "import_title", "import_files", "import_folder",
    "import_path_ph", "import_path_btn", "add_title", "note_title_ph",
    "note_body_ph", "tags_ph", "add_btn", "notes_head", "notes_empty",
    "search_ph", "search_btn", "ask_ph", "ask_btn", "no_results",
    "no_answer", "answer_head", "sources_head", "source", "score",
    "back", "remove", "confirm_remove", "cancel", "confirm",
    "check_update", "up_to_date", "new_version", "download_update",
    "updating", "version_label", "privacy", "lang", "import_done",
    "added_done", "removed_done", "init_done", "failed", "chars_unit",
]
_ROWS = {
    "zh-CN": ["本地第二大脑", "本地第二大脑 · 导入笔记 · 搜索 · 带出处问答",
              "笔记", "搜索", "问答", "正在自动检测本机记忆库…", "重新检测",
              "这台电脑的记忆库", "已检测到记忆库", "还没检测到记忆库",
              "笔记", "字符", "标签", "一键初始化记忆库",
              "会在 {path} 创建一个本地文件夹，笔记都是普通 Markdown 文件，随时能带走。",
              "一键初始化", "一键导入", "导入 txt/md 文件", "导入整个文件夹",
              "或粘贴本机文件/文件夹路径…", "按路径导入", "新增笔记",
              "标题（可空）", "写点什么…", "标签，逗号分隔（可空）", "添加笔记",
              "全部笔记", "还没有笔记，导入或新增一条吧",
              "搜索你的笔记…", "搜索", "问你的笔记一个问题…", "提问",
              "没有找到相关内容", "你的笔记里还没有能回答这个的内容，换个问法或多导入一些",
              "回答（摘自你的笔记）", "出处", "出处", "相关度", "返回",
              "删除", "删除这条笔记？删除后不可恢复。", "取消", "确认",
              "检查软件更新", "已是最新版", "有新版", "下载新版", "正在更新…",
              "版本", "全部在本机运行，不上传任何数据", "语言",
              "导入完成：新增 {imported}，跳过重复 {skipped}，失败 {errors}",
              "笔记已添加", "笔记已删除", "记忆库已就绪", "操作失败，请重试", "字"],
    "en": ["Local Second Brain", "Local second brain · import · search · cited Q&A",
           "Notes", "Search", "Ask", "Detecting your vault on this computer…",
           "Re-detect", "Vault on this computer", "Vault found", "No vault yet",
           "Notes", "Characters", "Tags", "Set up your vault in one click",
           "Creates a local folder at {path}; notes stay plain Markdown files you own.",
           "Set up now", "One-click import", "Import txt/md files",
           "Import a whole folder", "Or paste a local file/folder path…",
           "Import path", "Add a note", "Title (optional)", "Write something…",
           "Tags, comma-separated (optional)", "Add note", "All notes",
           "No notes yet — import or add one", "Search your notes…", "Search",
           "Ask your notes a question…", "Ask", "Nothing relevant found",
           "Your notes don't answer that yet — rephrase or import more",
           "Answer (from your notes)", "Sources", "Source", "Score", "Back",
           "Remove", "Remove this note? This cannot be undone.", "Cancel",
           "Confirm", "Check for updates", "Already up to date",
           "New version", "Download update", "Updating…", "Version",
           "Runs fully on this computer; nothing is uploaded", "Language",
           "Import done: {imported} added, {skipped} duplicates skipped, {errors} failed",
           "Note added", "Note removed", "Vault is ready",
           "Something failed — please retry", "chars"],
    "ja": ["ローカル第二の脳", "ローカルの第二の脳 · 取り込み · 検索 · 出典付き質問",
           "ノート", "検索", "質問", "このPCのボールトを検出中…", "再検出",
           "このPCのボールト", "ボールトを検出しました", "ボールトはまだありません",
           "ノート", "文字", "タグ", "ワンクリックでボールトを作成",
           "{path} にローカルフォルダを作成します。ノートは通常のMarkdownファイルです。",
           "今すぐ作成", "ワンクリック取り込み", "txt/mdファイルを取り込む",
           "フォルダごと取り込む", "またはローカルのパスを貼り付け…",
           "パスから取り込む", "ノートを追加", "タイトル（任意）", "何か書く…",
           "タグ、カンマ区切り（任意）", "ノートを追加", "すべてのノート",
           "まだノートがありません — 取り込むか追加してください",
           "ノートを検索…", "検索", "ノートに質問する…", "質問",
           "関連する内容が見つかりません",
           "ノート内にまだ答えがありません — 言い換えるか追加してください",
           "回答（ノートから）", "出典", "出典", "スコア", "戻る", "削除",
           "このノートを削除しますか？元に戻せません。", "キャンセル", "確認",
           "ソフトウェア更新を確認", "最新版です", "新バージョン",
           "新版をダウンロード", "更新中…", "バージョン",
           "すべてローカル実行、アップロードなし", "言語",
           "取り込み完了：追加 {imported}、重複スキップ {skipped}、失敗 {errors}",
           "ノートを追加しました", "ノートを削除しました", "ボールトの準備完了",
           "失敗しました — 再試行してください", "文字"],
    "ko": ["로컬 두 번째 뇌", "로컬 두 번째 뇌 · 가져오기 · 검색 · 출처 있는 질문",
           "노트", "검색", "질문", "이 컴퓨터의 볼트 감지 중…", "다시 감지",
           "이 컴퓨터의 볼트", "볼트를 찾았습니다", "아직 볼트가 없습니다",
           "노트", "문자", "태그", "원클릭으로 볼트 만들기",
           "{path}에 로컬 폴더를 만듭니다. 노트는 일반 Markdown 파일로 남습니다.",
           "지금 만들기", "원클릭 가져오기", "txt/md 파일 가져오기",
           "폴더 전체 가져오기", "또는 로컬 파일/폴더 경로 붙여넣기…",
           "경로로 가져오기", "노트 추가", "제목(선택)", "무언가 쓰기…",
           "태그, 쉼표 구분(선택)", "노트 추가", "모든 노트",
           "아직 노트가 없습니다 — 가져오거나 추가하세요", "노트 검색…", "검색",
           "노트에 질문하기…", "질문", "관련 내용을 찾지 못했습니다",
           "노트 안에 아직 답이 없습니다 — 다르게 묻거나 더 가져오세요",
           "답변(노트에서)", "출처", "출처", "점수", "뒤로", "삭제",
           "이 노트를 삭제할까요? 되돌릴 수 없습니다.", "취소", "확인",
           "소프트웨어 업데이트 확인", "최신 버전입니다", "새 버전",
           "새 버전 다운로드", "업데이트 중…", "버전",
           "전부 이 PC에서 실행, 업로드 없음", "언어",
           "가져오기 완료: 추가 {imported}, 중복 건너뜀 {skipped}, 실패 {errors}",
           "노트 추가됨", "노트 삭제됨", "볼트 준비 완료",
           "실패했습니다 — 다시 시도하세요", "자"],
    "es": ["Segundo cerebro local", "Segundo cerebro local · importar · buscar · preguntas con citas",
           "Notas", "Buscar", "Preguntar", "Detectando tu bóveda en este equipo…",
           "Volver a detectar", "Bóveda en este equipo", "Bóveda encontrada",
           "Aún no hay bóveda", "Notas", "Caracteres", "Etiquetas",
           "Crea tu bóveda en un clic",
           "Crea una carpeta local en {path}; las notas quedan como Markdown tuyo.",
           "Crear ahora", "Importar en un clic", "Importar archivos txt/md",
           "Importar una carpeta entera", "O pega una ruta local…",
           "Importar ruta", "Añadir una nota", "Título (opcional)",
           "Escribe algo…", "Etiquetas, separadas por comas (opcional)",
           "Añadir nota", "Todas las notas",
           "Aún no hay notas: importa o añade una", "Busca en tus notas…",
           "Buscar", "Pregunta a tus notas…", "Preguntar",
           "Nada relevante encontrado",
           "Tus notas aún no responden eso: reformula o importa más",
           "Respuesta (de tus notas)", "Fuentes", "Fuente", "Puntuación",
           "Atrás", "Eliminar", "¿Eliminar esta nota? No se puede deshacer.",
           "Cancelar", "Confirmar", "Buscar actualizaciones",
           "Ya está actualizado", "Nueva versión", "Descargar actualización",
           "Actualizando…", "Versión",
           "Todo corre en este equipo; nada se sube", "Idioma",
           "Importación lista: {imported} añadidas, {skipped} duplicadas omitidas, {errors} errores",
           "Nota añadida", "Nota eliminada", "Bóveda lista",
           "Algo falló: inténtalo de nuevo", "caracteres"],
    "fr": ["Second cerveau local", "Second cerveau local · importer · chercher · questions sourcées",
           "Notes", "Rechercher", "Demander",
           "Détection de votre coffre sur cet ordinateur…", "Redétecter",
           "Coffre sur cet ordinateur", "Coffre trouvé", "Pas encore de coffre",
           "Notes", "Caractères", "Étiquettes", "Créez votre coffre en un clic",
           "Crée un dossier local dans {path} ; vos notes restent en Markdown.",
           "Créer maintenant", "Import en un clic", "Importer des fichiers txt/md",
           "Importer tout un dossier", "Ou collez un chemin local…",
           "Importer le chemin", "Ajouter une note", "Titre (optionnel)",
           "Écrivez quelque chose…", "Étiquettes, séparées par des virgules (optionnel)",
           "Ajouter la note", "Toutes les notes",
           "Aucune note : importez ou ajoutez-en une", "Rechercher dans vos notes…",
           "Rechercher", "Posez une question à vos notes…", "Demander",
           "Rien de pertinent trouvé",
           "Vos notes n'y répondent pas encore : reformulez ou importez plus",
           "Réponse (tirée de vos notes)", "Sources", "Source", "Score",
           "Retour", "Supprimer", "Supprimer cette note ? Irréversible.",
           "Annuler", "Confirmer", "Rechercher des mises à jour",
           "Déjà à jour", "Nouvelle version", "Télécharger la mise à jour",
           "Mise à jour…", "Version",
           "Tout tourne sur cet ordinateur ; rien n'est envoyé", "Langue",
           "Import terminé : {imported} ajoutées, {skipped} doublons ignorés, {errors} erreurs",
           "Note ajoutée", "Note supprimée", "Coffre prêt",
           "Échec — réessayez", "caractères"],
    "de": ["Lokales Zweitgehirn", "Lokales zweites Gehirn · importieren · suchen · Fragen mit Quellen",
           "Notizen", "Suchen", "Fragen", "Vault auf diesem Rechner wird erkannt…",
           "Erneut erkennen", "Vault auf diesem Rechner", "Vault gefunden",
           "Noch kein Vault", "Notizen", "Zeichen", "Tags",
           "Vault per Klick einrichten",
           "Erstellt einen lokalen Ordner unter {path}; Notizen bleiben Markdown-Dateien.",
           "Jetzt einrichten", "Import per Klick", "txt/md-Dateien importieren",
           "Ganzen Ordner importieren", "Oder lokalen Pfad einfügen…",
           "Pfad importieren", "Notiz hinzufügen", "Titel (optional)",
           "Schreib etwas…", "Tags, kommagetrennt (optional)",
           "Notiz hinzufügen", "Alle Notizen",
           "Noch keine Notizen — importiere oder füge eine hinzu",
           "Notizen durchsuchen…", "Suchen", "Stell deinen Notizen eine Frage…",
           "Fragen", "Nichts Relevantes gefunden",
           "Deine Notizen beantworten das noch nicht — umformulieren oder mehr importieren",
           "Antwort (aus deinen Notizen)", "Quellen", "Quelle", "Score",
           "Zurück", "Entfernen", "Diese Notiz entfernen? Nicht rückgängig zu machen.",
           "Abbrechen", "Bestätigen", "Nach Updates suchen",
           "Bereits aktuell", "Neue Version", "Update herunterladen",
           "Aktualisiert…", "Version",
           "Läuft komplett auf diesem Rechner; nichts wird hochgeladen",
           "Sprache",
           "Import fertig: {imported} hinzugefügt, {skipped} Duplikate übersprungen, {errors} Fehler",
           "Notiz hinzugefügt", "Notiz entfernt", "Vault ist bereit",
           "Fehlgeschlagen — bitte erneut versuchen", "Zeichen"],
    "pt": ["Segundo cérebro local", "Segundo cérebro local · importar · pesquisar · perguntas com citações",
           "Notas", "Pesquisar", "Perguntar",
           "Detectando seu cofre neste computador…", "Detectar de novo",
           "Cofre neste computador", "Cofre encontrado", "Ainda sem cofre",
           "Notas", "Caracteres", "Etiquetas", "Crie seu cofre em um clique",
           "Cria uma pasta local em {path}; as notas ficam em Markdown seu.",
           "Criar agora", "Importar em um clique", "Importar arquivos txt/md",
           "Importar uma pasta inteira", "Ou cole um caminho local…",
           "Importar caminho", "Adicionar uma nota", "Título (opcional)",
           "Escreva algo…", "Etiquetas, separadas por vírgulas (opcional)",
           "Adicionar nota", "Todas as notas",
           "Ainda sem notas — importe ou adicione uma", "Pesquise suas notas…",
           "Pesquisar", "Pergunte às suas notas…", "Perguntar",
           "Nada relevante encontrado",
           "Suas notas ainda não respondem isso — reformule ou importe mais",
           "Resposta (das suas notas)", "Fontes", "Fonte", "Pontuação",
           "Voltar", "Excluir", "Excluir esta nota? Não dá para desfazer.",
           "Cancelar", "Confirmar", "Verificar atualizações",
           "Já está atualizado", "Nova versão", "Baixar atualização",
           "Atualizando…", "Versão",
           "Tudo roda neste computador; nada é enviado", "Idioma",
           "Importação pronta: {imported} adicionadas, {skipped} duplicadas ignoradas, {errors} erros",
           "Nota adicionada", "Nota excluída", "Cofre pronto",
           "Algo falhou — tente de novo", "caracteres"],
    "ru": ["Локальный второй мозг", "Локальный второй мозг · импорт · поиск · вопросы с источниками",
           "Заметки", "Поиск", "Вопрос", "Определение хранилища на этом компьютере…",
           "Определить снова", "Хранилище на этом компьютере",
           "Хранилище найдено", "Хранилища пока нет", "Заметок", "Символов",
           "Теги", "Создать хранилище в один клик",
           "Создаст локальную папку {path}; заметки останутся обычными Markdown-файлами.",
           "Создать сейчас", "Импорт в один клик", "Импорт файлов txt/md",
           "Импорт целой папки", "Или вставьте локальный путь…",
           "Импортировать путь", "Добавить заметку", "Заголовок (необязательно)",
           "Напишите что-нибудь…", "Теги через запятую (необязательно)",
           "Добавить заметку", "Все заметки",
           "Заметок пока нет — импортируйте или добавьте",
           "Поиск по заметкам…", "Найти", "Задайте вопрос своим заметкам…",
           "Спросить", "Ничего подходящего не найдено",
           "В заметках пока нет ответа — переформулируйте или импортируйте ещё",
           "Ответ (из ваших заметок)", "Источники", "Источник", "Оценка",
           "Назад", "Удалить", "Удалить эту заметку? Действие необратимо.",
           "Отмена", "Подтвердить", "Проверить обновления",
           "Уже последняя версия", "Новая версия", "Скачать обновление",
           "Обновление…", "Версия",
           "Всё работает на этом компьютере; ничего не загружается", "Язык",
           "Импорт готов: добавлено {imported}, пропущено дублей {skipped}, ошибок {errors}",
           "Заметка добавлена", "Заметка удалена", "Хранилище готово",
           "Не удалось — попробуйте ещё раз", "символов"],
    "ar": ["العقل الثاني المحلي", "دماغ ثانٍ محلي · استيراد · بحث · أسئلة مع المصادر",
           "الملاحظات", "بحث", "اسأل", "جارٍ كشف خزنتك على هذا الحاسوب…",
           "إعادة الكشف", "الخزنة على هذا الحاسوب", "تم العثور على الخزنة",
           "لا خزنة بعد", "الملاحظات", "الأحرف", "الوسوم",
           "أنشئ خزنتك بنقرة واحدة",
           "ينشئ مجلدًا محليًا في {path}؛ تبقى الملاحظات ملفات Markdown تملكها.",
           "أنشئ الآن", "استيراد بنقرة واحدة", "استيراد ملفات txt/md",
           "استيراد مجلد كامل", "أو الصق مسارًا محليًا…", "استيراد المسار",
           "إضافة ملاحظة", "العنوان (اختياري)", "اكتب شيئًا…",
           "الوسوم، مفصولة بفواصل (اختياري)", "إضافة الملاحظة", "كل الملاحظات",
           "لا ملاحظات بعد — استورد أو أضف واحدة", "ابحث في ملاحظاتك…", "بحث",
           "اسأل ملاحظاتك سؤالًا…", "اسأل", "لم يُعثر على شيء ذي صلة",
           "ملاحظاتك لا تجيب عن هذا بعد — أعد الصياغة أو استورد المزيد",
           "الإجابة (من ملاحظاتك)", "المصادر", "المصدر", "الدرجة", "رجوع",
           "حذف", "حذف هذه الملاحظة؟ لا يمكن التراجع.", "إلغاء", "تأكيد",
           "التحقق من تحديثات البرنامج", "أنت على أحدث إصدار", "إصدار جديد",
           "تنزيل التحديث", "جارٍ التحديث…", "الإصدار",
           "كل شيء يعمل على هذا الحاسوب؛ لا يُرفع شيء", "اللغة",
           "اكتمل الاستيراد: أُضيف {imported}، وتُخطي المكرر {skipped}، والأخطاء {errors}",
           "أُضيفت الملاحظة", "حُذفت الملاحظة", "الخزنة جاهزة",
           "فشل — حاول مجددًا", "حرف"],
}
UI = {lang: dict(zip(_KEYS, row)) for lang, row in _ROWS.items()}
assert all(len(row) == len(_KEYS) for row in _ROWS.values())


HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>本地第二大脑</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--text:#1d1d1f;--sub:#86868b;--line:#e8e8ed;
--blue:#0071e3;--link:#0066cc;--pill:#f0f0f5;--hover:#ececf1;--sel:#e3e3ea;
--search:#e8e8ed;--card:#fbfbfd;--green:#248a3d;--amber:#b25000}
@media (prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#242426;--text:#f5f5f7;
--sub:#98989f;--line:#38383a;--link:#2997ff;--pill:#3a3a3c;--hover:#323234;
--sel:#3a3a3c;--search:#3a3a3c;--card:#242426}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;background:var(--bg);
color:var(--text);-webkit-font-smoothing:antialiased;font-size:14px}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
#app{display:flex;height:100vh;overflow:hidden}
#side{width:248px;flex:0 0 248px;background:var(--side);border-right:1px solid var(--line);
padding:18px 14px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
.brand{display:flex;gap:11px;align-items:center;padding:2px 8px 16px}
.brand .bicon{width:44px;height:44px;border-radius:10px;overflow:hidden;flex:0 0 44px}
.brand .bicon svg{width:100%;height:100%;display:block}
.brand b{font-size:15px;letter-spacing:-.01em;display:block}
.brand span{font-size:11px;color:var(--sub);line-height:1.4;display:block;margin-top:2px}
.nav{display:flex;align-items:center;gap:9px;width:100%;text-align:left;padding:6px 10px;
border-radius:7px;font-size:14px}
.nav:hover{background:var(--hover)} .nav.on{background:var(--sel);font-weight:600}
.sidehead{font-size:11px;font-weight:600;color:var(--sub);padding:16px 10px 5px}
.hw{padding:4px 10px;font-size:12px;color:var(--sub);line-height:1.7;word-break:break-all}
.hw b{color:var(--text);font-weight:600}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--amber);margin-inline-end:6px}
.dot.ok{background:var(--green)}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
.sidebtn{display:block;width:100%;text-align:left;padding:6px 10px;border-radius:7px;
font-size:13px;color:var(--link)}
.sidebtn:hover{background:var(--hover)} .sidebtn:disabled{color:var(--sub)}
#main{flex:1;overflow-y:auto;scroll-behavior:smooth}
.page{max-width:980px;width:100%;margin:0 auto;padding:36px 44px 64px;animation:fade .18s ease}
@keyframes fade{from{opacity:0}to{opacity:1}}
h1{font-size:32px;font-weight:700;letter-spacing:-.02em}
.lede{color:var(--sub);font-size:15px;margin-top:6px}
section{margin-top:34px}
.sec-head{border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px}
.sec-head h2{font-size:21px;font-weight:700;letter-spacing:-.01em}
.grid{display:grid;grid-template-columns:1fr 1fr;column-gap:44px}
.row{display:flex;align-items:center;gap:14px;padding:14px 2px;border-bottom:1px solid var(--line);
text-align:left;width:100%}
.row:hover .rname{color:var(--link)}
.nicon{width:52px;height:52px;flex:0 0 52px;border-radius:12px;display:flex;align-items:center;
justify-content:center;color:#fff;font-weight:700;font-size:17px;background:#d6336c;
box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}
.rmid{flex:1;min-width:0}
.rname{font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rtag{font-size:13px;color:var(--sub);margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;
-webkit-box-orient:vertical;overflow:hidden;line-height:1.35}
.rmeta{font-size:12px;color:var(--sub);margin-top:3px;word-break:break-all}
.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
border-radius:999px;padding:6px 20px;min-width:78px}
.get:hover{background:var(--hover)} .get:disabled{color:var(--sub);cursor:default}
.get.big{background:var(--blue);color:#fff;padding:9px 32px;font-size:14px}
.get.big:hover{opacity:.88}
.ghost{border:1px solid var(--line);border-radius:999px;padding:7px 18px;font-size:13px;font-weight:500}
.ghost:hover{background:var(--hover)}
.hero{background:var(--card);border:1px solid var(--line);border-radius:16px;
padding:22px;margin-top:26px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.hero h2{font-size:19px}
.stats{display:flex;gap:36px;margin-top:22px;flex-wrap:wrap}
.stats div b{font-size:26px;font-weight:700;display:block}
.stats div span{font-size:12px;color:var(--sub)}
.banner{display:none;background:var(--pill);border-radius:12px;padding:12px 16px;
margin-top:20px;font-size:13px;align-items:center;gap:12px}
.banner.show{display:flex} .banner b{flex:1}
.note{color:var(--sub);font-size:13px;padding:26px 2px;text-align:center}
.back{color:var(--link);font-size:14px;margin-bottom:22px;display:inline-block}
.actions{display:flex;gap:10px;margin-top:16px;align-items:center;flex-wrap:wrap}
.field{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
border-radius:10px;padding:10px 12px;font-size:14px;outline:0;margin-top:10px;font-family:inherit}
textarea.field{min-height:96px;resize:vertical;line-height:1.6}
.searchrow{display:flex;gap:10px;margin-top:22px;max-width:680px}
.searchrow input{flex:1;border:0;outline:0;background:var(--search);border-radius:9px;
padding:10px 12px;font-size:14px;color:var(--text)}
.body{font-size:15px;line-height:1.7;white-space:pre-wrap;word-break:break-word;margin-top:14px}
.answer{font-size:15px;line-height:1.7;margin-top:14px}
.answer p{margin:8px 0}
.sources{margin-top:18px;border-top:1px solid var(--line);padding-top:12px}
.sources div{font-size:13px;color:var(--sub);padding:4px 0;word-break:break-all}
#modal{position:fixed;inset:0;background:rgba(0,0,0,.32);display:none;align-items:center;
justify-content:center;z-index:20}
#modal.show{display:flex}
.sheet{background:var(--bg);border-radius:16px;padding:26px;width:min(430px,90vw);
box-shadow:0 18px 60px rgba(0,0,0,.25)}
.sheet h3{font-size:18px;margin-bottom:10px}
.sheet p{font-size:14px;color:var(--sub);line-height:1.6}
.sheet .row2{display:flex;gap:10px;justify-content:flex-end;margin-top:22px}
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);
background:rgba(29,29,31,.92);color:#fff;font-size:13px;padding:10px 18px;border-radius:999px;
opacity:0;pointer-events:none;transition:.22s;max-width:82vw;text-align:center;z-index:30}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){#side{display:none}.grid{grid-template-columns:1fr}
.page{padding:24px 20px 48px}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div id="nav"></div>
    <div class="sidehead" id="vaulthead"></div>
    <div class="hw" id="vaultinfo"></div>
    <button class="sidebtn" id="redetect"></button>
    <button class="sidebtn" id="updsw"></button>
    <div class="spacer"></div>
    <select id="lang" aria-label="language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"></main>
</div>
<div id="modal"><div class="sheet"><h3 id="mtitle"></h3><p id="mbody"></p>
  <div class="row2"><button class="ghost" id="mcancel"></button>
  <button class="get big" id="mok"></button></div></div></div>
<div id="toast"></div>
<input type="file" id="filepick" accept=".txt,.md,.markdown" multiple hidden>
<input type="file" id="folderpick" webkitdirectory hidden>
<script>
const UI = __UI_JSON__;
const LANG_NAMES = {"zh-CN":"简体中文","en":"English","ja":"日本語","ko":"한국어",
"es":"Español","fr":"Français","de":"Deutsch","pt":"Português","ru":"Русский","ar":"العربية"};
let lang = localStorage.getItem("mv-lang") || "__DEFAULT_LANG__";
if (!UI[lang]) lang = "zh-CN";
let state = null, view = {kind:"notes"}, detail = null;
let searchQ = "", searchResults = null, askQ = "", askResult = null;
const $ = s => document.querySelector(s);
const ui = () => UI[lang];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c =>
  ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),3400); }
async function api(path, body){
  const r = await fetch(path, body ? {method:"POST",
    headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)} : {});
  const data = await r.json().catch(()=>({}));
  if (!r.ok) throw new Error(data.error || r.status);
  return data;
}
let updateInfo = null, autoChecked = false;
async function load(){
  if (!state) $("#main").innerHTML =
    `<div class="page"><div class="note">${esc(ui().detecting)}</div></div>`;
  state = await api("/api/state");
  renderSide(); render();
  if (!autoChecked){ autoChecked = true; autoUpdate(); }
}
async function autoUpdate(){
  try{ updateInfo = await api("/api/check-update", {});
    if (updateInfo.update) render();
  }catch(e){}
}
function renderSide(){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = u.title; $("#btitle").textContent = u.title; $("#bsub").textContent = u.sub;
  $("#nav").innerHTML = [["notes","▦"],["search","⌕"],["ask","✎"]]
    .map(([k,ic])=>`<button class="nav ${view.kind===k?"on":""}" data-nav="${k}">
      <span>${ic}</span>${esc(u["nav_"+k])}</button>`).join("");
  document.querySelectorAll("[data-nav]").forEach(b=>b.onclick=()=>{
    view={kind:b.dataset.nav}; renderSide(); render(); });
  $("#vaulthead").textContent = u.vault_head;
  if (state){ const v = state.vault;
    $("#vaultinfo").innerHTML =
      `<span class="dot ${v.exists?"ok":""}"></span>` +
      esc(v.exists ? u.vault_found : u.vault_missing) +
      `<br>${esc(v.path)}` +
      (v.exists ? `<br>${esc(u.stat_notes)} <b>${v.notes}</b> · ` +
        `${esc(u.stat_chars)} <b>${v.characters}</b>` : "") +
      `<br>${esc(u.version_label)} ${esc(state.version || "")}`;
  }
  const rd = $("#redetect"); rd.textContent = "↻ " + u.redetect;
  rd.onclick = async ()=>{ rd.disabled = true; rd.textContent = u.detecting;
    try{ await load(); }catch(e){ toast(String(e.message||e)); }
    rd.disabled = false; renderSide(); };
  const us = $("#updsw"); us.textContent = "↓ " + u.check_update;
  us.onclick = async ()=>{ us.disabled = true; us.textContent = u.updating;
    try{ updateInfo = await api("/api/check-update", {});
      if (updateInfo.update){ render(); toast(u.new_version + " " + updateInfo.latest); }
      else toast(updateInfo.error || u.up_to_date);
    }catch(e){ toast(String(e.message||e)); }
    us.disabled = false; renderSide(); };
  const sel = $("#lang");
  sel.innerHTML = Object.keys(UI).map(l =>
    `<option value="${l}" ${l===lang?"selected":""}>${LANG_NAMES[l]}</option>`).join("");
  sel.onchange = ()=>{ lang=sel.value; localStorage.setItem("mv-lang",lang);
    renderSide(); render(); };
  $("#sidefoot").textContent = u.privacy;
}
function banner(){
  const u = ui();
  if (!updateInfo || !updateInfo.update) return "";
  return `<div class="banner show"><b>${esc(u.new_version)} ${esc(updateInfo.latest)}</b>
    <button class="get" id="dlupd">${esc(u.download_update)}</button></div>`;
}
function bindBanner(){
  const dl = $("#dlupd"); if (!dl) return;
  dl.onclick = async ()=>{ dl.disabled = true; dl.textContent = ui().updating;
    try{ const r = await api("/api/download-update", {});
      toast(r.path || ui().download_update);
    }catch(e){ toast(String(e.message||e)); }
    dl.disabled = false; dl.textContent = ui().download_update; };
}
function initial(title){ const t = (title||"?").trim();
  return esc(t.slice(0,1).toUpperCase() || "?"); }
function noteRow(n){
  const u = ui();
  return `<div class="row" data-open="${esc(n.id)}" role="button" tabindex="0">
    <div class="nicon">${initial(n.title)}</div>
    <div class="rmid"><div class="rname">${esc(n.title)}</div>
    <div class="rtag">${esc(n.preview)}</div>
    <div class="rmeta">${n.characters} ${esc(u.chars_unit)}` +
    (n.tags.length ? ` · ${esc(n.tags.join(", "))}` : "") + `</div></div></div>`;
}
function render(){
  const u = ui(), main = $("#main");
  if (!state){ main.innerHTML = `<div class="page"><div class="note">…</div></div>`; return; }
  if (view.kind === "detail") return renderDetail(main);
  if (view.kind === "search") return renderSearch(main);
  if (view.kind === "ask") return renderAsk(main);
  const v = state.vault;
  const hero = v.exists ? "" :
    `<div class="hero"><div class="rmid"><h2>${esc(u.init_title)}</h2>
     <div class="rtag">${esc(u.init_body.replace("{path}", v.path))}</div></div>
     <button class="get big" id="initbtn">${esc(u.init_btn)}</button></div>`;
  const stats = v.exists ?
    `<div class="stats">
       <div><b>${v.notes}</b><span>${esc(u.stat_notes)}</span></div>
       <div><b>${v.characters}</b><span>${esc(u.stat_chars)}</span></div>
       <div><b>${Object.keys(v.tags).length}</b><span>${esc(u.stat_tags)}</span></div>
     </div>` : "";
  const tools = v.exists ?
    `<section><div class="sec-head"><h2>${esc(u.import_title)}</h2></div>
       <div class="actions">
         <button class="get big" id="impfiles">${esc(u.import_files)}</button>
         <button class="ghost" id="impfolder">${esc(u.import_folder)}</button>
       </div>
       <div class="searchrow"><input id="imppath" placeholder="${esc(u.import_path_ph)}">
         <button class="get" id="imppathbtn">${esc(u.import_path_btn)}</button></div>
     </section>
     <section><div class="sec-head"><h2>${esc(u.add_title)}</h2></div>
       <input class="field" id="newtitle" placeholder="${esc(u.note_title_ph)}">
       <textarea class="field" id="newbody" placeholder="${esc(u.note_body_ph)}"></textarea>
       <input class="field" id="newtags" placeholder="${esc(u.tags_ph)}">
       <div class="actions"><button class="get big" id="addbtn">${esc(u.add_btn)}</button></div>
     </section>` : "";
  main.innerHTML = `<div class="page">
    <h1>${esc(u.title)}</h1>${banner()}
    <div class="lede">${esc(u.sub)}</div>${hero}${stats}${tools}
    <section><div class="sec-head"><h2>${esc(u.notes_head)}</h2></div>
    ${v.notes_list.length ? `<div class="grid">${v.notes_list.map(noteRow).join("")}</div>`
      : `<div class="note">${esc(u.notes_empty)}</div>`}
    </section></div>`;
  bindBanner();
  const ib = $("#initbtn");
  if (ib) ib.onclick = async ()=>{ ib.disabled = true;
    try{ await api("/api/init", {lang}); toast(u.init_done); await load(); }
    catch(e){ toast(String(e.message||e)); ib.disabled = false; } };
  const fp = $("#filepick"), fo = $("#folderpick");
  const pick = input => { input.value = ""; input.click(); };
  const onFiles = async input => {
    const files = [...input.files].filter(f =>
      /\.(txt|md|markdown)$/i.test(f.name));
    if (!files.length) return;
    try{
      const items = [];
      for (const f of files)
        items.push({name:f.name, content:await f.text()});
      const r = await api("/api/import-files", {files:items});
      toast(u.import_done.replace("{imported}", r.imported)
        .replace("{skipped}", r.skipped).replace("{errors}", r.errors));
      await load();
    }catch(e){ toast(String(e.message||e)); }
  };
  fp.onchange = ()=>onFiles(fp); fo.onchange = ()=>onFiles(fo);
  const ipf = $("#impfiles"); if (ipf) ipf.onclick = ()=>pick(fp);
  const ipo = $("#impfolder"); if (ipo) ipo.onclick = ()=>pick(fo);
  const ipb = $("#imppathbtn");
  if (ipb) ipb.onclick = async ()=>{
    const path = $("#imppath").value.trim(); if (!path) return;
    ipb.disabled = true;
    try{ const r = await api("/api/import-path", {path});
      toast(u.import_done.replace("{imported}", r.imported)
        .replace("{skipped}", r.skipped).replace("{errors}", r.errors));
      await load();
    }catch(e){ toast(String(e.message||e)); }
    ipb.disabled = false; };
  const ab = $("#addbtn");
  if (ab) ab.onclick = async ()=>{
    const body = $("#newbody").value.trim(); if (!body) return;
    ab.disabled = true;
    try{ await api("/api/add", {title:$("#newtitle").value,
        content:body, tags:$("#newtags").value});
      toast(u.added_done); await load();
    }catch(e){ toast(String(e.message||e)); }
    ab.disabled = false; };
  main.querySelectorAll("[data-open]").forEach(el=>el.onclick=async ()=>{
    try{ detail = await api("/api/note", {id:el.dataset.open});
      view = {kind:"detail"}; renderSide(); render();
    }catch(e){ toast(String(e.message||e)); } });
}
function renderDetail(main){
  const u = ui(), n = detail;
  if (!n){ view={kind:"notes"}; return render(); }
  main.innerHTML = `<div class="page">
    <button class="back" id="back">‹ ${esc(u.back)}</button>${banner()}
    <h1>${esc(n.title)}</h1>
    <div class="rmeta">${n.characters} ${esc(u.chars_unit)}` +
    (n.tags.length ? ` · ${esc(n.tags.join(", "))}` : "") +
    (n.source ? `<br>${esc(u.source)}: ${esc(n.source)}` : "") + `</div>
    <div class="body">${esc(n.body)}</div>
    <div class="actions"><button class="ghost" id="removebtn">${esc(u.remove)}</button></div>
    </div>`;
  bindBanner();
  $("#back").onclick = ()=>{ view={kind:"notes"}; renderSide(); render(); };
  $("#removebtn").onclick = ()=>confirmModal(u.remove, u.confirm_remove,
    async ()=>{ await api("/api/remove", {id:n.id});
      toast(u.removed_done); detail = null; view={kind:"notes"}; await load(); });
}
function renderSearch(main){
  const u = ui();
  const rows = searchResults === null ? "" : searchResults.length ?
    searchResults.map(r=>`<div class="row" data-open="${esc(r.note_id)}" role="button" tabindex="0">
      <div class="nicon">${initial(r.title)}</div>
      <div class="rmid"><div class="rname">${esc(r.title)}</div>
      <div class="rtag">${esc(r.snippet)}</div>
      <div class="rmeta">${esc(u.score)} ${r.score} · ${esc(u.source)}: ${esc(r.citation)}</div>
      </div></div>`).join("")
    : `<div class="note">${esc(u.no_results)}</div>`;
  main.innerHTML = `<div class="page">
    <h1>${esc(u.nav_search)}</h1>${banner()}
    <div class="searchrow"><input id="q" placeholder="${esc(u.search_ph)}"
      value="${esc(searchQ)}"><button class="get big" id="qbtn">${esc(u.search_btn)}</button></div>
    <section>${rows}</section></div>`;
  bindBanner();
  const run = async ()=>{ searchQ = $("#q").value.trim(); if (!searchQ) return;
    try{ searchResults = (await api("/api/search", {query:searchQ})).results; render(); }
    catch(e){ toast(String(e.message||e)); } };
  $("#qbtn").onclick = run;
  $("#q").onkeydown = e=>{ if (e.key === "Enter") run(); };
  main.querySelectorAll("[data-open]").forEach(el=>el.onclick=async ()=>{
    try{ detail = await api("/api/note", {id:el.dataset.open});
      view = {kind:"detail"}; renderSide(); render();
    }catch(e){ toast(String(e.message||e)); } });
}
function renderAsk(main){
  const u = ui();
  let body = "";
  if (askResult !== null){
    if (askResult.answer.length){
      body = `<div class="answer"><div class="sec-head"><h2>${esc(u.answer_head)}</h2></div>` +
        askResult.answer.map((a,i)=>`<p>${esc(a.sentence)} [${i+1}]</p>`).join("") +
        `<div class="sources"><b>${esc(u.sources_head)}</b>` +
        askResult.answer.map((a,i)=>
          `<div>[${i+1}] ${esc(a.title)} — ${esc(a.citation)}</div>`).join("") +
        `</div></div>`;
    } else body = `<div class="note">${esc(u.no_answer)}</div>`;
  }
  main.innerHTML = `<div class="page">
    <h1>${esc(u.nav_ask)}</h1>${banner()}
    <div class="searchrow"><input id="q" placeholder="${esc(u.ask_ph)}"
      value="${esc(askQ)}"><button class="get big" id="qbtn">${esc(u.ask_btn)}</button></div>
    <section>${body}</section></div>`;
  bindBanner();
  const run = async ()=>{ askQ = $("#q").value.trim(); if (!askQ) return;
    try{ askResult = await api("/api/ask", {query:askQ}); render(); }
    catch(e){ toast(String(e.message||e)); } };
  $("#qbtn").onclick = run;
  $("#q").onkeydown = e=>{ if (e.key === "Enter") run(); };
}
let modalOk = null;
function confirmModal(title, body, onOk){
  $("#mtitle").textContent=title; $("#mbody").textContent=body;
  $("#mcancel").textContent=ui().cancel; $("#mok").textContent=ui().confirm;
  modalOk=onOk; $("#modal").classList.add("show");
}
$("#mcancel").onclick=()=>$("#modal").classList.remove("show");
$("#mok").onclick=async()=>{ $("#modal").classList.remove("show");
  if (modalOk) await modalOk(); };
setInterval(()=>fetch("/__ping").catch(()=>{}), 5000);
load().catch(e=>{ $("#main").innerHTML =
  `<div class="page"><div class="note">${esc(String(e))}</div></div>`; });
</script>
</body>
</html>
"""
