import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from memory_vault.cli import main


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vault = str(self.root / "vault")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["--vault", self.vault, *args])
        return code, out.getvalue(), err.getvalue()

    def test_full_flow_chinese(self):
        code, out, _ = self.run_cli("--lang", "zh", "init")
        self.assertEqual(code, 0)
        self.assertIn("记忆库已创建", out)

        src = self.root / "note.md"
        src.write_text("# 咖啡笔记\n\n手冲咖啡水温九十二度最好。\n", encoding="utf-8")
        code, out, _ = self.run_cli("--lang", "zh", "import", str(src))
        self.assertEqual(code, 0)
        self.assertIn("导入 1 条", out)

        code, out, _ = self.run_cli("--lang", "zh", "search", "咖啡水温")
        self.assertEqual(code, 0)
        self.assertIn("咖啡笔记", out)
        self.assertIn("出处", out)

        code, out, _ = self.run_cli("--lang", "zh", "ask", "手冲咖啡水温多少度？")
        self.assertEqual(code, 0)
        self.assertIn("九十二度", out)
        self.assertIn("[1]", out)

        code, out, _ = self.run_cli("--lang", "zh", "list")
        self.assertIn("共 1 条笔记", out)

        code, out, _ = self.run_cli("--lang", "zh", "stats")
        self.assertIn("笔记数: 1", out)

    def test_add_show_remove(self):
        self.run_cli("init")
        code, out, _ = self.run_cli("add", "Idea", "A local second brain.", "--tags", "idea,demo")
        self.assertEqual(code, 0)
        self.assertIn("idea", out.lower())
        code, out, _ = self.run_cli("show", "idea")
        self.assertIn("A local second brain.", out)
        code, _, _ = self.run_cli("remove", "idea")
        self.assertEqual(code, 0)
        code, _, err = self.run_cli("show", "idea")
        self.assertEqual(code, 2)
        self.assertIn("not found", err)

    def test_json_output(self):
        self.run_cli("init")
        self.run_cli("add", "Coffee", "Water at 92 degrees for coffee.")
        code, out, _ = self.run_cli("search", "coffee", "--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data[0]["title"], "Coffee")
        self.assertIn("citation", data[0])

        code, out, _ = self.run_cli("ask", "coffee water degrees?", "--json")
        data = json.loads(out)
        self.assertTrue(data["answer"])

    def test_other_languages(self):
        code, out, _ = self.run_cli("--lang", "ja", "init")
        self.assertIn("ボールト", out)
        code, out, _ = self.run_cli("--lang", "ar", "list")
        self.assertIn("فارغة", out)
        code, out, _ = self.run_cli("--lang", "ru", "search", "ничего")
        self.assertIn("Нет результатов", out)

    def test_missing_vault_error(self):
        code, _, err = self.run_cli("list")
        self.assertEqual(code, 2)
        self.assertIn("init", err)

    def test_saved_language_used_by_default(self):
        self.run_cli("--lang", "fr", "init")
        code, out, _ = self.run_cli("list")  # no --lang: vault config wins
        self.assertEqual(code, 0)
        self.assertIn("coffre", out)


if __name__ == "__main__":
    unittest.main()
