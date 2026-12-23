"""Exploratory synthetic replay of an optional informational XR overlay.

No participant inputs, learned estimator, or physical-device measurements.
Run: python replay.py > ../results/replay.json
"""
from __future__ import annotations

import json
import random
import statistics

SEED = 271227
N_STEPS = 1200
STEP_SECONDS = 0.1
TIMEOUT = 10
N_PER_FAMILY = 10
FAMILIES = {
    "short_low": ((8, 24), (4, 12)),
    "short_high": ((4, 12), (8, 24)),
    "long_balanced": ((25, 60), (25, 60)),
    "long_high": ((10, 25), (30, 70)),
}
PROFILES = ("clean", "delay", "dropout", "combined", "flip_only")
FAULT_PROFILES = ("delay", "dropout", "combined")


def trajectory(family: str, seed: int) -> list[int]:
    """Independently seeded scenario of alternating routine and help epochs."""
    rng = random.Random(seed)
    state = rng.randrange(2)
    result = []
    while len(result) < N_STEPS:
        result.extend([state] * rng.randint(*FAMILIES[family][state]))
        state = 1 - state
    return result[:N_STEPS]


def events(reference: list[int], profile: str, seed: int) -> list[list[tuple[int, int]]]:
    """Replay packets (source tick, state) in order of arrival."""
    rng = random.Random(seed)
    inbox = [[] for _ in reference]
    # Periodic outages with a random phase, common to both policies.
    phase = rng.randrange(100)
    for t, state in enumerate(reference):
        if profile in ("dropout", "combined") and (t + phase) % 100 < 25:
            continue
        delay = rng.randint(0, 20) if profile in ("delay", "combined") else 0
        if profile == "flip_only" and rng.random() < 0.10:
            state = 1 - state
        if t + delay < len(inbox):
            inbox[t + delay].append((t, state))
    return inbox


def replay(inbox: list[list[tuple[int, int]]], timeout: int | None) -> list[int]:
    """Baseline accepts last arrival; watchdog rejects stale source timestamps."""
    latest, state = -1, 0
    recorded = []
    for t, arrivals in enumerate(inbox):
        for source, value in arrivals:
            if timeout is None or (source > latest and t - source <= timeout):
                latest, state = source, value
        shown = state
        if timeout is not None and (latest < 0 or t - latest > timeout):
            shown = 0
        recorded.append(shown)
    return recorded


def metrics(reference: list[int], shown: list[int]) -> dict[str, float]:
    n = len(reference)
    needed = sum(reference)
    if n != len(shown) or not n or not needed or needed == n:
        raise ValueError("Both reference states and complete output are required")
    miss = sum(r == 1 and s == 0 for r, s in zip(reference, shown))
    extra = sum(r == 0 and s == 1 for r, s in zip(reference, shown))
    needless = sum(
        shown[t] != shown[t - 1] and reference[t] == reference[t - 1]
        for t in range(1, n)
    )
    return {
        "error": (miss + extra) / n,
        "miss_given_needed": miss / needed,
        "extra_given_not_needed": extra / (n - needed),
        "unnecessary_switches_per_min": needless / (n * STEP_SECONDS / 60),
    }


def bootstrap(rows: list[dict], draws: int = 2000) -> list[float]:
    """Balanced scenario bootstrap. Resample whole scenario within each family."""
    rng = random.Random(SEED + 99)
    by_family = [[r["difference"] for r in rows if r["family"] == f] for f in FAMILIES]
    estimates = sorted(
        statistics.mean(rng.choice(values) for values in by_family for _ in values)
        for _ in range(draws)
    )
    return [estimates[int(0.025 * draws)], estimates[int(0.975 * draws) - 1]]


def run() -> dict:
    rows = []
    primary = []
    for family_idx, family in enumerate(FAMILIES):
        for idx in range(N_PER_FAMILY):
            scenario = family_idx * N_PER_FAMILY + idx
            ref = trajectory(family, SEED + scenario)
            diffs = []
            for pidx, profile in enumerate(PROFILES):
                inbox = events(ref, profile, SEED * 10 + scenario * 10 + pidx)
                base = metrics(ref, replay(inbox, None))
                guard = metrics(ref, replay(inbox, TIMEOUT))
                diff = guard["error"] - base["error"]
                rows.append({"scenario": scenario, "family": family, "profile": profile,
                             "baseline": base, "watchdog": guard, "difference": diff})
                if profile in FAULT_PROFILES:
                    diffs.append(diff)
            primary.append({"scenario": scenario, "family": family,
                            "difference": statistics.mean(diffs)})
    profiles = {}
    for profile in PROFILES:
        group = [r for r in rows if r["profile"] == profile]
        profiles[profile] = {
            policy: {key: statistics.mean(r[policy][key] for r in group)
                     for key in group[0][policy]}
            for policy in ("baseline", "watchdog")
        }
        profiles[profile]["mean_difference"] = statistics.mean(r["difference"] for r in group)
    return {
        "status": "EXPLORATORY_SYNTHETIC_REPLAY",
        "seed": SEED, "step_seconds": STEP_SECONDS, "steps_per_scenario": N_STEPS,
        "timeout_ticks": TIMEOUT, "scenarios": len(primary), "profiles": profiles,
        "primary_fault_profiles": FAULT_PROFILES,
        "primary_mean_difference": statistics.mean(r["difference"] for r in primary),
        "primary_bootstrap_95pct": bootstrap(primary),
        "primary_scenario_direction_counts": {
            "lower": sum(r["difference"] < 0 for r in primary),
            "equal": sum(r["difference"] == 0 for r in primary),
            "higher": sum(r["difference"] > 0 for r in primary),
        },
        "primary_by_family": {
            f: statistics.mean(r["difference"] for r in primary if r["family"] == f)
            for f in FAMILIES
        },
        "scenario_profile_rows": rows,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
