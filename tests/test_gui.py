"""图形界面入口测试：窗口配置与按钮参数构造（不打开真窗口）。"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from memory_vault import gui  # noqa: E402

SAMPLE = {
    "path": "/tmp/example", "text": "hello 13812345678", "query": "yt-dlp",
    "app": "agent-guard", "chart": "top", "code_path": "README.md",
    "label": "test", "snapshot_id": "abc123", "command": "rm -rf /tmp/x",
    "parents": True, "mode": "placeholder", "map_out": "",
    "tool": "chat", "model": "deepseek-chat", "cost": "1.5",
    "daily": "20", "monthly": "300", "cpu": "i7-12700H", "gpu": "UHD 770",
    "wifi": "", "laptop": True, "out": "~/hackintosh-report",
    "use": "chinese", "ram": "16", "vram": "8", "tag": "qwen2.5:7b",
    "vault": "~/memory-vault", "import_path": "/tmp/note.md",
    "title": "标题", "content": "内容",
}


class GuiTest(unittest.TestCase):
    def test_window_config(self):
        self.assertTrue(gui.TITLE)
        self.assertTrue(gui.FIELDS)
        self.assertGreaterEqual(len(gui.ACTIONS), 2)
        self.assertEqual(len(gui.LANGS), 10)

    def test_every_button_builds_cli_argv(self):
        for action_id, _label, _confirm in gui.ACTIONS:
            if action_id in gui.SPECIAL_URLS:
                continue
            argv = gui.build_argv(action_id, dict(SAMPLE), "zh-CN")
            self.assertIsInstance(argv, list, action_id)
            self.assertTrue(argv, action_id)
            self.assertTrue(all(isinstance(x, str) for x in argv), action_id)

    def test_run_cli_captures_output(self):
        code, text = gui.run_cli(["--help"])
        self.assertEqual(code, 0)
        self.assertTrue(text.strip())


if __name__ == "__main__":
    unittest.main()
