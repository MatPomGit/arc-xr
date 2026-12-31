import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
import sys
import unittest
from dataclasses import replace

ANALYSIS = Path(__file__).resolve().parents[1] / 'manuscripts/MSC-AR-P25/analysis'
sys.path.insert(0, str(ANALYSIS))
try:
    import gaze_final
    from gaze_adaptive import (
        DEV_SEED, QUALIFICATION_SEED, Observation, Scenario, Trial,
        fit_threshold, missing_probability, policies, score, sessions,
    )
finally:
    sys.path.pop(0)


class TestGazeAdaptive(unittest.TestCase):
    def test_gate_off_matches_reactive_even_missing(self):
        for obs in (Observation(0, True, 1, 0.2),
                    Observation(0, True, None, None, "dropout"),
                    Observation(0, False, 1, 5.0)):
            a, b, c = policies(obs, None)
            self.assertFalse(a)
            self.assertEqual(b, c)

    def test_gate_requires_observation(self):
        self.assertEqual(policies(Observation(0, True, None, None, "outside"), 0), (False, True, False))
        self.assertEqual(policies(Observation(0, True, 0, 2), 1), (False, False, False))
        self.assertEqual(policies(Observation(0, True, 1, 1), 1), (False, True, True))

    def test_exact_cost_and_all_opportunities(self):
        rows = (
            Trial(Observation(0, True, 1, 2), True, 1),
            Trial(Observation(0, True, 1, 0.2), False, 0),
            Trial(Observation(0, True, None, None, "dropout"), True, 1),
            Trial(Observation(0, False, 1, 2), False, 0),
        )
        result = score([rows, rows], 1)
        self.assertEqual(result["opportunities"], 8)
        self.assertEqual(result["policies"]["A"]["fn"], 4)
        self.assertEqual(result["policies"]["B"]["fp"], 2)
        self.assertEqual(result["policies"]["C"]["fn"], 2)
        self.assertEqual(result["missing_need"], 2)
        self.assertEqual(result["withheld_need"], 2)
        self.assertEqual(result["withheld_no_need"], 2)
        self.assertEqual(result["break_even_lambda"], 1)
        self.assertEqual(result["delta"], 0)
        self.assertEqual(result["mcse"], 0)
        self.assertEqual(score([rows, rows], 1, 4)["delta"], 0.75)
        self.assertEqual(score([rows, rows], 1, 0.25)["delta"], -0.1875)

    def test_cost_delta_matches_policy_losses(self):
        data = list(sessions(Scenario(), QUALIFICATION_SEED, 30))
        for weight in (0.25, 1.0, 4.0):
            result = score(data, 0.5, weight)
            self.assertAlmostEqual(result["delta"], result["policies"]["C"]["loss"] - result["policies"]["B"]["loss"])
            self.assertEqual(result["opportunities"], 600)
            self.assertEqual(result["available"] + result["dropout"] + result["outside"], 600)
            self.assertEqual(result["withheld"], result["policies"]["B"]["prompts"] - result["policies"]["C"]["prompts"])
            self.assertLessEqual(result["region_errors"], result["available"])

    def test_label_permutation_does_not_change_decisions(self):
        data = list(sessions(Scenario(), DEV_SEED, 4))
        changed = [[replace(t, need=not t.need, true_region=1-t.true_region) for t in s] for s in data]
        original_score, changed_score = score(data, 1), score(changed, 1)
        for name in "ABC":
            self.assertEqual(original_score["policies"][name]["prompts"], changed_score["policies"][name]["prompts"])

    def test_no_prompts_at_infinity(self):
        data = list(sessions(Scenario(), DEV_SEED, 4))
        result = score(data, math.inf)
        self.assertEqual(result["policies"]["A"], result["policies"]["C"])

    def test_fixed_positive_gate_is_not_missing_only(self):
        data = list(sessions(Scenario(regions=4, edge=True), DEV_SEED, 40))
        c0, c1 = score(data, 0), score(data, 1)
        self.assertGreater(c1["withheld"], c0["withheld"])
        self.assertGreaterEqual(c1["withheld_need"], c0["withheld_need"])
        self.assertGreaterEqual(c1["withheld_no_need"], c0["withheld_no_need"])

    def test_seed_replay_and_separation(self):
        nominal = Scenario()
        self.assertEqual(list(sessions(nominal, DEV_SEED, 4)), list(sessions(nominal, DEV_SEED, 4)))
        self.assertNotEqual(list(sessions(nominal, DEV_SEED, 4)), list(sessions(nominal, QUALIFICATION_SEED, 4)))
        self.assertNotEqual(list(sessions(nominal, DEV_SEED, 4)), list(sessions(replace(nominal, drift=0.1), DEV_SEED, 4)))

    def test_missing_rate_expectation(self):
        for p_need in (0, 0.2, 0.5, 0.8, 1):
            s = Scenario(prevalence=p_need, missing_mode="need_related")
            p1, p0 = missing_probability(s, True, False), missing_probability(s, False, False)
            self.assertAlmostEqual(p_need*p1 + (1-p_need)*p0, s.missing)
        s = Scenario(missing_mode="burst")
        self.assertAlmostEqual(s.missing*missing_probability(s, False, True) + (1-s.missing)*missing_probability(s, False, False), s.missing)

    def test_complete_dropout(self):
        data = list(sessions(Scenario(missing=1), DEV_SEED, 3))
        result = score(data, 0)
        self.assertEqual(result["dropout"], 60)
        self.assertEqual(result["available"], 0)
        self.assertEqual(result["policies"]["A"], result["policies"]["C"])

    def test_development_selection_is_reproducible(self):
        data = list(sessions(Scenario(), DEV_SEED, 12))
        a, b = fit_threshold(data)
        self.assertEqual((a, b), fit_threshold(data))
        self.assertAlmostEqual(score(data, a)["policies"]["C"]["loss"], min(row["loss"] for row in b))

    def test_report_shape_and_source_hash(self):
        report = json.loads((ANALYSIS / "gaze_qualification.json").read_text())
        self.assertEqual(report["status"], "synthetic_development_qualification_only")
        self.assertIsNone(report["final_seed"])
        self.assertEqual(report["final_simulation"], "NOT_RUN")
        self.assertEqual(report["seeds"], {"development": DEV_SEED, "qualification": QUALIFICATION_SEED})
        self.assertEqual(report["source_sha256"], hashlib.sha256((ANALYSIS / "gaze_adaptive.py").read_bytes()).hexdigest())
        self.assertEqual(len(report["profiles"]), 14)
        self.assertEqual(report["threshold"], min(report["development_threshold_grid"], key=lambda r: r["loss"])["threshold"])

    def test_report_cost_decomposition(self):
        report = json.loads((ANALYSIS / "gaze_qualification.json").read_text())
        for profile in report["profiles"].values():
            r = profile["primary"]
            n = r["opportunities"]
            self.assertEqual(n, 400 * 20)
            self.assertEqual(r["withheld_need"] + r["withheld_no_need"], r["withheld"])
            self.assertAlmostEqual(r["delta"], (r["withheld_need"] - r["withheld_no_need"]) / n)
            for w, alt in profile["cost_sensitivity"].items():
                self.assertAlmostEqual(alt["delta"], (float(w) * r["withheld_need"] - r["withheld_no_need"]) / n)
            self.assertEqual(r["available"] + r["dropout"] + r["outside"], n)
            d = profile["posthoc_geometry_diagnostic"]
            self.assertAlmostEqual(d["C1_minus_C0"], (d["additional_withheld_need"] - d["additional_withheld_no_need"]) / n)

    def test_reject_invalid_settings(self):
        for kwargs in ({"sigma": 0}, {"missing": 1.1}, {"prevalence": -1}, {"regions": 3},
                       {"quality_mode": "oracle"}, {"drift": math.nan}):
            with self.assertRaises(ValueError):
                Scenario(**kwargs)
        with self.assertRaises(ValueError):
            Observation(0, True, 1, None)
        with self.assertRaises(ValueError):
            Observation(0, True, 1, 1, "unknown")
        with self.assertRaises(ValueError):
            policies(Observation(0, True, 1, 1), -0.1)
        t = Trial(Observation(0, True, 1, 1), True, 1)
        with self.assertRaises(ValueError):
            score([(t,), (t, t)], 1)
        with self.assertRaises(ValueError):
            score([], 1)
        with self.assertRaises(ValueError):
            list(sessions(Scenario(), DEV_SEED, 1))


class TestFrozenGrid(unittest.TestCase):
    def test_grid_size_unique_and_seed_disjoint(self):
        cells = gaze_final.grid()
        self.assertEqual(len(cells), 63)
        self.assertEqual(sum(f == "primary" for _, f, _ in cells), 54)
        self.assertEqual(len({name for name, _, _ in cells}), 63)
        self.assertEqual(len({scenario for _, _, scenario in cells}), 63)
        self.assertNotIn(gaze_final.SEED, (DEV_SEED, QUALIFICATION_SEED))
        self.assertEqual(gaze_final.THRESHOLD, 0)
        self.assertEqual(gaze_final.N, 1000)

    def test_frozen_generator_and_qualification_hashes(self):
        self.assertEqual(gaze_final.sha(ANALYSIS / "gaze_adaptive.py"), gaze_final.EXPECTED_GENERATOR)
        self.assertEqual(gaze_final.sha(ANALYSIS / "gaze_qualification.json"), gaze_final.EXPECTED_QUALIFICATION)

    def test_exact_frozen_accounting(self):
        batch = (
            Trial(Observation(0, True, 1, 2), True, 1),
            Trial(Observation(0, True, 1, 0.2), False, 0),
            Trial(Observation(0, True, None, None, "dropout"), True, 1),
            Trial(Observation(0, False, 1, 2), False, 0),
        ) * 5
        row = gaze_final.counts(batch)
        self.assertEqual(row, gaze_final.Counts(10, 5, 0, 10, 5, 0, 5, 5, 0, 5))
        result = gaze_final.summarize([row, row])
        self.assertEqual(result["opportunities"], 40)
        self.assertEqual(result["primary_and_sensitivity"]["1.0"]["delta"], 0.25)
        self.assertEqual(result["secondary_geometry"]["1.0"]["delta"], -0.25)
        self.assertEqual(result["primary_and_sensitivity"]["1.0"]["mcse"], 0)
        self.assertEqual(result["secondary_geometry"]["1.0"]["break_even_kind"], "all_costs")

    def test_no_withholding_boundary(self):
        r = gaze_final.Counts(10, 0, 0, 0, 2, 3, 2, 3, 2, 3)
        result = gaze_final.summarize([r, r])
        self.assertIsNone(result["primary_and_sensitivity"]["1.0"]["break_even_lambda"])
        self.assertEqual(result["primary_and_sensitivity"]["1.0"]["break_even_kind"], "no_withholding")
        self.assertTrue(result["precision_pass"])

    def test_invalid_frozen_counts_refused(self):
        r = gaze_final.Counts(10, 19, 2, 0, 2, 3, 2, 3, 2, 3)
        with self.assertRaises(ValueError):
            gaze_final.summarize([r, r])


class TestFinalArchive(unittest.TestCase):
    def test_exact_frozen_reaggregation(self):
        report = json.loads((ANALYSIS / "gaze_final.json").read_text())
        archive = ANALYSIS / "gaze_final_sessions.csv.gz"
        self.assertEqual(report["audit_sha"], "9eb878106322a0a54b8e4a4702116c96eaa02c8e")
        self.assertEqual(report["archive_sha256"], hashlib.sha256(archive.read_bytes()).hexdigest())
        self.assertEqual(report["runner_sha256"], hashlib.sha256((ANALYSIS / "gaze_final.py").read_bytes()).hexdigest())
        self.assertEqual(report["generator_sha256"], hashlib.sha256((ANALYSIS / "gaze_adaptive.py").read_bytes()).hexdigest())
        with gzip.open(archive, "rt", encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            rows = {}
            for raw in reader:
                cell = raw.pop("cell")
                session = int(raw.pop("session"))
                group = rows.setdefault(cell, [])
                self.assertEqual(session, len(group))
                group.append({key: int(value) for key, value in raw.items()})
        self.assertEqual(set(rows), set(report["cells"]))
        self.assertEqual(len(rows), 63)
        self.assertEqual(sum(map(len, rows.values())), report["archive_rows"])
        self.assertEqual(report["total_opportunities"], 1_260_000)

        for cell, group in rows.items():
            n = len(group)
            self.assertEqual(n, 1000)
            r = report["cells"][cell]
            self.assertEqual(r["sessions"], n)
            self.assertEqual(r["opportunities"], n*20)
            totals = {key: sum(row[key] for row in group) for key in group[0]}
            for key in ("need", "dropout", "outside", "region_error"):
                self.assertEqual(r[key], totals[key])
            for label, fp, fn in (
                ("A", 0, totals["need"]),
                ("B", totals["b_fp"], totals["b_fn"]),
                ("C0", totals["c0_fp"], totals["c0_fn"]),
                ("C1_diagnostic", totals["c1_fp"], totals["c1_fn"]),
            ):
                self.assertEqual(r["policies"][label], {
                    "fp": fp, "fn": fn, "prompts": fp+totals["need"]-fn,
                })
            for report_key, base, candidate in (
                ("primary_and_sensitivity", "b", "c0"),
                ("secondary_geometry", "c0", "c1"),
            ):
                # Use integer fourths of cost and exact raw moments; independent
                # of the runner's floating-point statistics.variance path.
                lost = [row[candidate+"_fn"] - row[base+"_fn"] for row in group]
                prevented = [row[base+"_fp"] - row[candidate+"_fp"] for row in group]
                for weight_key, weight4 in (("0.25", 1), ("1.0", 4), ("4.0", 16)):
                    values = [weight4*a-4*b for a,b in zip(lost, prevented)]
                    first, second = sum(values), sum(v*v for v in values)
                    mean = first/(n*80)
                    variance = (n*second-first*first)/(n*(n-1)*80**2)
                    observed = r[report_key][weight_key]
                    self.assertAlmostEqual(observed["delta"], mean, places=14)
                    self.assertAlmostEqual(observed["variance"], variance, places=14)
                    self.assertAlmostEqual(observed["mcse"], math.sqrt(variance/n), places=14)
                    self.assertEqual(observed["withheld_need"], sum(lost))
                    self.assertEqual(observed["withheld_no_need"], sum(prevented))
        self.assertEqual(report["precision_pass_cells"], 63)


if __name__ == "__main__":
    unittest.main()
