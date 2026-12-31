import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from memory_vault.search import TFIDFIndex, chunk_note
from memory_vault.vault import Vault


class SearchTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.vault = Vault(Path(self.tmp.name) / "vault")
        self.vault.init()
        self.vault.add_note(
            "Coffee notes",
            "Pour-over coffee tastes best with water at 92 degrees Celsius.\n\n"
            "A medium grind, like sea salt, suits pour-over brewing.",
        )
        self.vault.add_note(
            "Kyoto plan",
            "Visit Fushimi Inari early in the morning to avoid crowds.\n\n"
            "The city bus day pass pays for itself after three rides.",
        )
        self.vault.add_note(
            "读书笔记",
            "把笔记存成本地 Markdown 文件，检索和问答都在本机完成，不联网。\n\n"
            "TF-IDF 加关键词检索，不需要大模型也能带出处回答。",
        )
        self.index = TFIDFIndex(self.vault.list_notes())

    def tearDown(self):
        self.tmp.cleanup()

    def test_english_search_ranks_relevant_note_first(self):
        results = self.index.search("coffee water temperature degrees")
        self.assertTrue(results)
        self.assertEqual(results[0].chunk.title, "Coffee notes")
        self.assertIn("92", results[0].snippet)

    def test_chinese_search_without_spaces(self):
        results = self.index.search("本地检索")
        self.assertTrue(results)
        self.assertEqual(results[0].chunk.title, "读书笔记")

    def test_citation_has_file_and_line(self):
        result = self.index.search("Fushimi Inari")[0]
        self.assertRegex(result.chunk.citation, r"\.md:\d+$")
        lines = Path(result.chunk.path).read_text(encoding="utf-8").splitlines()
        cited = lines[result.chunk.start_line - 1]
        self.assertIn("Fushimi", cited)

    def test_no_match_returns_empty(self):
        self.assertEqual(self.index.search("quantum entanglement zebra"), [])
        self.assertEqual(self.index.search(""), [])

    def test_ask_extracts_sentence_with_citation(self):
        answer = self.index.ask("What water temperature for pour-over coffee?")
        self.assertTrue(answer.found)
        sentence, chunk = answer.sentences[0]
        self.assertIn("92 degrees", sentence)
        self.assertEqual(chunk.title, "Coffee notes")

    def test_ask_chinese(self):
        answer = self.index.ask("笔记存在哪里，检索要联网吗？")
        self.assertTrue(answer.found)
        self.assertTrue(any("Markdown" in s for s, _ in answer.sentences))

    def test_ask_unknown_topic(self):
        answer = self.index.ask("How do I fix a bicycle chain?")
        self.assertFalse(answer.found)

    def test_chunk_line_numbers_skip_frontmatter(self):
        note = self.vault.get_note("coffee-notes")
        chunks = [c for c in chunk_note(note) if "92 degrees" in c.text]
        self.assertTrue(chunks)
        # Frontmatter occupies the first lines; body citations must be past it.
        self.assertGreater(chunks[0].start_line, 5)

    def test_top_k_respected(self):
        self.assertLessEqual(len(self.index.search("coffee", top_k=1)), 1)


if __name__ == "__main__":
    unittest.main()
