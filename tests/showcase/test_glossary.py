"""Glossary checks (tools/showcase/showcase_glossary.py).

    python3 -m unittest tests.showcase.test_glossary
"""
import copy
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "showcase"))
import showcase_glossary as G  # noqa: E402


class GlossaryTests(unittest.TestCase):
    def setUp(self):
        self.cfg = yaml.safe_load(G.GLOSSARY.read_text(encoding="utf-8"))

    def broken(self, change):
        cfg = copy.deepcopy(self.cfg)
        change(cfg["terms"][0])
        return " ".join(G.problems(cfg))

    def test_data_is_clean(self):
        self.assertEqual(G.problems(self.cfg), [])
        self.assertEqual(len(self.cfg["terms"]), 30)

    def test_changed_quote_or_line_is_caught(self):
        self.assertIn("Russian quote", self.broken(lambda t: t["quotes"][0].update(ru="Магия доказана")))
        self.assertIn("Russian quote", self.broken(lambda t: t["quotes"][0].update(line=1)))
        self.assertIn("English quote", self.broken(lambda t: t["quotes"][0].update(en="Magic is proven")))
        self.assertIn("Russian quote", self.broken(lambda t: t["quotes"][0].update(ru="")))

    def test_misleading_cuts_are_caught(self):
        for ru in ("М", "агия является очень продвинутой наукой"):   # too short; starts inside a word
            self.assertIn("Russian quote", self.broken(lambda t: t["quotes"][0].update(ru=ru)))
        self.assertIn("Russian quote", self.broken(     # the source says "не имеет никакого отношения"
            lambda t: t["quotes"][4].update(ru="имеет никакого отношения к вопросам веры")))

    def test_negation_before_a_quotation_mark(self):
        for before in ('не ', 'не “', "doesn't ", 'cannot «'):
            self.assertTrue(G.NOT.search("текст " + before), before)
        self.assertFalse(G.NOT.search("вне “"))

    def test_links_and_fields_are_checked(self):
        self.assertIn("link no-such:9", self.broken(
            lambda t: t.update(differ_en="[x](no-such:9)", differ_ru="[x](no-such:9)")))
        self.assertIn("notes differ", self.broken(lambda t: t.update(differ_en="[x](exist:28)", differ_ru="[x](exist:26)")))
        self.assertIn("belongs in the note", self.broken(lambda t: t["world"][0].update(en="[x](exist:28)")))
        self.assertIn("unknown quote field", self.broken(lambda t: t["quotes"][0].update(speaker="castaneda")))

    def test_support_needs_a_publication(self):
        self.assertIn("needs a publication", self.broken(lambda t: t["world"][0].update(support="supported")))
        self.assertIn("support proven", self.broken(lambda t: t["world"][0].update(support="proven")))

    def test_health_statements_carry_the_warning(self):
        for lang, name in (("en", "GLOSSARY.md"), ("ru", "GLOSSARY.ru.md")):
            page = (ROOT / "guide" / name).read_text(encoding="utf-8")
            self.assertEqual(page.count(G.W[lang]["health"]), sum(bool(t.get("health")) for t in self.cfg["terms"]))


if __name__ == "__main__":
    unittest.main()
