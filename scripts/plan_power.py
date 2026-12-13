"""Planning sensitivity for continuous t-test contrasts, not empirical power."""
from __future__ import annotations

import argparse
import json
import math
from decimal import Decimal
from scipy.stats import nct, t


def retained(n: int, attrition: float, design: str) -> int:
    if type(n) is not int or n < 2:
        raise ValueError("n must be an integer >= 2")
    if not math.isfinite(attrition) or not 0 <= attrition < 1:
        raise ValueError("attrition must be in [0, 1)")
    if design not in ("paired", "parallel"):
        raise ValueError("unknown design")
    if design == "parallel" and n % 2:
        raise ValueError("parallel recruitment must be balanced")
    arms = 2 if design == "parallel" else 1
    return arms * int(Decimal(n // arms) * (1 - Decimal(str(attrition))))


def power(n: int, effect: float, design: str, *, attrition: float = .15,
          alpha: float = .05) -> float:
    """Two-sided noncentral t power; n is total recruitment, excluding pilot.

    effect is d_z for paired differences, or pooled-SD d for parallel arms.
    Attrition is a deterministic planning assumption, not missing-data correction.
    """
    if not math.isfinite(effect) or effect <= 0 or not 0 < alpha < 1:
        raise ValueError("invalid effect or alpha")
    k = retained(n, attrition, design)
    df = k - (1 if design == "paired" else 2)
    if df < 1 or (design == "parallel" and k < 4):
        return 0.0
    noncentrality = effect * math.sqrt(k if design == "paired" else k / 4)
    critical = t.ppf(1 - alpha / 2, df)
    return float(nct.cdf(-critical, df, noncentrality)
                 + nct.sf(critical, df, noncentrality))


def minimum_n(effect: float, design: str, *, attrition: float = .15,
              alpha: float = .05, target: float = .8, step: int = 20,
              max_n: int = 100000) -> int:
    if type(step) is not int or step < 20 or step % 20:
        raise ValueError("step must be a positive multiple of 20")
    if not 0 < target < 1:
        raise ValueError("invalid target power")
    for n in range(step, max_n + 1, step):
        if power(n, effect, design, attrition=attrition, alpha=alpha) >= target:
            return n
    raise ValueError("target not attained within max_n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--effect", type=float, nargs="+", default=[.3, .4, .5])
    parser.add_argument("--attrition", type=float, default=.15)
    parser.add_argument("--alpha", type=float, default=.05)
    parser.add_argument("--target", type=float, default=.8)
    args = parser.parse_args()
    rows = []
    for effect in args.effect:
        for design in ("paired", "parallel"):
            n = minimum_n(effect, design, attrition=args.attrition,
                          alpha=args.alpha, target=args.target)
            rows.append(dict(effect=effect, design=design, recruited=n,
                             retained=retained(n, args.attrition, design),
                             power=power(n, effect, design,
                                         attrition=args.attrition, alpha=args.alpha)))
    print(json.dumps({"pilot_separate": 20, "rows": rows}, indent=2))


if __name__ == "__main__":
    main()
