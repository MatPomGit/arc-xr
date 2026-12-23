"""Semantic regression checks for the MSC-AR-P27 exploratory replay."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import unittest

PAPER = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P27"
spec = importlib.util.spec_from_file_location("hud_replay", PAPER / "analysis/replay.py")
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)


class HUDReplayTests(unittest.TestCase):
    def test_expiry_boundary_and_recovery(self):
        inbox = [[(0, 1)], [], [], [], [(4, 1)]]
        self.assertEqual(replay.replay(inbox, 2), [1, 1, 1, 0, 1])
        self.assertEqual(replay.replay(inbox, None), [1] * 5)

    def test_older_arrival_cannot_replace_newer(self):
        inbox = [[], [(1, 1)], [(0, 0)]]
        self.assertEqual(replay.replay(inbox, 2), [0, 1, 1])
        self.assertEqual(replay.replay(inbox, None), [0, 1, 0])

    def test_initial_stale_packet_is_rejected(self):
        inbox = [[], [], [], [(0, 1)]]
        self.assertEqual(replay.replay(inbox, 2), [0, 0, 0, 0])
        self.assertEqual(replay.replay(inbox, None), [0, 0, 0, 1])

    def test_metric_decomposition(self):
        result = replay.metrics([0, 0, 1, 1], [1, 0, 0, 1])
        self.assertEqual(result["error"], 0.5)
        self.assertEqual(result["miss_given_needed"], 0.5)
        self.assertEqual(result["extra_given_not_needed"], 0.5)

    def test_full_report_and_controls(self):
        report = replay.run()
        # Canonicalize tuples to JSON arrays before comparing persisted output.
        self.assertEqual(json.loads(json.dumps(report)),
                         json.loads((PAPER / "results/replay.json").read_text()))
        self.assertEqual(len(report["scenario_profile_rows"]), 200)
        for row in report["scenario_profile_rows"]:
            if row["profile"] == "clean":
                self.assertEqual(row["baseline"]["error"], 0)
                self.assertEqual(row["watchdog"]["error"], 0)
            elif row["profile"] == "flip_only":
                self.assertEqual(row["baseline"], row["watchdog"])
        self.assertEqual(sum(report["primary_scenario_direction_counts"].values()), 40)


if __name__ == "__main__":
    unittest.main()
