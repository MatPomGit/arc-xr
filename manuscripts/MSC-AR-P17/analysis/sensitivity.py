"""Independent, higher-resolution conditional sensitivity for P17."""
from __future__ import annotations

import json
import math
import platform
import numpy as np
from planning import evaluate

__version__ = "1.0.0"
SEED = 171227
BATCH_REPEATS = 500
BATCHES = 2
RESAMPLES = 399


def wilson(successes, n):
    """95% Monte Carlo binomial interval, including at the endpoints."""
    if not 0 <= successes <= n or n < 1:
        raise ValueError("invalid binomial count")
    z = 1.959963984540054
    p = successes / n
    d = 1 + z*z/n
    center = (p + z*z/(2*n))/d
    half = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return [max(0., center-half), min(1., center+half)]


def combine(batches, repeats):
    summary = {}
    n = len(batches)*repeats
    for key in ("rejection", "negative_detection", "interval_coverage"):
        rates = [row[key]["rate"] for row in batches]
        count = sum(round(repeats*p) for p in rates)
        p = count/n
        summary[key] = {"count": count, "rate": p,
                        "mcse": math.sqrt(p*(1-p)/n),
                        "mc95_wilson": wilson(count, n),
                        "batch_rates": rates}
    return summary


def run(batch_repeats=BATCH_REPEATS, resamples=RESAMPLES):
    # Revisit adverse N=80 independently, and extend candidate N.
    scenarios = [("joint_adverse", n, .45, slope, .15, (4, 6))
                 for n in (80, 120, 160) for slope in (0., .3)]
    # One-factor sensitivity around E1.3 reference, same -3 pp contrast.
    scenarios += [("fewer_decisions", 80, .35, .3, .08, (4, 6)),
                  ("heterogeneity", 80, .35, .3, .15, (8, 12)),
                  ("baseline_error", 80, .45, .3, .08, (8, 12))]
    children = np.random.SeedSequence(SEED).spawn(len(scenarios))
    rows = []
    for (name, *params), child in zip(scenarios, children):
        batches = [evaluate(*params, np.random.default_rng(s), batch_repeats, resamples)
                   for s in child.spawn(BATCHES)]
        row = {key: batches[0][key] for key in (
            "recruited", "retained", "baseline_error", "slope", "participant_spread",
            "trials_per_person", "true_population_contrast")}
        row.update({"scenario": name, "summary": combine(batches, batch_repeats),
                    "batch_details": batches})
        rows.append(row)
    return {"status": "ASSUMPTION_CONDITIONAL_SENSITIVITY_ONLY",
            "version": __version__, "python": platform.python_version(),
            "numpy": np.__version__, "seed": SEED, "batches": BATCHES,
            "repeats_per_batch": batch_repeats, "bootstrap_resamples": resamples,
            "rows": rows}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
