# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-7c7262d2-9e0fa62d
"""Clean minimal desktop window for the local memory vault.

Zero dependencies. Serves the single-file page on 127.0.0.1 and opens it
like a native app (pywebview if installed, else Edge/Chrome ``--app``
window, else default browser). On open it auto-detects an existing vault
on this computer and shows its stats; with no vault, one click sets one
up. Notes never leave this computer; the only network use is the
optional software-update check. The page pings the local server; when
the window closes the pings stop and this process exits, so a windowed
exe never lingers invisibly.
"""
import json
import locale
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import __version__, updates
from .app_html import HTML, UI
from .search import TFIDFIndex
from .vault import Vault, VaultError

TITLE = "本地第二大脑"
# Same glyph as assets/icon.svg, flattened to a solid fill for the
# clean UI (no gradient / glass / glow anywhere in the window).
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<rect width="1024" height="1024" rx="232" fill="#d6336c"/>'
    '<g stroke="#fff" stroke-width="54" stroke-linecap="round" '
    'stroke-linejoin="round"><rect x="262" y="300" width="500" '
    'height="152" rx="48" fill="none"/>'
    '<path d="M332 452 V762 H692 V452" fill="none"/>'
    '<path d="M442 606 H582"/></g></svg>'
)

LANGS = tuple(UI)
DEFAULT_LANG = "zh-CN"


def normalize_lang(value):
    if not value:
        return DEFAULT_LANG
    key = str(value).strip().replace("_", "-")
    for lang in LANGS:
        if lang.lower() == key.lower():
            return lang
    base = key.split("-")[0].lower()
    if base == "zh":
        return "zh-CN"
    return base if base in LANGS else DEFAULT_LANG


def detect_lang():
    env = os.environ.get("MEMORY_VAULT_LANG")
    if env:
        return normalize_lang(env)
    try:
        code = locale.getlocale()[0] or ""
    except Exception:
        code = ""
    return normalize_lang(code) if code else DEFAULT_LANG


def render_html(lang=DEFAULT_LANG):
    ui = json.dumps(UI, ensure_ascii=False).replace("</", "<\\/")
    return (HTML.replace("__UI_JSON__", ui)
                .replace("__ICON_SVG__", _ICON_SVG)
                .replace("__ICON_URI__",
                         urllib.parse.quote(_ICON_SVG, safe=""))
                .replace("__DEFAULT_LANG__", normalize_lang(lang)))


# ------------------------------------------------------------ vault detect
def vault_candidates():
    """Where an existing vault may already live, most specific first."""
    seen, out = set(), []

    def add(path):
        path = Path(path).expanduser()
        key = str(path)
        if key not in seen:
            seen.add(key)
            out.append(path)

    if os.environ.get("MEMORY_VAULT_HOME"):
        add(os.environ["MEMORY_VAULT_HOME"])
    add(Path.cwd() / "memory-vault")
    add(Path.home() / "memory-vault")
    if getattr(sys, "frozen", False):  # next to the downloaded exe
        add(Path(sys.executable).resolve().parent / "memory-vault")
    return out


def default_vault_path():
    if os.environ.get("MEMORY_VAULT_HOME"):
        return Path(os.environ["MEMORY_VAULT_HOME"]).expanduser()
    return Path.home() / "memory-vault"


_vault_override = None  # tests / explicit path


def detect_vault():
    """(Vault, exists): first existing vault found, else the default
    path (not created until the user clicks one-click setup)."""
    if _vault_override is not None:
        vault = Vault(_vault_override)
        return vault, vault.exists()
    for path in vault_candidates():
        vault = Vault(path)
        if vault.exists():
            return vault, True
    return Vault(default_vault_path()), False


def _preview(note, width=140):
    flat = " ".join(note.body.split())
    return flat[:width] + ("…" if len(flat) > width else "")


def state_payload():
    vault, exists = detect_vault()
    payload = {"version": __version__,
               "vault": {"exists": exists, "path": str(vault.root),
                         "notes": 0, "characters": 0, "tags": {},
                         "notes_list": []}}
    if exists:
        stats = vault.stats()
        payload["vault"].update(
            notes=stats["notes"], characters=stats["characters"],
            tags=stats["tags"],
            notes_list=[{"id": n.id, "title": n.title, "tags": n.tags,
                         "characters": n.char_count,
                         "preview": _preview(n), "source": n.source}
                        for n in vault.list_notes()])
    return payload


def _report_payload(report):
    return {"ok": True, "imported": len(report.imported),
            "skipped": len(report.skipped),
            "errors": len(report.errors),
            "titles": [n.title for n in report.imported]}


def _split_tags(raw):
    if isinstance(raw, list):
        return [str(t).strip() for t in raw if str(t).strip()]
    return [t.strip() for t in str(raw or "").replace("，", ",").split(",")
            if t.strip()]


def _require_vault():
    vault, exists = detect_vault()
    if not exists:
        raise VaultError("vault_not_found:" + str(vault.root))
    return vault


# ------------------------------------------------------------ actions
def init_vault(lang=DEFAULT_LANG):
    vault, _ = detect_vault()
    created = vault.init(lang=normalize_lang(lang).split("-")[0])
    return {"ok": True, "created": created, "path": str(vault.root)}


def import_files(files, tags=None):
    items = [(str(f.get("name", "")), str(f.get("content", "")))
             for f in files or [] if isinstance(f, dict)]
    if not items:
        raise ValueError("no files")
    return _report_payload(
        _require_vault().import_texts(items, tags=_split_tags(tags)))


def import_path(path):
    path = str(path or "").strip()
    if not path:
        raise ValueError("empty path")
    return _report_payload(_require_vault().import_paths([path]))


def add_note(title, content, tags=None):
    note = _require_vault().add_note(str(title or ""), str(content or ""),
                                     tags=_split_tags(tags))
    return {"ok": True, "id": note.id, "title": note.title}


def get_note(note_id):
    note = _require_vault().get_note(str(note_id or ""))
    if note is None:
        raise ValueError("note not found")
    return {"id": note.id, "title": note.title, "tags": note.tags,
            "source": note.source, "body": note.body,
            "characters": note.char_count}


def remove_note(note_id):
    note = _require_vault().remove_note(str(note_id or ""))
    if note is None:
        raise ValueError("note not found")
    return {"ok": True, "id": note.id}


def search_notes(query, top_k=10):
    query = str(query or "").strip()
    if not query:
        raise ValueError("empty query")
    index = TFIDFIndex(_require_vault().list_notes())
    return {"results": [
        {"title": r.chunk.title, "note_id": r.chunk.note_id,
         "score": r.score, "snippet": r.snippet,
         "citation": r.chunk.citation}
        for r in index.search(query, top_k=top_k)]}


def ask_notes(query, top_k=5):
    query = str(query or "").strip()
    if not query:
        raise ValueError("empty query")
    index = TFIDFIndex(_require_vault().list_notes())
    answer = index.ask(query, top_k=top_k)
    return {"question": query,
            "answer": [{"sentence": s, "citation": c.citation,
                        "title": c.title} for s, c in answer.sentences]}


# ------------------------------------------------------------ server
class _Server(ThreadingHTTPServer):
    daemon_threads = True
    last_ping = 0.0


def make_server(port=0, lang=DEFAULT_LANG):
    html = render_html(lang).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def _send(self, body, ctype="application/json", status=200):
            if isinstance(body, (dict, list)):
                body = json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            self.server.last_ping = time.time()
            if parsed.path == "/__ping":
                return self._send(b"ok", "text/plain")
            if parsed.path in ("/", "/index.html"):
                return self._send(html, "text/html; charset=utf-8")
            if parsed.path == "/api/state":
                return self._send(state_payload())
            return self._send({"error": "not found"}, status=404)

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            self.server.last_ping = time.time()
            try:
                length = int(self.headers.get("Content-Length") or 0)
                data = json.loads(self.rfile.read(length) or b"{}")
            except Exception:
                return self._send({"error": "bad json"}, status=400)
            try:
                if parsed.path == "/api/init":
                    return self._send(init_vault(data.get("lang")))
                if parsed.path == "/api/import-files":
                    return self._send(import_files(data.get("files"),
                                                   data.get("tags")))
                if parsed.path == "/api/import-path":
                    return self._send(import_path(data.get("path")))
                if parsed.path == "/api/add":
                    return self._send(add_note(data.get("title"),
                                               data.get("content"),
                                               data.get("tags")))
                if parsed.path == "/api/note":
                    return self._send(get_note(data.get("id")))
                if parsed.path == "/api/remove":
                    return self._send(remove_note(data.get("id")))
                if parsed.path == "/api/search":
                    return self._send(search_notes(data.get("query")))
                if parsed.path == "/api/ask":
                    return self._send(ask_notes(data.get("query")))
                if parsed.path == "/api/check-update":
                    return self._send(updates.check_software_update())
                if parsed.path == "/api/download-update":
                    info = updates.check_software_update()
                    if not info["asset"]:
                        return self._send({"error": "no asset"}, status=400)
                    path = updates.download_update(info["asset"])
                    updates.open_path(os.path.dirname(path))
                    return self._send({"ok": True, "path": path,
                                       "latest": info["latest"]})
            except (ValueError, VaultError) as exc:
                return self._send({"error": str(exc)}, status=400)
            except Exception as exc:
                return self._send({"error": str(exc)}, status=500)
            return self._send({"error": "not found"}, status=404)

        def log_message(self, *args):
            pass

    srv = _Server(("127.0.0.1", port), Handler)
    srv.last_ping = time.time()
    return srv


def _browser_candidates():
    names = []
    if sys.platform.startswith("win"):
        roots = [os.environ.get("ProgramFiles(x86)", ""),
                 os.environ.get("ProgramFiles", ""),
                 os.environ.get("LOCALAPPDATA", "")]
        for root in roots:
            if root:
                names += [os.path.join(root, r"Microsoft\Edge\Application\msedge.exe"),
                          os.path.join(root, r"Google\Chrome\Application\chrome.exe")]
        names += ["msedge", "chrome"]
    elif sys.platform == "darwin":
        names += ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "microsoft-edge", "google-chrome"]
    else:
        names += ["microsoft-edge", "google-chrome", "google-chrome-stable",
                  "chromium", "chromium-browser", "brave-browser"]
    found = []
    for n in names:
        try:
            path = n if os.path.isfile(n) else shutil.which(n)
        except Exception:
            path = None
        if path and path not in found:
            found.append(path)
    return found


def _open_app_window(url):
    for exe in _browser_candidates():
        profile = Path.home() / ".cache" / "memory-vault" / "browser-profile"
        try:
            profile.mkdir(parents=True, exist_ok=True)
            return subprocess.Popen(
                [exe, f"--app={url}", "--window-size=1180,800",
                 f"--user-data-dir={profile}", "--no-first-run",
                 "--disable-extensions"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            continue
    return None


def main(argv=None):
    lang = detect_lang()
    srv = make_server(lang=lang)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        try:
            import webview  # optional: true native window when available
            webview.create_window(TITLE, url, width=1180, height=800,
                                  min_size=(860, 560))
            webview.start()
            return 0
        except ImportError:
            pass
        started = time.time()
        srv.last_ping = started
        proc = _open_app_window(url)
        if proc is None:
            webbrowser.open(url)
        # 不以浏览器子进程退出判关窗：profile 已被占用/二次启动时
        # Edge/Chrome 新进程会立刻交接退出，旧逻辑会随即关服务，
        # 窗口打开即失效。只看页面 ping；首次 ping 前给足冷启动时间。
        seen_ping = False
        while True:
            time.sleep(1)
            if srv.last_ping > started:
                seen_ping = True
            if seen_ping and time.time() - srv.last_ping > 25:
                break
            if not seen_ping and time.time() - started > 180:
                break
        return 0
    finally:
        srv.shutdown()
        srv.server_close()


def self_test():
    """Headless smoke test: page renders, state API answers; no GUI.

    Uses a throwaway vault so it never touches the user's real one.
    """
    global _vault_override
    import tempfile
    html = render_html()
    for token in ("nav_notes", "initbtn", "/api/import-files",
                  "/api/search", "/api/ask", "/api/check-update",
                  "redetect", "prefers-color-scheme", "dir"):
        assert token in html, token
    with tempfile.TemporaryDirectory() as tmp:
        _vault_override = os.path.join(tmp, "vault")
        try:
            assert state_payload()["vault"]["exists"] is False
            init_vault()
            add_note("Coffee", "Water at 92 degrees makes good coffee.")
            srv = make_server()
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            try:
                base = f"http://127.0.0.1:{srv.server_address[1]}"
                with urllib.request.urlopen(base + "/", timeout=10) as resp:
                    assert resp.status == 200
                    assert "Memory Vault" in resp.read().decode("utf-8")
                with urllib.request.urlopen(base + "/api/state",
                                            timeout=10) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                assert data["vault"]["exists"] and data["vault"]["notes"] == 1
            finally:
                srv.shutdown()
                srv.server_close()
        finally:
            _vault_override = None
    print("self-test ok: vault window page + state served")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
