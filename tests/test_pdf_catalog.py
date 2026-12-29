"""Regression checks for PDF publication boundaries and canonical inventory."""
import hashlib
import json
from subprocess import CompletedProcess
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
            compile_mock.assert_called_once_with(pdf_dir=target, install=True)

    def test_export_cli_failure_propagates(self):
        with patch("sys.argv", ["compile_manuscripts.py", "--export"]), \
             patch("compile_manuscripts.compile_all", side_effect=ValueError("test failure")):
            self.assertEqual(1, compiler_main())

    def test_missing_pdfinfo_fails_before_compilation(self):
        with patch("compile_manuscripts.shutil.which",
                   side_effect=lambda name: None if name == "pdfinfo" else name), \
             patch("compile_manuscripts.subprocess.run") as run:
            with self.assertRaisesRegex(ValueError, r"pdfinfo \(Poppler\)"):
                compile_all(ROOT)
            run.assert_not_called()

    def fixture_local_build(self, root):
        (root / "program.json").write_text(json.dumps({"repository_full_name": "example/arc"}))
        for ident in ("MSC-TEST-P01", "MSC-TEST-P02", "MSC-TEST-P03"):
            folder = root / "manuscripts" / ident
            folder.mkdir(parents=True)
            (folder / "main.tex").write_text("test")
            (folder / f"{ident}.pdf").write_bytes(b"old")
            (folder / f"{ident}-v1.0.pdf").write_bytes(b"release")
        return {
            "MSC-TEST-P01": {"mode": "local", "repository": "example/arc"},
            "MSC-TEST-P02": {"mode": "local", "repository": "example/arc"},
            "MSC-TEST-P03": {"mode": "external", "repository": "external/arc"},
        }

    def run_local_build(self, root, owners, failed=None, invalid_pdf=None):
        def fake_latex(args, **kwargs):
            if args[0] == "latexmk":
                ident = Path(args[-1]).parent.name
                if ident == failed:
                    return CompletedProcess(args, 1, stdout="test failure")
                target = Path(next(a.split("=", 1)[1] for a in args if a.startswith("-outdir=")))
                self.assertIn(root / "build", target.parents)
                (target / "main.pdf").write_bytes(b"new")
                return CompletedProcess(args, 0, stdout="")
            self.assertEqual(args[0], "pdfinfo")
            return CompletedProcess(args, 0, stdout="Pages: 0" if Path(args[1]).parent.name == invalid_pdf else "Pages: 1")
        with patch("compile_manuscripts.shutil.which", return_value="present"), \
             patch("compile_manuscripts.read_paper",
                   side_effect=lambda folder: {"id": folder.name, "owner": owners[folder.name]}), \
             patch("compile_manuscripts.subprocess.run", side_effect=fake_latex):
            compile_all(root, fresh_export_dir(root), install=True)

    def test_local_export_replaces_only_local_canonical_pdfs(self):
        with tempfile.TemporaryDirectory(prefix="arc xr space ") as tmp:
            root = Path(tmp).resolve()
            owners = self.fixture_local_build(root)
            self.run_local_build(root, owners)
            for ident, owner in owners.items():
                folder = root / "manuscripts" / ident
                self.assertEqual((folder / f"{ident}.pdf").read_bytes(),
                                 b"new" if owner["mode"] == "local" else b"old")
                self.assertEqual((folder / f"{ident}-v1.0.pdf").read_bytes(), b"release")
            self.assertEqual([], list((root / "build").iterdir()))

    def test_compile_or_pdf_validation_failure_keeps_all_old_pdfs(self):
        for failure in ("latex", "pdf"):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory(prefix="arc xr space ") as tmp:
                root = Path(tmp).resolve()
                owners = self.fixture_local_build(root)
                with self.assertRaisesRegex(ValueError, "LaTeX failed|No valid PDF"):
                    self.run_local_build(root, owners,
                                         failed="MSC-TEST-P02" if failure == "latex" else None,
                                         invalid_pdf="MSC-TEST-P02" if failure == "pdf" else None)
                for ident in owners:
                    self.assertEqual((root / "manuscripts" / ident / f"{ident}.pdf").read_bytes(), b"old")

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
