"""Fail-closed public Pages source and editorial-leak regression tests."""
from __future__ import annotations
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from verify_site_output import validate as validate_output
SPEC = importlib.util.spec_from_file_location("arc_xr_pages", ROOT / "scripts/validate_pages.py")
validator = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(validator)


class PagesPolicyTests(unittest.TestCase):
    def fixture(self, tmp: str) -> Path:
        target = Path(tmp) / "xr"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(
            ".git", ".venv", "__pycache__", "build"))
        return target

    def test_curated_site_passes(self):
        self.assertEqual([], validator.check_pages(ROOT))
        approved = json.loads((ROOT / "config/pages-policy.json").read_text(encoding="utf-8"))["public_files"]
        lines = json.loads((ROOT / "config/research-lines.json").read_text(encoding="utf-8"))["lines"]
        self.assertLessEqual({"index.md", "articles.md"} | {line["id"] + ".md" for line in lines}, set(approved))

    def test_output_requires_new_approved_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "config").mkdir()
            (root / "config/pages-policy.json").write_text(json.dumps({
                "public_files": ["index.md", "additional.md"]}))
            output = root / "build/site"
            output.mkdir(parents=True)
            (output / "index.html").write_text("<html>Index</html>")
            self.assertIn("Brak wygenerowanej strony: additional.md", validate_output(output, root))
            (output / "additional").mkdir()
            (output / "additional/index.html").write_text("<html>New page</html>")
            self.assertEqual([], validate_output(output, root))

    def test_output_rejects_editorial_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "config").mkdir()
            (root / "config/pages-policy.json").write_text(json.dumps({"public_files": ["index.md"]}))
            output = root / "build/site"
            output.mkdir(parents=True)
            page = output / "index.html"
            for sample in ("<p>Uwagi <b>redakcyjne</b>: popraw tekst</p>",
                           "<p>Uwagi redak<b>cyjne</b>: popraw tekst</p>",
                           "<p>Ag<span>ent</span> AI: popraw tekst</p>",
                           "<p>Uwagi redak<!-- hidden -->cyjne: popraw tekst</p>",
                           "<!-- Notes for the author: revise -->",
                           "<p>Agent AI: zaktualizuj stronę</p>",
                           '<img alt="Dla autora: popraw opis">'):
                with self.subTest(sample=sample):
                    page.write_text(sample, encoding="utf-8")
                    self.assertIn("Niedozwolona treść wynikowa: index.html", validate_output(output, root))
            page.write_text('<input placeholder="Szukaj"><p>Badania nad agentami AI.</p>', encoding="utf-8")
            self.assertEqual([], validate_output(output, root))

    def test_internal_docs_source_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "mkdocs.yml"
            p.write_text(p.read_text().replace("docs_dir: site", "docs_dir: docs"))
            self.assertTrue(any("isolated docs_dir/site" in e for e in validator.check_pages(root)))

    def test_unlisted_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/notes.md").write_text("Research notes", encoding="utf-8")
            self.assertIn("PAGES NOT APPROVED: notes.md", validator.check_pages(root))

    def test_agent_instruction_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text("Agent: wykonaj ten kod", encoding="utf-8")
            self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))

    def test_editorial_note_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text("Uwagi redakcyjne: napisz dalej", encoding="utf-8")
            self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))

    def test_editorial_and_agent_notes_rejected_including_comments(self):
        samples = (
            "Uwagi edytorskie: skrócić opis",
            "Notatka dla właściciela: popraw tekst",
            "Dla autora: uzupełnij opis",
            "Agent AI: zaktualizuj stronę",
            "Prompt dla agentów: opracuj opis",
            "<!-- Komentarz dla redaktora: zmień tytuł -->",
            "<!-- Notes for the author: revise this -->",
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            page = root / "site/index.md"
            for sample in samples:
                with self.subTest(sample=sample):
                    page.write_text(sample, encoding="utf-8")
                    self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))
            page.write_text("Badania nad współpracą człowieka z agentami AI oraz adaptacją komunikacji.", encoding="utf-8")
            self.assertEqual([], validator.check_pages(root))

    def test_public_internal_link_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text("[protokół](../manuscripts/MSC-AR-P01/README.md)", encoding="utf-8")
            self.assertIn("PAGES INTERNAL REFERENCE: index.md", validator.check_pages(root))

    def test_contributing_disallowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "config/pages-policy.json"
            data = json.loads(p.read_text())
            data["public_files"].append("CONTRIBUTING.md")
            p.write_text(json.dumps(data))
            self.assertIn("PAGES POLICY: unsafe public file allowlist", validator.check_pages(root))

    def test_symlink_to_private_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/raw.md").symlink_to(root / "AGENTS.md")
            self.assertIn("PAGES SYMLINK: raw.md", validator.check_pages(root))

    def test_unreviewed_plugin_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "mkdocs.yml"
            p.write_text(p.read_text() + "\nplugins: [search]\n")
            self.assertIn("PAGES CONFIG: unreviewed or duplicate config key", validator.check_pages(root))

    def test_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "config/pages-policy.json"
            data = json.loads(p.read_text())
            data["public_files"].append("../docs/index.md")
            p.write_text(json.dumps(data))
            self.assertIn("PAGES POLICY: unsafe public file allowlist", validator.check_pages(root))

    def test_manual_pages_deployment_requires_approval(self):
        path = ROOT / ".github/workflows/pages-publish.yml"
        workflow = path.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("\n  push:", workflow)
        self.assertNotIn("\n  pull_request:", workflow)
        self.assertIn("inputs.publication_authorized == true", workflow)
        self.assertIn("github.ref == 'refs/heads/main'", workflow)
        self.assertIn("scripts/verify_site_output.py build/site", workflow)

    def test_private_key_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text(
                "-----BEGIN OPENSSH PRIVATE KEY-----", encoding="utf-8")
            self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))

    def test_never_auto_deploy(self):
        workflow = ROOT / ".github/workflows/quality.yml"
        text = workflow.read_text(encoding="utf-8")
        self.assertNotIn("actions/deploy-pages", text)
        self.assertNotIn("actions/upload-pages-artifact", text)
        self.assertNotIn("pages: write", text)


if __name__ == "__main__":
    unittest.main()
