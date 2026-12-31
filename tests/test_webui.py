"""Clean window + online update tests (mocked network, temp vault)."""
import io
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.request
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from memory_vault import updates, webui  # noqa: E402
from memory_vault.app_html import UI  # noqa: E402
from memory_vault.cli import main as cli_main  # noqa: E402

ASSETS = [
    {"name": "memory-vault-windows.exe",
     "browser_download_url": "https://example.com/w.exe"},
    {"name": "memory-vault-macos.zip",
     "browser_download_url": "https://example.com/m.zip"},
    {"name": "memory-vault-linux",
     "browser_download_url": "https://example.com/l"},
]


class WebuiTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        webui._vault_override = os.path.join(self.tmp.name, "vault")

    def tearDown(self):
        webui._vault_override = None
        self.tmp.cleanup()

    def test_render_clean_window_10_langs(self):
        html = webui.render_html()
        for token in ("记忆库", "一键初始化", "/api/import-files",
                      "/api/search", "/api/ask", "/api/check-update",
                      "prefers-color-scheme", "#f5f5f7", "bicon"):
            self.assertIn(token, html)
        for token in ("linear-gradient", "backdrop-filter",
                      "App Store"):
            self.assertNotIn(token, html)
        self.assertEqual(set(UI), {"zh-CN", "en", "ja", "ko", "es",
                                   "fr", "de", "pt", "ru", "ar"})
        key_sets = {frozenset(v) for v in UI.values()}
        self.assertEqual(len(key_sets), 1)
        self.assertIn('lang === "ar" ? "rtl"', html)

    def test_auto_detect_init_import_search_ask(self):
        state = webui.state_payload()
        self.assertFalse(state["vault"]["exists"])
        self.assertTrue(webui.init_vault()["created"])
        self.assertFalse(webui.init_vault()["created"])  # idempotent
        report = webui.import_files([
            {"name": "coffee.md",
             "content": "# 咖啡笔记\n\n手冲咖啡水温九十二度最好。\n"},
            {"name": "dup.md",
             "content": "# 咖啡笔记\n\n手冲咖啡水温九十二度最好。\n"},
            {"name": "bad.pdf", "content": "x"},
        ])
        self.assertEqual((report["imported"], report["skipped"],
                          report["errors"]), (1, 1, 1))
        webui.add_note("旅行", "去大理看洱海，住三天。", tags="旅行,云南")
        state = webui.state_payload()
        self.assertTrue(state["vault"]["exists"])
        self.assertEqual(state["vault"]["notes"], 2)
        self.assertGreater(state["vault"]["characters"], 0)
        results = webui.search_notes("咖啡水温")["results"]
        self.assertTrue(results)
        self.assertIn("citation", results[0])
        answer = webui.ask_notes("手冲咖啡水温多少度？")["answer"]
        self.assertTrue(answer)
        self.assertIn("九十二度", answer[0]["sentence"])
        self.assertIn(":", answer[0]["citation"])
        note_id = state["vault"]["notes_list"][0]["id"]
        self.assertTrue(webui.get_note(note_id)["body"])
        self.assertTrue(webui.remove_note(note_id)["ok"])

    def test_import_path(self):
        webui.init_vault()
        src = Path(self.tmp.name) / "note.txt"
        src.write_text("本地路径导入测试内容。", encoding="utf-8")
        report = webui.import_path(str(src))
        self.assertEqual(report["imported"], 1)

    def test_server_serves_page_state_and_apis(self):
        webui.init_vault()
        webui.add_note("Coffee", "Water at 92 degrees for coffee.")
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=5) as r:
                self.assertEqual(r.status, 200)
                self.assertIn("Memory Vault", r.read().decode("utf-8"))
            with urllib.request.urlopen(base + "/api/state", timeout=5) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertEqual(data["vault"]["notes"], 1)
            req = urllib.request.Request(
                base + "/api/search",
                data=json.dumps({"query": "coffee"}).encode("utf-8"),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=5) as r:
                self.assertTrue(json.loads(r.read())["results"])
            with urllib.request.urlopen(base + "/__ping", timeout=5) as r:
                self.assertEqual(r.read(), b"ok")
        finally:
            srv.shutdown()
            srv.server_close()

    def test_self_test(self):
        self.assertEqual(webui.self_test(), 0)


class UpdatesTest(unittest.TestCase):
    def test_pick_asset_per_os(self):
        self.assertEqual(updates.pick_asset(ASSETS, "Windows")["name"],
                         "memory-vault-windows.exe")
        self.assertEqual(updates.pick_asset(ASSETS, "Darwin")["name"],
                         "memory-vault-macos.zip")
        self.assertEqual(updates.pick_asset(ASSETS, "Linux")["name"],
                         "memory-vault-linux")
        self.assertIsNone(updates.pick_asset([], "Linux"))
        self.assertTrue(updates.is_newer("v9.9.9"))
        self.assertFalse(updates.is_newer("v0.0.1"))

    def test_check_update_mocked_and_offline(self):
        payload = {"tag_name": "v9.9.9", "html_url": "https://example.com",
                   "assets": ASSETS}
        with mock.patch.object(updates, "_fetch_json",
                               return_value=payload):
            info = updates.check_software_update()
        self.assertTrue(info["update"])
        self.assertEqual(info["latest"], "9.9.9")
        self.assertIsNotNone(info["asset"])
        with mock.patch.object(updates, "_fetch_json",
                               side_effect=OSError("offline")):
            info = updates.check_software_update()
        self.assertFalse(info["update"])
        self.assertIn("offline", info["error"])

    def test_cli_update_check_mocked(self):
        info = {"current": "0.3.0", "latest": "9.9.9", "update": True,
                "url": "https://example.com", "asset": ASSETS[0],
                "error": ""}
        out = io.StringIO()
        with mock.patch.object(updates, "check_software_update",
                               return_value=info), redirect_stdout(out):
            code = cli_main(["--lang", "zh", "update", "--check"])
        self.assertEqual(code, 0)
        self.assertIn("9.9.9", out.getvalue())


if __name__ == "__main__":
    unittest.main()
