"""Development qualification of hypothetical gaze-assistance policies (no human data)."""

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path
import platform
import random
import statistics

DEV_SEED, QUALIFICATION_SEED = 251201, 251202
GRID = (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, math.inf)
TRIALS = 20
TARGET_MCSE = 0.01


@dataclass(frozen=True)
class Scenario:
    sigma: float = 0.08
    drift: float = 0.0
    missing: float = 0.2
    prevalence: float = 0.5
    regions: int = 2
    edge: bool = False
    missing_mode: str = "independent"
    quality_mode: str = "measured"
    cue_strength: float = 0.6

    def __post_init__(self):
        if not (
            math.isfinite(self.sigma) and self.sigma > 0
            and math.isfinite(self.drift)
            and 0 <= self.missing <= 1
            and 0 <= self.prevalence <= 1
            and self.regions in (2, 4)
            and 0 <= self.cue_strength <= 1
            and self.missing_mode in ("independent", "burst", "need_related")
            and self.quality_mode in ("measured", "uninformative", "overconfident")
        ):
            raise ValueError("Invalid scenario")


@dataclass(frozen=True)
class Observation:
    target: int
    elapsed: bool
    estimated: int | None
    quality: float | None
    unavailable: str | None = None

    def __post_init__(self):
        if (self.estimated is None) != (self.quality is None):
            raise ValueError("Inconsistent observation")
        if (self.estimated is None and self.unavailable not in ("dropout", "outside")) or (
            self.estimated is not None and self.unavailable is not None
        ):
            raise ValueError("Inconsistent unavailability")
        if self.quality is not None and (not math.isfinite(self.quality) or self.quality < 0):
            raise ValueError("Invalid quality")


@dataclass(frozen=True)
class Trial:
    observation: Observation
    need: bool
    true_region: int


def policies(obs: Observation, threshold: float | None) -> tuple[bool, bool, bool]:
    """Only observations reach policies. None bypasses C's quality gate."""
    if threshold is not None and (math.isnan(threshold) or threshold < 0):
        raise ValueError("Invalid threshold")
    reactive = obs.elapsed and (obs.estimated is None or obs.estimated != obs.target)
    cautious = reactive and (
        threshold is None or (obs.quality is not None and obs.quality >= threshold)
    )
    return False, reactive, cautious


def missing_probability(scenario: Scenario, need: bool, previous: bool) -> float:
    p = scenario.missing
    if scenario.missing_mode == "need_related":
        # Difference between conditional rates is <= min(p, 1-p);
        # their population-weighted mean remains p.
        separation = min(p, 1 - p)
        return p + separation * (int(need) - scenario.prevalence)
    if scenario.missing_mode == "burst":
        # Markov stationary marginal p, positive lag-1 correlation 0.7.
        return 0.7 * int(previous) + 0.3 * p
    return p


def sessions(scenario: Scenario, seed: int, n: int, trials: int = TRIALS):
    if n < 2 or trials < 1:
        raise ValueError("Need at least two sessions and one trial per session")
    key = json.dumps(asdict(scenario), sort_keys=True, separators=(",", ":"), allow_nan=False)
    derived = int.from_bytes(hashlib.sha256(f"{seed}:{key}".encode()).digest()[:16], "big")
    rng = random.Random(derived)
    for _ in range(n):
        actual_sigma = scenario.sigma * rng.choice((0.75, 1.25))
        # Nine independent, known-target validation residuals before drift.
        # The gate sees only an estimated RMS, never the simulator's sigma.
        rms = max(1e-6, math.sqrt(sum(rng.gauss(0, actual_sigma) ** 2 for _ in range(9)) / 9))
        previous = rng.random() < scenario.missing
        row = []
        for i in range(trials):
            need = rng.random() < scenario.prevalence
            target = rng.randrange(scenario.regions)
            # Hypothetical association: need is not defined by gaze or elapsed.
            # P(distractor|D)=0.8 if D=1, 0.2 if D=0.
            distractor = rng.random() < (0.8 if need else 0.2)
            offset = rng.randrange(1, scenario.regions)
            true_region = (target + offset) % scenario.regions if distractor else target
            if scenario.edge:
                fraction = rng.uniform(0.0, 0.1)
                # Select an internal boundary, including the two edge regions.
                right = true_region == 0 or (
                    true_region < scenario.regions - 1 and rng.random() < 0.5
                )
                if right:
                    fraction = 1 - fraction
            else:
                fraction = rng.uniform(0.2, 0.8)
            truth = (true_region + fraction) / scenario.regions
            elapsed = rng.random() < (0.5 + scenario.cue_strength * (int(need) - 0.5))
            measured = truth + scenario.drift * (i + 1) / trials + rng.gauss(0, actual_sigma)
            noise_score = math.exp(rng.gauss(0, 0.6))
            dropout = rng.random() < missing_probability(scenario, need, previous)
            previous = dropout
            if dropout or not 0 <= measured < 1:
                reason = "dropout" if dropout else "outside"
                obs = Observation(target, elapsed, None, None, reason)
            else:
                estimated = int(measured * scenario.regions)
                distance = min(abs(measured - j / scenario.regions) for j in range(1, scenario.regions))
                score = distance / rms
                if scenario.quality_mode == "uninformative":
                    score = noise_score
                elif scenario.quality_mode == "overconfident":
                    score *= 4
                obs = Observation(target, elapsed, estimated, score)
            row.append(Trial(obs, need, true_region))
        yield tuple(row)


def score(data, threshold: float | None, weight: float = 1.0) -> dict:
    if not math.isfinite(weight) or weight < 0:
        raise ValueError("Invalid cost ratio")
    totals = [[0, 0, 0] for _ in range(3)]  # FP, FN, prompts
    paired = []
    dropout = outside = missing_need = misclassified = available = withheld = needs = count = 0
    session_size = None
    for session in data:
        if not session:
            raise ValueError("Empty session")
        if session_size is None:
            session_size = len(session)
        elif len(session) != session_size:
            raise ValueError("Session sizes must match the fixed opportunity design")
        fp = [0, 0, 0]
        fn = [0, 0, 0]
        for trial in session:
            obs = trial.observation
            decisions = policies(obs, threshold)
            needs += trial.need
            count += 1
            dropout += obs.unavailable == "dropout"
            outside += obs.unavailable == "outside"
            missing_need += obs.estimated is None and trial.need
            available += obs.estimated is not None
            misclassified += obs.estimated is not None and obs.estimated != trial.true_region
            withheld += decisions[1] and not decisions[2]
            for j, action in enumerate(decisions):
                fp[j] += action and not trial.need
                fn[j] += not action and trial.need
                totals[j][2] += action
        for j in range(3):
            totals[j][0] += fp[j]
            totals[j][1] += fn[j]
        paired.append((fp[2] - fp[1] + weight * (fn[2] - fn[1])) / len(session))
    if len(paired) < 2:
        raise ValueError("Need two independent sessions")
    mean = statistics.mean(paired)
    variance = statistics.variance(paired)
    mcse = math.sqrt(variance / len(paired))
    withheld_need = totals[2][1] - totals[1][1]
    withheld_no_need = totals[1][0] - totals[2][0]
    assert withheld == withheld_need + withheld_no_need
    assert math.isclose(mean, (weight * withheld_need - withheld_no_need) / count, abs_tol=1e-12)
    return {
        "sessions": len(paired), "opportunities": count, "need": needs,
        "dropout": dropout, "outside": outside, "missing_need": missing_need,
        "available": available, "region_errors": misclassified, "withheld": withheld,
        "withheld_need": withheld_need, "withheld_no_need": withheld_no_need,
        "break_even_lambda": withheld_no_need / withheld_need if withheld_need else None,
        "policies": {
            name: {"fp": fp, "fn": fn, "prompts": prompts, "loss": (fp + weight * fn) / count}
            for name, (fp, fn, prompts) in zip(("A", "B", "C"), totals)
        },
        "lambda": weight, "delta": mean, "mcse": mcse,
        "mc95": [mean - 1.96 * mcse, mean + 1.96 * mcse],
        "variance": variance,
    }


def fit_threshold(development) -> tuple[float, list[dict]]:
    # All data passed here must be the development panel, never qualification.
    rows = [(cut, score(development, cut)["policies"]["C"]["loss"]) for cut in GRID]
    threshold = min(rows, key=lambda row: (row[1], row[0]))[0]
    return threshold, [{"threshold": encode_threshold(cut), "loss": loss} for cut, loss in rows]


def encode_threshold(cut: float) -> float | str:
    return "infinity" if math.isinf(cut) else cut


def qualification():
    nominal = Scenario()
    development = list(sessions(nominal, DEV_SEED, 200))
    threshold, tuning = fit_threshold(development)
    profiles = {
        "nominal": nominal,
        "clean": replace(nominal, sigma=0.02, missing=0),
        "noisy": replace(nominal, sigma=0.16),
        "drift_positive": replace(nominal, drift=0.10),
        "drift_negative": replace(nominal, drift=-0.10),
        "four_regions_boundary": replace(nominal, regions=4, edge=True),
        "burst": replace(nominal, missing_mode="burst"),
        "need_related": replace(nominal, missing_mode="need_related"),
        "uninformative_quality": replace(nominal, quality_mode="uninformative"),
        "overconfident": replace(nominal, sigma=0.16, drift=0.10, quality_mode="overconfident"),
        "weak_cue": replace(nominal, cue_strength=0),
        "low_need": replace(nominal, prevalence=0.2),
        "high_need": replace(nominal, prevalence=0.8),
        "total_dropout": replace(nominal, missing=1.0),
    }
    output = {}
    for name, scenario in profiles.items():
        data = list(sessions(scenario, QUALIFICATION_SEED, 400))
        result = score(data, threshold)
        sensitivity = {}
        for weight in (0.25, 4.0):
            alternative = score(data, threshold, weight)
            sensitivity[str(weight)] = {k: alternative[k] for k in ("delta", "mcse", "mc95")}
        # Added after viewing the first qualification: isolate geometry at a
        # fixed positive gate from missing-only C0. Not a new selected policy.
        missing_only, fixed_gate = score(data, 0), score(data, 1)
        diagnostic = {
            "threshold": 1.0, "C1_minus_C0": fixed_gate["delta"] - missing_only["delta"],
            "additional_withheld_need": fixed_gate["withheld_need"] - missing_only["withheld_need"],
            "additional_withheld_no_need": fixed_gate["withheld_no_need"] - missing_only["withheld_no_need"],
        }
        output[name] = {"scenario": asdict(scenario), "primary": result,
                        "cost_sensitivity": sensitivity, "posthoc_geometry_diagnostic": diagnostic}
    size_from_pilot = max(
        math.ceil(profile["primary"]["variance"] / TARGET_MCSE**2)
        for profile in output.values()
    )
    return {
        "status": "synthetic_development_qualification_only", "python": platform.python_version(),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seeds": {"development": DEV_SEED, "qualification": QUALIFICATION_SEED},
        "trials_per_session": TRIALS, "development_sessions": 200,
        "qualification_sessions_per_profile": 400, "threshold": encode_threshold(threshold),
        "development_threshold_grid": tuning, "profiles": output,
        "target_mcse_primary": TARGET_MCSE, "pilot_max_n_at_target": size_from_pilot,
        "proposed_minimum_final_n": max(1000, size_from_pilot),
        "final_seed": None, "final_simulation": "NOT_RUN",
    }


if __name__ == "__main__":
    print(json.dumps(qualification(), indent=2, allow_nan=False, sort_keys=True))
