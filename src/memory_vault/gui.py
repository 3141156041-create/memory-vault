# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""memory-vault · 本地第二大脑 图形界面：双击 exe 打开窗口；带参数运行时仍走命令行（见 pack_entry.py）。"""
from __future__ import annotations

import contextlib
import io
import queue
import sys
import threading
import webbrowser
from pathlib import Path

from .cli import main as _cli_main

TITLE = 'memory-vault · 本地第二大脑'
SUBTITLE = '笔记全存本地：导入 txt/md、搜索、带出处问答。先点初始化，再导入或新增笔记。'
FIELDS = [{'key': 'vault', 'label': '笔记库文件夹', 'kind': 'path_dir', 'default': '~/memory-vault'}, {'key': 'import_path', 'label': '要导入的文件/文件夹', 'kind': 'path_any'}, {'key': 'title', 'label': '新笔记标题'}, {'key': 'content', 'label': '新笔记内容', 'kind': 'text', 'height': 4}, {'key': 'query', 'label': '搜索/提问'}]
ACTIONS = [('init', '初始化笔记库', True), ('list', '笔记列表', False), ('import', '导入笔记', True), ('add', '新增笔记', True), ('search', '🔍 搜索', False), ('ask', '带出处问答', False), ('stats', '统计', False)]  # (id, 按钮文字, 是否需确认)
SPECIAL_URLS = {}
LANGS = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]


def _lang(lang, zh="zh-CN"):
    return zh if lang == "zh-CN" else lang


def _need(values, key, label):
    value = str(values.get(key) or "").strip()
    if not value:
        raise ValueError(f"请先填写：{label}")
    return value


def build_argv(action, values, lang):
    base = ["--lang", _lang(lang, "zh"), "--vault",
            str(Path(str(values.get("vault") or "~/memory-vault")).expanduser())]
    if action in ("init", "list", "stats"):
        return base + [action]
    if action == "import":
        return base + ["import", _need(values, "import_path", "要导入的文件/文件夹")]
    if action == "add":
        return base + ["add", _need(values, "title", "新笔记标题"),
                       _need(values, "content", "新笔记内容")]
    return base + [action, _need(values, "query", "搜索/提问")]


def run_cli(argv):
    """在窗口内运行原命令行逻辑，返回 (退出码, 输出文本)。"""
    out, err = io.StringIO(), io.StringIO()
    code = 0
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            old_stdin = sys.stdin
            sys.stdin = io.StringIO("")
            try:
                code = _cli_main(list(argv)) or 0
            finally:
                sys.stdin = old_stdin
    except SystemExit as exc:  # argparse --help / 错误退出
        code = exc.code if isinstance(exc.code, int) else 0
    except Exception as exc:  # 窗口里显示错误，不闪退
        err.write(f"\n错误：{type(exc).__name__}: {exc}\n")
        code = 1
    text = out.getvalue()
    if err.getvalue():
        text += ("\n" if text and not text.endswith("\n") else "") + err.getvalue()
    return code, text


class App:
    """Tkinter 窗口：填字段 -> 点按钮 -> 下方看结果。"""

    def __init__(self, root):
        import tkinter as tk
        from tkinter import filedialog, messagebox, ttk

        self.tk, self.ttk = tk, ttk
        self.filedialog, self.messagebox = filedialog, messagebox
        self.root = root
        root.title(TITLE)
        root.minsize(760, 560)
        root.geometry("900x680")
        self.vars = {}
        self.widgets = {}
        self.queue = queue.Queue()
        self.busy = False

        frame = ttk.Frame(root, padding=14)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=TITLE, font=("", 17, "bold")).pack(anchor="w")
        ttk.Label(frame, text=SUBTITLE, wraplength=850).pack(anchor="w", pady=(2, 10))

        lang_row = ttk.Frame(frame)
        lang_row.pack(fill="x", pady=(0, 8))
        ttk.Label(lang_row, text="语言 / Language:").pack(side="left")
        self.lang_var = tk.StringVar(value="zh-CN")
        ttk.Combobox(lang_row, textvariable=self.lang_var, values=LANGS,
                     state="readonly", width=10).pack(side="left", padx=6)
        ttk.Label(lang_row, text="双击打开本窗口；命令行用法不变（带参数运行）。").pack(side="left")

        form = ttk.Frame(frame)
        form.pack(fill="x")
        for row, field in enumerate(FIELDS):
            key, label, kind = field["key"], field["label"], field.get("kind", "entry")
            ttk.Label(form, text=label, width=22).grid(row=row, column=0, sticky="nw", pady=3)
            if kind == "text":
                widget = tk.Text(form, height=field.get("height", 5), wrap="word")
                widget.grid(row=row, column=1, sticky="ew", pady=3)
                if field.get("default"):
                    widget.insert("1.0", field["default"])
                self.widgets[key] = widget
            elif kind == "check":
                var = tk.BooleanVar(value=bool(field.get("default")))
                ttk.Checkbutton(form, variable=var).grid(row=row, column=1, sticky="w", pady=3)
                self.vars[key] = var
            elif kind == "combo":
                var = tk.StringVar(value=field.get("default") or field["choices"][0])
                ttk.Combobox(form, textvariable=var, values=field["choices"],
                             state="readonly").grid(row=row, column=1, sticky="ew", pady=3)
                self.vars[key] = var
            else:
                var = tk.StringVar(value=field.get("default", ""))
                ttk.Entry(form, textvariable=var).grid(row=row, column=1, sticky="ew", pady=3)
                self.vars[key] = var
                if kind in ("path_any", "path_file", "path_dir"):
                    btns = ttk.Frame(form)
                    btns.grid(row=row, column=2, sticky="w", padx=(6, 0))
                    if kind in ("path_any", "path_file"):
                        ttk.Button(btns, text="选文件",
                                   command=lambda k=key: self._pick_file(k)).pack(side="left")
                    if kind in ("path_any", "path_dir"):
                        ttk.Button(btns, text="选文件夹",
                                   command=lambda k=key: self._pick_dir(k)).pack(side="left", padx=(4, 0))
            if field.get("hint"):
                ttk.Label(form, text=field["hint"]).grid(row=row, column=3, sticky="w", padx=(8, 0))
        form.columnconfigure(1, weight=1)

        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=10)
        self.action_buttons = []
        for i, (action_id, label, confirm) in enumerate(ACTIONS):
            btn = ttk.Button(buttons, text=label,
                             command=lambda a=action_id, c=confirm: self._run(a, c))
            btn.grid(row=i // 4, column=i % 4, sticky="ew", padx=3, pady=3)
            buttons.columnconfigure(i % 4, weight=1)
            self.action_buttons.append(btn)

        self.status = ttk.Label(frame, text="就绪")
        self.status.pack(anchor="w")
        self.output = tk.Text(frame, wrap="word", height=16)
        self.output.pack(fill="both", expand=True, pady=(4, 8))
        self.output.insert("1.0", "结果会显示在这里。\n")
        row = ttk.Frame(frame)
        row.pack(fill="x")
        ttk.Button(row, text="复制结果", command=self._copy).pack(side="left")
        ttk.Button(row, text="清空结果", command=lambda: self.output.delete("1.0", "end")).pack(side="left", padx=6)
        self.root.after(120, self._poll)

    def _pick_file(self, key):
        path = self.filedialog.askopenfilename()
        if path:
            self.vars[key].set(path)

    def _pick_dir(self, key):
        path = self.filedialog.askdirectory()
        if path:
            self.vars[key].set(path)

    def values(self):
        data = {k: v.get() for k, v in self.vars.items()}
        for key, widget in self.widgets.items():
            data[key] = widget.get("1.0", "end").strip()
        return data

    def _set_output(self, text):
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text or "（无输出）\n")

    def _copy(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.output.get("1.0", "end"))

    def _run(self, action_id, confirm):
        if self.busy:
            return
        if action_id in SPECIAL_URLS:
            webbrowser.open(SPECIAL_URLS[action_id])
            self.status.config(text="已在浏览器打开")
            return
        try:
            argv = build_argv(action_id, self.values(), self.lang_var.get())
        except ValueError as exc:
            self.messagebox.showwarning(TITLE, str(exc))
            return
        if confirm and not self.messagebox.askyesno(
                TITLE, "这一步会实际执行（下载/恢复/删除/写入等），确定继续吗？"):
            return
        self.busy = True
        for btn in self.action_buttons:
            btn.config(state="disabled")
        self.status.config(text="运行中，请稍等…（大文件下载可能较久）")
        self._set_output("运行中…\n")

        def work():
            self.queue.put(run_cli(argv))

        threading.Thread(target=work, daemon=True).start()

    def _poll(self):
        try:
            code, text = self.queue.get_nowait()
        except queue.Empty:
            pass
        else:
            self.busy = False
            for btn in self.action_buttons:
                btn.config(state="normal")
            self._set_output(text)
            self.status.config(
                text=f"完成（退出码 {code}；检测类工具非 0 常表示有发现，不一定是出错）")
        self.root.after(120, self._poll)


def create_app(root=None):
    import tkinter as tk

    root = root or tk.Tk()
    return App(root)


def main():
    app = create_app()
    app.root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
