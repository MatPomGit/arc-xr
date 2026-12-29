"""Validate current manuscript coverage and basic LaTeX structure."""
from pathlib import Path
import json
import unittest
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from article_metadata import read_paper

ROOT = Path(__file__).resolve().parents[1]

class TeXManuscriptTests(unittest.TestCase):
    def test_registered_manuscript_coverage(self):
        records = [read_paper(p.parent) for p in (ROOT / "manuscripts").glob("MSC-*/article.yaml")]
        expected = {p["manuscript"]["path"] for p in records if p["owner"]["mode"] == "local"}
        # Existing external companion drafts are not canonical local manuscripts.
        history = json.loads((ROOT / "migration/arc-v2-pilot-map.json").read_text())
        expected.update(r["to"] for r in history["records"] if r["ownership"] == "external_companion")
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / "manuscripts").glob("MSC-*/main.tex")}
        self.assertTrue(expected)
        self.assertEqual(actual, expected)
        for relative in sorted(expected):
            tex = ROOT / relative
            with self.subTest(paper=tex.parent.name):
                self.assertTrue(tex.is_file())
                self.assertFalse(tex.is_symlink())
                self.assertTrue((tex.parent / "article.yaml").is_file())
                # The LaTeX workflow validates syntax, nested inputs and PDF output.


if __name__ == "__main__":
    unittest.main()
