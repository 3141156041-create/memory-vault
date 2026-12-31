import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from memory_vault.i18n import LANGS, MESSAGES, normalize_lang, t
from memory_vault.tokenizer import tokenize


class TokenizerTest(unittest.TestCase):
    def test_english_words_and_stopwords(self):
        self.assertEqual(tokenize("The quick brown fox"), ["quick", "brown", "fox"])

    def test_chinese_unigrams_and_bigrams(self):
        tokens = tokenize("记忆库")
        self.assertIn("记", tokens)
        self.assertIn("记忆", tokens)
        self.assertIn("忆库", tokens)

    def test_mixed_cjk_and_latin(self):
        tokens = tokenize("用Python写检索")
        self.assertIn("python", tokens)
        self.assertIn("检索", tokens)

    def test_russian_and_arabic_words(self):
        self.assertIn("память", tokenize("Локальная память"))
        self.assertIn("الذاكرة", tokenize("خزنة الذاكرة"))

    def test_numbers_kept(self):
        self.assertIn("92", tokenize("water at 92 degrees"))


class I18nTest(unittest.TestCase):
    def test_ten_languages(self):
        self.assertEqual(
            set(LANGS), {"zh", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"}
        )

    def test_key_parity_across_languages(self):
        reference = set(MESSAGES["en"])
        for lang in LANGS:
            self.assertEqual(set(MESSAGES[lang]), reference, f"key mismatch: {lang}")
            for value in MESSAGES[lang].values():
                self.assertTrue(value.strip(), f"empty string in {lang}")

    def test_normalize_aliases(self):
        self.assertEqual(normalize_lang("zh-CN"), "zh")
        self.assertEqual(normalize_lang("pt_BR"), "pt")
        self.assertEqual(normalize_lang("中文"), "zh")
        self.assertEqual(normalize_lang("xx"), "en")
        self.assertEqual(normalize_lang(None), "en")

    def test_format_placeholders(self):
        self.assertIn("3", t("zh", "notes_header", count=3, path="/tmp/v"))
        self.assertIn("/tmp/v", t("ar", "initialized", path="/tmp/v"))


if __name__ == "__main__":
    unittest.main()
