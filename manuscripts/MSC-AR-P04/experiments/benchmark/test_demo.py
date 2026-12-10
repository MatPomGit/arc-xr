"""Exercise the same demo entry point as a user."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENTRY_POINT = Path(__file__).with_name("demo.py")


class DemoTests(unittest.TestCase):
    def test_runs_offline_and_reports_only_development_scenes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            summaries = []
            for name in ("first", "second"):
                dest = root / name
                result = subprocess.run(
                    [sys.executable, str(ENTRY_POINT), str(dest), "--seed", "31"],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                summary = json.loads(result.stdout)
                self.assertEqual(summary, json.loads((dest / "summary.json").read_text()))
                self.assertEqual(summary["scope"], "synthetic_technical_demo")
                self.assertEqual(summary["vlm_inference"], "NOT_RUN")
                self.assertEqual(summary["split"], "development")
                self.assertEqual(summary["scenes_scored"], 2)
                self.assertEqual(summary["prompts_scored"], 4)
                self.assertEqual(summary["accuracy"], 1.0)
                baseline = json.loads((dest / "geometry-baseline.json").read_text())
                self.assertEqual({row["scene"] for row in baseline["trials"]}, {"p00000", "p00001"})
                self.assertTrue((dest / "synthetic-scenes" / "p00000.png").is_file())
                summaries.append(summary)
            self.assertEqual(*summaries)

    def test_refuses_to_overwrite_an_existing_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp)
            sentinel = destination / "keep.txt"
            sentinel.write_text("unchanged", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ENTRY_POINT), str(destination)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("output already exists", result.stderr)
            self.assertEqual(list(destination.iterdir()), [sentinel])
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "unchanged")
