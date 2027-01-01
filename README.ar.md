# العقل الثاني المحلي

> 🖥️ **图形窗口版**：下载 Releases 的 `memory-vault-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · **العربية**

> دماغ ثانٍ محلي: استورد ملاحظاتك وابحث فيها واطرح الأسئلة — والإجابات من كلماتك أنت، مع ذكر المصادر. بلا شبكة، بلا حساب، بلا تبعيات.

## المزايا

- **استيراد بنقرة واحدة** — ملفات `.txt` / `.md` أو مجلدات كاملة (بشكل متكرر)، مع إزالة التكرار بـ SHA-256 لإعادة استيراد آمنة؛ ودعم UTF-8 وGB18030.
- **بحث محلي في النص الكامل** — TF-IDF على مقاطع الفقرات مع تعزيز للعبارة الدقيقة؛ والصينية/اليابانية تُفهرس بأحاديات + ثنائيات، فلا حاجة لمقسّم كلمات.
- **اسأل مع المصادر** — أسئلة وأجوبة استخراجية: جمل الإجابة مقتبسة حرفيًا من ملاحظاتك، وكل جملة موثقة بصيغة `الملف:السطر`. لا يخترع ذاكرة لم تكتبها أبدًا.
- **خزنة Markdown نقية** — تبقى الملاحظات ملفات `.md` مقروءة مع frontmatter (العنوان، الوسوم، المصدر). بلا قاعدة بيانات وبلا احتجاز.
- **10 لغات** — `--lang zh|en|ja|ko|es|fr|de|pt|ru|ar` يبدّل واجهة الأوامر كلها؛ والخزنة تتذكر اختيارك.
- **صفر تبعيات** — مكتبة Python 3.10+ القياسية فقط. لا شيء يغادر جهازك أبدًا.

## البدء السريع

```bash
# No install needed (Python 3.10+, zero dependencies):
git clone <this-repo> && cd memory-vault
export PYTHONPATH=src

python3 -m memory_vault --lang ar init
python3 -m memory_vault --lang ar import examples/notes
python3 -m memory_vault --lang ar search "coffee water temperature"
python3 -m memory_vault --lang ar ask "What water temperature for pour-over coffee?"

# Or install the console script:
pip install .
memory-vault --lang ar stats
```

Global options: `--vault <folder>` (default `./memory-vault`, or
`$MEMORY_VAULT_HOME`) and `--lang <code>` (or `$MEMORY_VAULT_LANG`; the
vault's saved language is used otherwise).

## الأوامر

| Command | |
|---|---|
| `memory-vault init` | إنشاء خزنة |
| `memory-vault import <path...>` | استيراد ملفات/مجلدات |
| `memory-vault add <title> [content]` | إضافة ملاحظة من نص (أو stdin) |
| `memory-vault list` | عرض الملاحظات (`--tag`، `--json`) |
| `memory-vault show <id>` | عرض ملاحظة واحدة |
| `memory-vault remove <id>` | حذف ملاحظة واحدة |
| `memory-vault search <query...>` | بحث TF-IDF في النص الكامل (`-k`، `--json`) |
| `memory-vault ask <question...>` | طرح سؤال، إجابة موثقة (`-k`، `--json`) |
| `memory-vault stats` | إحصاءات الملاحظات/الأحرف/الوسوم |

## كيف يعمل

تُقسَّم الملاحظات إلى مقاطع فقرات تراعي العناوين. يُجزَّأ كل مقطع إلى رموز (كلمات للغات ذات المسافات؛ أحاديات + ثنائيات للصينية/اليابانية)، ويُوزن بـ TF-IDF ويُرتَّب بتشابه جيب التمام مع استعلامك. ثم يختار `ask` الجمل ذات أكبر تقاطع في المصطلحات من أفضل المقاطع ويوثق الملف والسطر بدقة. يُعاد بناء الفهرس في الذاكرة عند كل تشغيل — أجزاء من الثانية لخزنة شخصية، ولا يصبح قديمًا أبدًا.

## صيغة الخزنة

الخزنة مجرد مجلد: `.memory-vault.json` (الإعدادات) و`notes/*.md`. حرّر الملفات في أي محرر Markdown؛ وسيقرأها memory-vault كما هي.

```
memory-vault/
  .memory-vault.json
  notes/
    coffee-brewing-notes.md
    ...
```

## الخصوصية والحدود

كل شيء يعمل محليًا؛ لا قياس عن بُعد ولا أي كود شبكة. الإجابات استخراجية لا مولّدة — إن لم تحتوِ ملاحظاتك على الإجابة، يقول ذلك بدل التخمين. البحث الدلالي واستيراد PDF خارج نطاق هذا الإصدار الأولي.

## التطوير

```bash
python3 -m unittest discover -s tests -v   # 37 tests, stdlib only
```

MIT — راجع [LICENSE](LICENSE).
