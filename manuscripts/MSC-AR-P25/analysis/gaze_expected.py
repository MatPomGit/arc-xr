"""Post-hoc analytic check of C0 minus B in the frozen primary grid.

No simulation, seed changes, or artifact writes. The cue and unavailable
observation are conditionally independent given D in these scenarios.
"""
import json
import math
from fractions import Fraction
from pathlib import Path


def phi_integral(z):
    """Primitive of standard normal CDF; retain tiny negative-tail values."""
    return z * (0.5 * math.erfc(-z / math.sqrt(2))) + math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


def unavailable(sigma, drift, dropout, regions=2, trials=20):
    """Average P(dropout or out-of-screen) over the frozen interior positions."""
    s = 0.0
    for t in range(1, trials + 1):
        shift = drift * t / trials
        for multiplier in (0.75, 1.25):
            noise = sigma * multiplier
            for k in range(regions):
                lo, hi = (k + 0.2) / regions, (k + 0.8) / regions
                left = phi_integral((-lo - shift) / noise) - phi_integral((-hi - shift) / noise)
                right = phi_integral((hi + shift - 1) / noise) - phi_integral((lo + shift - 1) / noise)
                s += noise * (left + right) / (hi - lo)
    outside = s / (trials * 2 * regions)
    return dropout + (1 - dropout) * outside


def cost_factor(p, weight):
    """Exact decimal arithmetic for the model's zero boundaries."""
    p, weight = Fraction(str(p)), Fraction(str(weight))
    return Fraction(4, 5) * weight * p - Fraction(1, 5) * (1 - p)


def check(report):
    """No tuning: compare exact expectation to archived Monte Carlo summaries."""
    primary = {k: v for k, v in report["cells"].items() if v["family"] == "primary"}
    assert len(primary) == 54
    rows = {}
    for key, cell in primary.items():
        s = cell["scenario"]
        assert s["regions"] == 2 and not s["edge"] and s["missing_mode"] == "independent"
        assert s["cue_strength"] == 0.6
        u = unavailable(s["sigma"], s["drift"], s["missing"])
        rows[key] = {"u": u, "contrasts": {}}
        for weight, observed in cell["primary_and_sensitivity"].items():
            f = cost_factor(s["prevalence"], weight)
            expected = float(f) * u
            inside = observed["mc95"][0] <= expected <= observed["mc95"][1]
            rows[key]["contrasts"][weight] = {
                "expected": expected,
                "observed": observed["delta"],
                "in_mc95": inside,
                "sign": (f > 0) - (f < 0),
            }
    summary = {}
    for weight in ("0.25", "1.0", "4.0"):
        contrasts = [r["contrasts"][weight] for r in rows.values()]
        summary[weight] = {
            "expected_negative_zero_positive": [sum(r["sign"] == x for r in contrasts) for x in (-1, 0, 1)],
            "expected_in_descriptive_mc95": sum(r["in_mc95"] for r in contrasts),
            "max_abs_mc_deviation": max(abs(r["observed"] - r["expected"]) for r in contrasts),
        }
    return {"primary_cells": len(rows), "nominal": rows["M29"], "summary": summary}


if __name__ == "__main__":
    report = json.loads(Path(__file__).with_name("gaze_final.json").read_text())
    print(json.dumps(check(report), indent=2, sort_keys=True))
