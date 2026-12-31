"""Regression tests for active publication progress without historical freezing."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_v3_metadata import validate_historical_identity, validate_progress
from article_metadata import read_paper


class PublicationProgressTests(unittest.TestCase):
    def test_ordinary_stages_do_not_require_editorial_receipts(self):
        for stage in ("concept", "protocol", "preregistered", "collection", "analysis", "draft", "archived", "withdrawn"):
            validate_progress({"id": "MSC-TEST-P01", "publication_stage": stage, "stage_evidence": None})

    def test_editorial_stages_require_matching_evidence(self):
        for stage, kind in (("submitted", "submission_receipt"), ("accepted", "editorial_decision"), ("published", "publication_record")):
            record = {"id": "MSC-TEST-P01", "publication_stage": stage, "stage_evidence": None,
                      "doi": "10.1234/example", "publication_url": None}
            with self.assertRaises(AssertionError):
                validate_progress(record)
            record["stage_evidence"] = {"kind": "wrong"}
            with self.assertRaises(AssertionError):
                validate_progress(record)
            record["stage_evidence"] = {"kind": kind, "sha256": "a" * 64, "checked_on": "2026-01-01"}
            validate_progress(record)
            if stage == "published":
                record["doi"] = None
                with self.assertRaises(AssertionError):
                    validate_progress(record)

    def test_published_reference_syntax(self):
        record = {"id": "MSC-TEST-P01", "publication_stage": "published",
                  "stage_evidence": {"kind": "publication_record"}}
        for doi, url in ((" ", None), ("invalid", None), (None, " "),
                         (None, "https://"), (None, "file:///tmp/paper"),
                         (None, "https://user@example.org/paper"),
                         (None, "https://example.org:99999/paper"),
                         ("invalid", "https://example.org/paper")):
            with self.subTest(doi=doi, url=url), self.assertRaises(AssertionError):
                validate_progress(dict(record, doi=doi, publication_url=url))
        for doi, url in (("10.1234/example", None), (None, "https://example.org/paper")):
            validate_progress(dict(record, doi=doi, publication_url=url))

class CanonicalOwnershipTests(unittest.TestCase):
    def test_only_confirmed_p04_transition_is_permitted(self):
        root = Path(__file__).resolve().parents[1]
        history = json.loads((root / "migration/provenance/papers-v2.json").read_text(encoding="utf-8"))["papers"]
        old = next(p for p in history if p["id"] == "MSC-ADHD-P04")
        current = read_paper(root / "manuscripts/MSC-ADHD-P04")
        validate_historical_identity(current, old)
        self.assertEqual(current["publication_stage"], old["publication_stage"])
        self.assertEqual(current["research_state"], old["research_state"])
        for key, value in (
            ("owner", old["owner"]),
            ("relation", "related"),
            ("public_listing", True),
            ("manuscript", None),
            ("study_plan", None),
        ):
            with self.subTest(key=key), self.assertRaises(AssertionError):
                validate_historical_identity(dict(current, **{key: value}), old)
        other = next(p for p in history if p["id"] == "MSC-AR-P01")
        modified = copy.deepcopy(other)
        modified["owner"]["repository"] = "Other/arc-xr"
        with self.assertRaises(AssertionError):
            validate_historical_identity(modified, other)
