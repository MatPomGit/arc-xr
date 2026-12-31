"""ARC-XR E4.0 regression tests: 27 prospective papers and provenance.

These are structural checks. They do not certify a clinical protocol or evidence.
"""
from __future__ import annotations
import json
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
MANUSCRIPTS=ROOT/"manuscripts"
MANIFEST=json.loads((ROOT/"migration/provenance/source-manifest-v1.json").read_text(encoding="utf-8"))
PAPERS=MANIFEST["papers"]
LITERATURE=json.loads((MANUSCRIPTS/"literature"/"prior_art_sources.json").read_text(encoding="utf-8"))["references"]

class XRResearchProtocolTest(unittest.TestCase):
    def test_registry_and_structure(self):
        self.assertTrue(PAPERS)
        self.assertEqual(len({p["id"] for p in PAPERS}),len(PAPERS))
        self.assertEqual(len({p["folder"] for p in PAPERS}),len(PAPERS))

    def test_manuscript_structure_and_references(self):
        for tex in sorted(MANUSCRIPTS.glob("MSC-*/main.tex")):
            with self.subTest(id=tex.parent.name):
                source=tex.read_text(encoding="utf-8")
                versions=re.findall(r"\\date\{(?:Wersja|Version|Concept draft, version) ([^,}]+)",source)
                # The imported APA manuscript has no version declaration; do not invent one.
                if tex.parent.name != "MSC-ADHD-P04":
                    self.assertEqual(len(versions), 1, "Expected one manuscript version")
                for version in versions:
                    self.assertRegex(version,r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
                # TeX compilation checks nested inputs, syntax and bibliography.
                # Inline citations must reference existing keys, not a fixed count.
                if r"\begin{thebibliography}" in source:
                    keys=re.findall(r"\\bibitem(?:\[[^]]*\])?\{([^}]+)\}",source)
                    self.assertEqual(len(keys),len(set(keys)))
                    cited={key.strip() for group in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}",source)
                           for key in group.split(",")}
                    self.assertLessEqual(cited,set(keys))
                for bib in re.findall(r"\\addbibresource\{([^}]+)\}",source):
                    self.assertTrue((tex.parent/bib).is_file())

    def test_pinned_scientific_source_and_nonpromotion(self):
        for p in PAPERS:
            with self.subTest(id=p["id"]):
                if p["local_draft_role"]=="cross_program_companion_plan":
                    self.assertEqual(p["owner_programme"],"external")
                    for key in ("source_repository","source_path","source_sha","source_url"):
                        self.assertIsNone(p[key])
                else:
                    self.assertEqual(p["owner_programme"],"arc-xr")
                    self.assertRegex(p["source_sha"],r"^[0-9a-f]{40}$")
                    url=f"https://github.com/{p['source_repository']}/blob/{p['source_sha']}/{p['source_path']}"
                    self.assertEqual(p["source_url"],url)
                self.assertEqual(p["local_draft"],f"manuscripts/{p['folder']}/main.tex")
                self.assertTrue((ROOT/p["local_draft"]).is_file())
                self.assertIn(p["local_draft_role"],("core_research_plan","unapproved_concept_plan","cross_program_companion_plan"))
                self.assertNotEqual(p["scientific_status"],"PUBLISHED")
        cross=next(p for p in PAPERS if p["id"]=="MSC-ADHD-P04")
        self.assertEqual(cross["owner_programme"],"external")
        self.assertIsNone(cross["source_repository"])
        self.assertEqual(cross["local_draft_role"],"cross_program_companion_plan")

    def test_prior_art_matrix_complete(self):
        self.assertTrue(LITERATURE)
        for ref in LITERATURE.values():
            self.assertTrue(ref["title"] and ref["scope"])
            self.assertTrue(ref["url"].startswith("https://"))
        matrix=(MANUSCRIPTS/"literature"/"novelty_matrix.md").read_text(encoding="utf-8")
        rows=re.findall(r"^\| \[(MSC-[A-Z0-9]+-P\d+)\]",matrix,flags=re.MULTILINE)
        self.assertEqual(len(rows),len(set(rows)))
        # Historical coverage is a minimum, not a ceiling for new work.
        self.assertLessEqual({p["id"] for p in PAPERS},set(rows))

    def test_public_pages_not_contaminated(self):
        self.assertTrue((ROOT/"site"/"index.md").exists())
        self.assertFalse((ROOT/".github"/"workflows"/"publish-pages.yml").exists())
        self.assertFalse((ROOT/".github"/"workflows"/"deploy-pages.yml").exists())

if __name__=="__main__":
    unittest.main()
