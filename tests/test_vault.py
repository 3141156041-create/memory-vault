import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from memory_vault.vault import Vault, VaultError, parse_frontmatter, slugify


class VaultTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vault = Vault(self.root / "vault")

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_is_idempotent(self):
        self.assertTrue(self.vault.init(lang="zh"))
        self.assertFalse(self.vault.init(lang="zh"))
        self.assertEqual(self.vault.config()["lang"], "zh")
        self.assertTrue((self.root / "vault" / "notes").is_dir())

    def test_require_raises_before_init(self):
        with self.assertRaises(VaultError):
            self.vault.list_notes()

    def test_add_list_show_remove(self):
        self.vault.init()
        note = self.vault.add_note("First Note", "Hello local memory.", tags=["demo"])
        self.assertEqual(note.id, "first-note")
        self.assertEqual([n.id for n in self.vault.list_notes()], ["first-note"])
        self.assertEqual(self.vault.get_note("First Note").body, "Hello local memory.")
        self.assertEqual(self.vault.get_note("first-note").tags, ["demo"])
        self.assertIsNotNone(self.vault.remove_note("first-note"))
        self.assertEqual(self.vault.list_notes(), [])
        self.assertIsNone(self.vault.remove_note("first-note"))

    def test_path_traversal_id_rejected(self):
        self.vault.init()
        self.assertIsNone(self.vault.get_note("../secret"))
        self.assertIsNone(self.vault.get_note(".."))

    def test_import_txt_md_and_folder_with_dedupe(self):
        self.vault.init()
        src = self.root / "src"
        (src / "sub").mkdir(parents=True)
        (src / "a.md").write_text("# Alpha\n\nAlpha body about coffee.\n", encoding="utf-8")
        (src / "b.txt").write_text("Beta title line\n\nBeta body about travel.\n", encoding="utf-8")
        (src / "sub" / "c.md").write_text("# Gamma\n\nGamma body.\n", encoding="utf-8")
        (src / "ignore.png").write_bytes(b"\x89PNG")

        report = self.vault.import_paths([src], tags=["imported"])
        self.assertEqual(len(report.imported), 3)
        self.assertEqual(report.errors, [])
        titles = {n.title for n in self.vault.list_notes()}
        self.assertEqual(titles, {"Alpha", "Beta title line", "Gamma"})
        self.assertTrue(all("imported" in n.tags for n in self.vault.list_notes()))

        again = self.vault.import_paths([src])
        self.assertEqual(len(again.imported), 0)
        self.assertEqual(len(again.skipped), 3)  # idempotent re-import

    def test_import_errors_reported(self):
        self.vault.init()
        bad = self.root / "photo.png"
        bad.write_bytes(b"x")
        report = self.vault.import_paths([bad, self.root / "missing.md"])
        self.assertEqual(len(report.errors), 2)
        self.assertEqual({reason for _, reason in report.errors},
                         {"unsupported", "file_not_found"})

    def test_import_gb18030_chinese_txt(self):
        self.vault.init()
        path = self.root / "中文.txt"
        path.write_bytes("本地记忆库\n\n这是 GB 编码的笔记。".encode("gb18030"))
        report = self.vault.import_paths([path])
        self.assertEqual(len(report.imported), 1)
        self.assertIn("GB 编码", report.imported[0].body)

    def test_import_preserves_frontmatter_tags(self):
        self.vault.init()
        path = self.root / "tagged.md"
        path.write_text("---\ntitle: Tagged\ntags: [work, idea]\n---\n\nBody text.\n",
                        encoding="utf-8")
        note = self.vault.import_paths([path]).imported[0]
        self.assertEqual(note.title, "Tagged")
        self.assertEqual(note.tags, ["work", "idea"])

    def test_same_title_gets_unique_ids(self):
        self.vault.init()
        first = self.vault.add_note("Same", "one")
        second = self.vault.add_note("Same", "two")
        self.assertNotEqual(first.id, second.id)

    def test_stats(self):
        self.vault.init()
        self.vault.add_note("One", "12345", tags=["x"])
        self.vault.add_note("Two", "123", tags=["x", "y"])
        stats = self.vault.stats()
        self.assertEqual(stats["notes"], 2)
        self.assertEqual(stats["characters"], 8)
        self.assertEqual(stats["tags"], {"x": 2, "y": 1})


class HelpersTest(unittest.TestCase):
    def test_slugify_keeps_cjk(self):
        self.assertEqual(slugify("本地 记忆库!"), "本地-记忆库")
        self.assertTrue(slugify("!!!").startswith("note-"))

    def test_parse_frontmatter_line_numbers(self):
        meta, body, start = parse_frontmatter("---\ntitle: T\n---\n\nHello\n")
        self.assertEqual(meta["title"], "T")
        self.assertEqual(body.strip(), "Hello")
        self.assertEqual(start, 4)

    def test_parse_frontmatter_absent(self):
        meta, body, start = parse_frontmatter("plain text")
        self.assertEqual((meta, body, start), ({}, "plain text", 1))


if __name__ == "__main__":
    unittest.main()
