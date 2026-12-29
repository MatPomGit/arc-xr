"""Regression checks for PDF publication boundaries and canonical inventory."""
import hashlib
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_article_catalog import render_articles
from compile_manuscripts import compile_all, fresh_export_dir, main as compiler_main
from validate_pages import reviewed_pdf, valid_pdf_registry


class PdfCatalogTests(unittest.TestCase):
    def test_catalog_matches_committed_page(self):
        self.assertEqual(render_articles(ROOT), (ROOT / "site/articles.md").read_text(encoding="utf-8"))

    def test_export_cannot_target_site(self):
        with self.assertRaisesRegex(ValueError, "Export requires"):
            compile_all(ROOT, ROOT / "build/site")

    def test_export_chooses_distinct_new_build_children(self):
        with tempfile.TemporaryDirectory(prefix="arc xr space ") as tmp:
            root = Path(tmp).resolve()
            first = fresh_export_dir(root)
            second = fresh_export_dir(root)
            self.assertNotEqual(first, second)
            self.assertEqual(root / "build", first.parent)
            self.assertTrue(first.name.startswith("pdf-"))
            self.assertFalse(first.exists())

    def test_export_cli_uses_candidate_path(self):
        target = ROOT / "build" / "pdf-test-candidate"
        with patch("sys.argv", ["compile_manuscripts.py", "--export"]), \
             patch("compile_manuscripts.fresh_export_dir", return_value=target), \
             patch("compile_manuscripts.compile_all") as compile_mock:
            self.assertEqual(0, compiler_main())
            compile_mock.assert_called_once_with(pdf_dir=target)

    def test_export_cli_failure_propagates(self):
        with patch("sys.argv", ["compile_manuscripts.py", "--export"]), \
             patch("compile_manuscripts.compile_all", side_effect=ValueError("test failure")):
            self.assertEqual(1, compiler_main())

    def test_exact_hash_is_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pdf").mkdir()
            name = "pdf/MSC-TEST-P01.pdf"
            path = root / name
            path.write_bytes(b"%PDF-1.4 synthetic")
            policy = {"public_files": [name], "approved_pdf_sha256": {name: hashlib.sha256(path.read_bytes()).hexdigest()}}
            self.assertTrue(valid_pdf_registry(policy))
            self.assertTrue(reviewed_pdf(root, name, policy))
            path.write_bytes(b"%PDF-1.4 modified")
            self.assertFalse(reviewed_pdf(root, name, policy))
            self.assertFalse(valid_pdf_registry({"public_files": [name]}))


if __name__ == "__main__":
    unittest.main()
