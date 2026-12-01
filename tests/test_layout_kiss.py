from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class LayoutTests(unittest.TestCase):
    def test_layout(self):
        # Additional directories are allowed; public and private roots remain isolated.
        self.assertTrue((ROOT / "site/index.md").is_file())
        self.assertIn("site_dir: build/site", (ROOT / "mkdocs.yml").read_text())
        self.assertTrue((ROOT / "migration/arc-v2-pilot-map.json").is_file())

if __name__ == "__main__":
    unittest.main()
