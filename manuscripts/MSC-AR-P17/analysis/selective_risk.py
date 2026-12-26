"""Development estimator for MSC-AR-P17 (fixed coverage 80%).

Only qualified decisions with independently established binary error labels
are accepted. The caller must enforce test-set independence and label eligibility.
"""
from __future__ import annotations

import math
import random
from collections import Counter
from statistics import quantiles
from typing import Iterable, NamedTuple

__version__ = "1.0.0"


class Decision(NamedTuple):
    decision_id: str
    person_id: str
    uncertainty: float
    error: int


class Estimate(NamedTuple):
    n: int
    k: int
    coverage: float
    selected_risk: float
    random_risk: float
    difference: float


def _rank(decisions: Iterable[Decision]) -> list[Decision]:
    rows = list(decisions)
    if len(rows) < 2:
        raise ValueError("at least two qualified decisions are required")
    ids = set()
    for row in rows:
        if not isinstance(row.decision_id, str) or not row.decision_id.strip():
            raise ValueError("nonempty decision identifier required")
        if not isinstance(row.person_id, str) or not row.person_id.strip():
            raise ValueError("nonempty participant identifier required")
        if row.decision_id in ids:
            raise ValueError("decision identifiers must be unique")
        ids.add(row.decision_id)
        if not math.isfinite(row.uncertainty):
            raise ValueError("uncertainty must be finite")
        if row.error not in (0, 1):
            raise ValueError("error labels must be binary")
    return sorted(rows, key=lambda row: (row.uncertainty, row.decision_id))


def _estimate(ranked: list[Decision], weights: Counter[str]) -> Estimate:
    # Each participant copy contributes every original decision once.
    # Copies of the same decision are consecutive in the ranking; their
    # identical labels make explicit copy-number tie keys unnecessary.
    n = sum(weights[row.person_id] for row in ranked)
    if n < 2:
        raise ValueError("at least two qualified decisions are required")
    k = 4 * n // 5
    remaining = k
    selected_errors = total_errors = 0
    for row in ranked:
        count = weights[row.person_id]
        total_errors += count * row.error
        accepted = min(count, remaining)
        selected_errors += accepted * row.error
        remaining -= accepted
    selected_risk, random_risk = selected_errors / k, total_errors / n
    return Estimate(n, k, k / n, selected_risk, random_risk,
                    selected_risk - random_risk)


def estimate(decisions: Iterable[Decision]) -> Estimate:
    """Compare selective risk with expected random risk at identical coverage."""
    ranked = _rank(decisions)
    return _estimate(ranked, Counter({row.person_id: 1 for row in ranked}))


def bootstrap_differences(decisions: Iterable[Decision], *, resamples: int,
                          seed: int) -> list[float]:
    """Resample participants with replacement and recompute n, k and risk."""
    if type(resamples) is not int or resamples < 2:
        raise ValueError("at least two bootstrap replicates are required")
    if type(seed) is not int:
        raise ValueError("an explicit integer seed is required")
    ranked = _rank(decisions)
    people = sorted({row.person_id for row in ranked})
    if len(people) < 2:
        raise ValueError("at least two participants are required")
    rng = random.Random(seed)
    return [_estimate(ranked, Counter(rng.choices(people, k=len(people)))).difference
            for _ in range(resamples)]


def percentile_interval(decisions: Iterable[Decision], *, resamples: int,
                        seed: int) -> tuple[float, float]:
    """Candidate two-sided 95% percentile interval; coverage needs simulation."""
    values = bootstrap_differences(decisions, resamples=resamples, seed=seed)
    cuts = quantiles(values, n=40, method="inclusive")
    return cuts[0], cuts[-1]
