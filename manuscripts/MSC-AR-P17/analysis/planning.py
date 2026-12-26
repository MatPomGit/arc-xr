"""Conditional Monte Carlo planning for P17, not empirical power.

Uniform synthetic uncertainty U; error probability p + slope*(U-.5) + b,
where b is an independent equiprobable participant intercept +/- spread.
The population contrast at 80% coverage is -0.1*slope. All parameters are
assumptions; the predictor is treated as fixed on an independent test set.
"""
from __future__ import annotations

import json
import platform
import numpy as np
from selective_risk import Decision, estimate, _rank

__version__ = "1.0.0"
SEED = 171226
REPEATS = 500
RESAMPLES = 199


def retained(n):
    if type(n) is not int or n < 20 or n % 20:
        raise ValueError("recruitment must be a positive multiple of 20")
    return n * 85 // 100


def contrasts(ranked, people, counts):
    """Vectorized equivalent of resampling whole persons and reranking copies."""
    index = {person: i for i, person in enumerate(people)}
    weights = counts[:, [index[row.person_id] for row in ranked]]
    errors = np.array([row.error for row in ranked], dtype=np.int32)
    cumulative = weights.cumsum(axis=1, dtype=np.int32)
    n = cumulative[:, -1]
    k = 4 * n // 5
    if np.any(k < 1):
        raise ValueError("too few decisions")
    # At a tied cutoff, copies of the same original decision have equal labels.
    accepted = np.diff(np.minimum(cumulative, k[:, None]), axis=1, prepend=0)
    return (accepted @ errors) / k - (weights @ errors) / n


def evaluate(n, baseline, slope, spread, trials, rng, repeats=REPEATS,
             resamples=RESAMPLES):
    """Estimate rejection, directional detection, CI coverage and precision."""
    if (repeats < 2 or resamples < 2 or not trials or min(trials) < 1
            or slope < 0 or spread < 0
            or baseline - slope / 2 - spread < 0
            or baseline + slope / 2 + spread > 1):
        raise ValueError("invalid scenario")
    people = [f"p{i:04d}" for i in range(retained(n))]
    m = len(people)
    truth = -slope / 10
    points, intervals, coverages = [], [], []
    for _ in range(repeats):
        sizes = rng.choice(trials, m)
        persons = np.repeat(np.arange(m), sizes)
        scores = rng.random(len(persons))
        offsets = rng.choice([-spread, spread], m)
        probs = baseline + slope * (scores - .5) + offsets[persons]
        labels = rng.binomial(1, probs)
        rows = [Decision(f"d{i:08d}", people[j], float(u), int(e))
                for i, (j, u, e) in enumerate(zip(persons, scores, labels))]
        ranked = _rank(rows)
        point = estimate(rows)
        counts = rng.multinomial(m, np.full(m, 1 / m), size=resamples)
        boot = contrasts(ranked, people, counts)
        lo, hi = np.quantile(boot, [.025, .975], method="linear")
        points.append(point.difference)
        coverages.append(point.coverage)
        intervals.append((lo, hi))
    lo, hi = np.asarray(intervals).T
    rejected = (lo > 0) | (hi < 0)
    negative = hi < 0
    covered = (lo <= truth) & (hi >= truth)

    def rate(x):
        p = float(np.mean(x))
        return {"rate": p, "mcse": float(np.sqrt(p * (1 - p) / repeats))}

    return {
        "recruited": n, "retained": m, "baseline_error": baseline,
        "slope": slope, "participant_spread": spread, "trials_per_person": list(trials),
        "true_population_contrast": truth, "mean_estimate": float(np.mean(points)),
        "bias": float(np.mean(points) - truth), "mean_actual_coverage": float(np.mean(coverages)),
        "rejection": rate(rejected), "negative_detection": rate(negative),
        "interval_coverage": rate(covered), "degenerate_interval_rate": float(np.mean(lo == hi)),
        "median_interval_halfwidth": float(np.median((hi - lo) / 2)),
        "p90_interval_halfwidth": float(np.quantile((hi - lo) / 2, .9)),
    }


def run(repeats=REPEATS, resamples=RESAMPLES):
    scenarios = [(n, .35, s, .08, (8, 12)) for n in (40, 80, 120)
                 for s in (0., .3, .5)]
    # Joint adverse assumption: fewer eligible decisions and greater heterogeneity.
    scenarios += [(80, .45, s, .15, (4, 6)) for s in (0., .3, .5)]
    children = np.random.SeedSequence(SEED).spawn(len(scenarios))
    rows = [evaluate(*scenario, np.random.default_rng(child), repeats, resamples)
            for scenario, child in zip(scenarios, children)]
    return {"status": "ASSUMPTION_CONDITIONAL_PLANNING_ONLY",
            "version": __version__, "python": platform.python_version(),
            "numpy": np.__version__, "seed": SEED, "repeats": repeats,
            "bootstrap_resamples": resamples, "attrition_assumption": .15,
            "alpha": .05, "target_power": .80, "pilot_separate": 20,
            "rows": rows}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
