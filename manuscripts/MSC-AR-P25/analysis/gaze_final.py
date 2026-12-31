"""Frozen W03 synthetic benchmark. No participant records or empirical outcomes."""

from dataclasses import asdict, replace
import argparse
import csv
import gzip
import hashlib
import io
from itertools import product
import json
import math
from pathlib import Path
import platform
import re
import statistics
import subprocess
from typing import NamedTuple
import zlib

import gaze_adaptive as model

SEED = 251203
N = 1000
TRIALS = 20
THRESHOLD = 0.0  # chosen solely on W02 development data
DIAGNOSTIC_THRESHOLD = 1.0  # W02 post-hoc diagnostic fixed before W03
WEIGHTS = (0.25, 1.0, 4.0)
EXPECTED_GENERATOR = "c6c9341d35b328de114816b3f948ef9030f423bef072c31feb89a9064764eee1"
EXPECTED_QUALIFICATION = "3354ac9f5c2556dc85293a2d99aefd0dde2903481d702535b8f5c2aea673f61d"
DIRECTORY = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def grid():
    primary = [
        (f"M{i:02d}", "primary", model.Scenario(sigma=s, drift=d, missing=m, prevalence=p))
        for i, (s, d, m, p) in enumerate(product(
            (0.02, 0.08, 0.16), (-0.10, 0.0, 0.10), (0.0, 0.2), (0.2, 0.5, 0.8)
        ), 1)
    ]
    n = model.Scenario()
    stress = (
        ("four_regions", replace(n, regions=4)),
        ("four_regions_boundary", replace(n, regions=4, edge=True)),
        ("two_regions_boundary", replace(n, edge=True)),
        ("burst", replace(n, missing_mode="burst")),
        ("need_related", replace(n, missing_mode="need_related")),
        ("uninformative_quality", replace(n, quality_mode="uninformative")),
        ("overconfident", replace(n, sigma=0.16, drift=0.10, quality_mode="overconfident")),
        ("weak_cue", replace(n, cue_strength=0)),
        ("total_dropout", replace(n, missing=1.0)),
    )
    return primary + [(name, "stress", s) for name, s in stress]


class Counts(NamedTuple):
    need: int
    dropout: int
    outside: int
    region_error: int
    b_fp: int
    b_fn: int
    c0_fp: int
    c0_fn: int
    c1_fp: int
    c1_fn: int


def counts(session):
    if len(session) != TRIALS:
        raise ValueError("Unexpected session size")
    total = [0] * len(Counts._fields)
    for t in session:
        obs = t.observation
        _, b, c0 = model.policies(obs, THRESHOLD)
        _, b_check, c1 = model.policies(obs, DIAGNOSTIC_THRESHOLD)
        assert b == b_check and c1 <= c0 <= b
        total[0] += t.need
        total[1] += obs.unavailable == "dropout"
        total[2] += obs.unavailable == "outside"
        total[3] += obs.estimated is not None and obs.estimated != t.true_region
        for j, action in enumerate((b, c0, c1)):
            total[4 + 2*j] += action and not t.need
            total[5 + 2*j] += not action and t.need
    return Counts(*total)


def policy_totals(rows):
    if len(rows) < 2:
        raise ValueError("At least two independent sessions required")
    total = Counts(*(sum(column) for column in zip(*rows)))
    opportunities = len(rows)*TRIALS
    for r in rows:
        if any(not isinstance(v, int) or v < 0 for v in r):
            raise ValueError("Invalid count")
        if (r.need > TRIALS or r.dropout + r.outside + r.region_error > TRIALS
                or not r.b_fp >= r.c0_fp >= r.c1_fp
                or not r.b_fn <= r.c0_fn <= r.c1_fn <= r.need
                or r.b_fp > TRIALS-r.need):
            raise ValueError("Inconsistent row")
    out = {}
    for name, fp, fn in (
        ("A", 0, total.need), ("B", total.b_fp, total.b_fn),
        ("C0", total.c0_fp, total.c0_fn), ("C1_diagnostic", total.c1_fp, total.c1_fn),
    ):
        out[name] = {"fp": fp, "fn": fn, "prompts": fp+total.need-fn}
    return total, opportunities, out


def contrast(rows, reference, candidate, weight):
    pairs = {
        "B": ("b_fp", "b_fn"), "C0": ("c0_fp", "c0_fn"),
        "C1": ("c1_fp", "c1_fn"),
    }
    fp0, fn0 = pairs[reference]
    fp1, fn1 = pairs[candidate]
    lost = [getattr(r, fn1)-getattr(r, fn0) for r in rows]
    prevented = [getattr(r, fp0)-getattr(r, fp1) for r in rows]
    deltas = [(weight*l-p)/TRIALS for l, p in zip(lost, prevented)]
    mean, variance = statistics.mean(deltas), statistics.variance(deltas)
    se = math.sqrt(variance/len(rows))
    wl, wp = sum(lost), sum(prevented)
    numerator = weight*wl-wp
    assert wl >= 0 and wp >= 0
    assert math.isclose(mean, numerator/(len(rows)*TRIALS), abs_tol=1e-12)
    return {
        "lambda": weight, "delta": mean, "variance": variance, "mcse": se,
        "mc95": [mean-1.96*se, mean+1.96*se],
        "withheld_need": wl, "withheld_no_need": wp,
        "break_even_lambda": wp/wl if wl else None,
        "break_even_kind": "finite" if wl else ("all_costs" if wp else "no_withholding"),
        "reference": reference, "candidate": candidate,
        "direction": "candidate_better" if numerator < 0 else "candidate_worse" if numerator > 0 else "tie",
    }


def summarize(rows):
    total, opportunities, totals = policy_totals(rows)
    main = {str(w): contrast(rows, "B", "C0", w) for w in WEIGHTS}
    geometry = {str(w): contrast(rows, "C0", "C1", w) for w in WEIGHTS}
    return {
        "sessions": len(rows), "opportunities": opportunities, "need": total.need,
        "dropout": total.dropout, "outside": total.outside,
        "region_error": total.region_error, "policies": totals,
        "primary_and_sensitivity": main, "secondary_geometry": geometry,
        "precision_pass": main["1.0"]["mcse"] <= model.TARGET_MCSE,
    }


def run(audit_sha, output):
    if output.exists():
        raise FileExistsError("Use a new output directory; do not overwrite evidence")
    if SEED in (model.DEV_SEED, model.QUALIFICATION_SEED):
        raise RuntimeError("Seed must be disjoint")
    if sha(DIRECTORY/"gaze_adaptive.py") != EXPECTED_GENERATOR:
        raise RuntimeError("Generator changed after W02")
    if sha(DIRECTORY/"gaze_qualification.json") != EXPECTED_QUALIFICATION:
        raise RuntimeError("Qualification changed after W02")
    # Require the caller to identify the exact pre-run frozen commit.
    if not re.fullmatch(r"[a-f0-9]{40}", audit_sha):
        raise ValueError("Exact freeze commit required")
    actual_sha = subprocess.check_output(
        ["git", "-C", str(DIRECTORY), "rev-parse", "HEAD"], text=True
    ).strip()
    if actual_sha != audit_sha:
        raise RuntimeError("Run from the exact frozen checkout")
    for path in ("gaze_adaptive.py", "gaze_qualification.json", "gaze_final.py"):
        subprocess.run(["git", "-C", str(DIRECTORY), "diff", "--quiet", "HEAD", "--", path], check=True)

    raw = io.StringIO(newline="")
    writer = csv.writer(raw, lineterminator="\n")
    writer.writerow(("cell", "session", *Counts._fields))
    results = {}
    for name, family, scenario in grid():
        data = list(model.sessions(scenario, SEED, N, TRIALS))
        rows = [counts(session) for session in data]
        for i, row in enumerate(rows):
            writer.writerow((name, i, *row))
        summary = summarize(rows)
        # Second, previously qualified accounting path for the primary endpoint.
        check = model.score(data, THRESHOLD)
        assert math.isclose(check["delta"], summary["primary_and_sensitivity"]["1.0"]["delta"], abs_tol=1e-12)
        assert math.isclose(check["mcse"], summary["primary_and_sensitivity"]["1.0"]["mcse"], abs_tol=1e-12)
        assert check["policies"]["B"]["fp"] == summary["policies"]["B"]["fp"]
        assert check["policies"]["C"]["fn"] == summary["policies"]["C0"]["fn"]
        results[name] = {"family": family, "scenario": asdict(scenario), **summary}
    # Deterministic compressed synthetic sufficient statistics, not gaze traces.
    out = io.BytesIO()
    with gzip.GzipFile(fileobj=out, filename="", mode="wb", mtime=0) as archive:
        archive.write(raw.getvalue().encode("utf-8"))
    data = out.getvalue()
    report = {
        "status": "final_synthetic_simulation", "audit_sha": audit_sha,
        "python": platform.python_version(), "zlib": zlib.ZLIB_RUNTIME_VERSION,
        "generator_sha256": EXPECTED_GENERATOR,
        "runner_sha256": sha(Path(__file__)), "qualification_sha256": EXPECTED_QUALIFICATION,
        "root_seed": SEED, "sessions_per_cell": N, "opportunities_per_session": TRIALS,
        "primary_cells": 54, "stress_cells": 9, "threshold": THRESHOLD,
        "geometry_threshold": DIAGNOSTIC_THRESHOLD, "primary_lambda": 1.0,
        "target_mcse": model.TARGET_MCSE, "crosscheck_cells": len(results),
        "precision_pass_cells": sum(r["precision_pass"] for r in results.values()),
        "total_opportunities": sum(r["opportunities"] for r in results.values()),
        "archive_sha256": hashlib.sha256(data).hexdigest(),
        "archive_rows": len(results)*N, "cells": results,
    }
    output.mkdir(parents=True, exist_ok=False)
    (output/"gaze_final_sessions.csv.gz").write_bytes(data)
    (output/"gaze_final.json").write_bytes((json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+"\n").encode("utf-8"))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-sha", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    run(args.audit_sha, args.output)
