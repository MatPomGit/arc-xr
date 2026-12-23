"""Scenario sensitivity for the paired P18 acceptance discrimination contrast.

Synthetic probabilities are assumptions, not participant measurements.
Run with NumPy 2.3.5: python planning.py
"""
from __future__ import annotations

import json
import numpy as np

SEED = 181223
REPEATS = 1000
BOOTSTRAP = 399
TRIALS_PER_CELL = 12


def contrast(counts: np.ndarray, trials: int) -> np.ndarray:
    """Cells are baseline correct, baseline incorrect, explanation correct, explanation incorrect."""
    values = np.asarray(counts)
    if values.shape[-1] != 4 or trials <= 0 or np.any(values < 0) or np.any(values > trials):
        raise ValueError("invalid trial counts")
    return (values[..., 2] - values[..., 3] - values[..., 0] + values[..., 1]) / trials


def retained(n: int) -> int:
    """Conservative equal retention in AB and BA, each rounded down."""
    if n < 20 or n % 20:
        raise ValueError("recruitment must be a positive multiple of 20")
    return 2 * (n // 2 * 85 // 100)


def evaluate(n: int, effect: float, halfwidth: float, rng: np.random.Generator,
             repeats: int = REPEATS, resamples: int = BOOTSTRAP) -> dict:
    k = retained(n)
    common = rng.uniform(-0.1, 0.1, (repeats, k))
    individual = rng.uniform(-halfwidth, halfwidth, (repeats, k))
    p = np.stack((.72 + common, .42 + common,
                  .72 + common + (effect + individual) / 2,
                  .42 + common - (effect + individual) / 2), axis=-1)
    if np.any((p < 0) | (p > 1)):
        raise ValueError("invalid scenario probabilities")
    data = contrast(rng.binomial(TRIALS_PER_CELL, p), TRIALS_PER_CELL)
    point = data.mean(axis=1)
    lower = []
    upper = []
    t_lower = []
    t_upper = []
    # Bootstrap persons, not individual recommendations; chunk memory use.
    for block in np.array_split(data, max(1, (repeats + 19) // 20)):
        # First and second halves represent the two sequences, resampled separately.
        half = k // 2
        a = rng.integers(half, size=(len(block), resamples, half))
        b = rng.integers(half, k, size=(len(block), resamples, half))
        xa = np.take_along_axis(block[:, None, :], a, axis=2)
        xb = np.take_along_axis(block[:, None, :], b, axis=2)
        boot_mean = (xa.mean(axis=2) + xb.mean(axis=2)) / 2
        limits = np.quantile(boot_mean, [.025, .975], axis=1)
        lower.extend(limits[0])
        upper.extend(limits[1])
        center = block.mean(axis=1)
        se = np.sqrt((block[:, :half].var(axis=1, ddof=1)
                      + block[:, half:].var(axis=1, ddof=1)) / (4 * half))
        boot_se = np.sqrt((xa.var(axis=2, ddof=1) + xb.var(axis=2, ddof=1)) / (4 * half))
        degenerate = (se == 0) | np.any(boot_se == 0, axis=1)
        statistic = np.divide(boot_mean - center[:, None], boot_se,
                              out=np.zeros_like(boot_mean), where=boot_se > 0)
        tq = np.quantile(statistic, [.025, .975], axis=1)
        # Entire theoretical contrast range for degenerate bootstrap.
        t_lower.extend(np.where(degenerate, -2, center - tq[1] * se))
        t_upper.extend(np.where(degenerate, 2, center - tq[0] * se))
    lo, hi = np.array(lower), np.array(upper)
    student_lo, student_hi = np.asarray(t_lower), np.asarray(t_upper)
    detected = (lo > 0) | (hi < 0)
    t_detected = (student_lo > 0) | (student_hi < 0)
    return {
        "recruited": n, "retained": k, "assumed_effect": effect,
        "individual_effect_halfwidth": halfwidth,
        "mean_contrast": float(point.mean()),
        "rejection_rate": float(detected.mean()),
        "positive_detection_rate": float((lo > 0).mean()),
        "coverage": float(((lo <= effect) & (hi >= effect)).mean()),
        "median_interval_halfwidth": float(np.median((hi - lo) / 2)),
        "monte_carlo_se_rejection": float(np.sqrt(detected.mean() * (1 - detected.mean()) / repeats)),
        "studentized_rejection_rate": float(t_detected.mean()),
        "studentized_positive_detection_rate": float((student_lo > 0).mean()),
        "studentized_coverage": float(((student_lo <= effect) & (student_hi >= effect)).mean()),
        "studentized_median_interval_halfwidth": float(np.median((student_hi - student_lo) / 2)),
        "studentized_monte_carlo_se_rejection": float(np.sqrt(t_detected.mean() * (1 - t_detected.mean()) / repeats)),
    }


def run() -> dict:
    seq = np.random.SeedSequence(SEED)
    scenarios = [(n, effect, halfwidth) for n in range(20, 121, 20)
                 for effect in (0.0, .10) for halfwidth in (.05, .15)]
    rows = [evaluate(*parameters, np.random.default_rng(child))
            for parameters, child in zip(scenarios, seq.spawn(len(scenarios)))]
    return {"status": "ASSUMPTION_CONDITIONAL_PLANNING_ONLY",
            "numpy_version": np.__version__, "seed": SEED, "repeats": REPEATS,
            "bootstrap_resamples": BOOTSTRAP, "trials_per_cell": TRIALS_PER_CELL,
            "attrition_assumption": .15, "baseline_correct_accept": .72,
            "baseline_incorrect_accept": .42, "rows": rows}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
