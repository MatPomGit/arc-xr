"""Exact balanced binary control sequences; no human or XR data."""
from itertools import combinations
from fractions import Fraction
import json
from pathlib import Path

def enumerate_balanced(n):
    if n < 2 or n % 2:
        raise ValueError("positive even number of events required")
    fixed = set(range(n // 2))
    counts = {}
    for ones in combinations(range(n), n // 2):
        matches = n - len(fixed.symmetric_difference(ones))
        counts[matches] = counts.get(matches, 0) + 1
    total = sum(counts.values())
    mean = sum(Fraction(matches * freq, n * total) for matches, freq in counts.items())
    tail = sum(Fraction(freq, total) for matches, freq in counts.items() if 4 * matches >= 3 * n)
    return {"events": n, "replays": total, "match_counts": counts,
            "mean_agreement": str(mean), "pr_agreement_at_least_075": str(tail),
            "pr_exact_match": str(Fraction(counts[n], total))}

def report():
    return {"evidence": "exact synthetic event enumeration, no participants",
            "results": [enumerate_balanced(n) for n in (4, 8, 12, 16)]}

if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True))
