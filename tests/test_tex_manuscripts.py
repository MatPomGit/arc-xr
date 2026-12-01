"""Validate current manuscript coverage and basic LaTeX structure."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class TeXManuscriptTests(unittest.TestCase):
    def test_registered_manuscript_coverage(self):
        records = [json.loads(p.read_text(encoding="utf-8"))
                   for p in (ROOT / "manuscripts").glob("MSC-*/paper.json")]
        expected = {p["manuscript"]["path"] for p in records if p["owner"]["mode"] == "local"}
        # Existing external companion drafts are not canonical local manuscripts.
        history = json.loads((ROOT / "migration/arc-v2-pilot-map.json").read_text())
        expected.update(r["to"] for r in history["records"] if r["ownership"] == "external_companion")
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / "manuscripts").glob("MSC-*/main.tex")}
        self.assertTrue(expected)
        self.assertEqual(actual, expected)
        seen_titles = set()
        for relative in sorted(expected):
            tex = ROOT / relative
            with self.subTest(paper=tex.parent.name):
                self.assertTrue(tex.is_file())
                self.assertFalse(tex.is_symlink())
                self.assertTrue((tex.parent / "README.md").is_file())
                body = tex.read_text(encoding="utf-8")
                self.assertIn(r"\documentclass", body)
                self.assertEqual(body.count(r"\begin{document}"), 1)
                self.assertEqual(body.count(r"\end{document}"), 1)
                match = re.search(r"\\title(?:\[[^]]*\])?\{([^}]+)\}", body)
                self.assertIsNotNone(match)
                self.assertTrue(match.group(1).strip())
                self.assertNotIn(match.group(1), seen_titles)
                seen_titles.add(match.group(1))

    def test_core_protocols_and_public_pages_remain_separate(self):
        from sys import path
        path.insert(0, str(ROOT / "scripts"))
        from validate_repository import state_ids
        identifiers, count = state_ids((ROOT / "PROJECT_STATE.yaml").read_text())
        self.assertEqual(len(set(identifiers)), count)
        for identifier in identifiers:
            self.assertTrue((ROOT / "manuscripts" / ("MSC-AR-" + identifier) / "protocol/README.md").is_file())
        policy = json.loads((ROOT / "config/pages-policy.json").read_text(encoding="utf-8"))
        self.assertEqual(policy["source_dir"], "site")
        self.assertNotIn("manuscripts", policy["public_files"])

if __name__ == "__main__":
    unittest.main()
