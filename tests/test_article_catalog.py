"""Kontrola kompletności opisów publikacji na publicznej stronie ARC-XR."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
import json
CATEGORIES = [line["id"] for line in json.loads((ROOT / "config/research-lines.json").read_text())["lines"]]

class ArticlesCatalogTests(unittest.TestCase):
    def test_articles_and_stages(self):
        seen = set()
        for category in CATEGORIES:
            page = (ROOT / "site" / (category + ".md")).read_text(encoding="utf-8")
            self.assertIn("## Planowane manuskrypty", page)
            self.assertIn("## Koncepcje badawcze", page)
            items = re.findall(
                r"^### ([^\n]+)\n\n(.+?)(?=\n\n(?:### |## |\[Wszystkie)|\Z)",
                page, flags=re.MULTILINE | re.DOTALL
            )
            self.assertEqual(len(items), len(re.findall(r"^### ", page, re.MULTILINE)), category)
            for title, summary in items:
                self.assertNotIn(title, seen)
                seen.add(title)
                self.assertTrue(summary.strip())
                self.assertNotRegex(summary, r"MSC-[A-Z0-9]+-[PRS]\d+|slot-\d+")
        self.assertTrue(seen)

    def test_catalog_navigation(self):
        index = (ROOT / "site/articles.md").read_text(encoding="utf-8")
        home = (ROOT / "site/index.md").read_text(encoding="utf-8")
        count = sum(len(re.findall(r"^### ", (ROOT / "site" / (category + ".md")).read_text(), re.MULTILINE)) for category in CATEGORIES)
        self.assertIn(f"{count} tematów", index)
        self.assertIn("articles.md", home)
        for category in CATEGORIES:
            self.assertIn("](" + category + ".md)", index)

if __name__ == "__main__":
    unittest.main()
