"""Engineering-only paired accuracy evaluator for MSC-AR-P04."""
from dataclasses import dataclass
from collections import defaultdict
from random import Random
from statistics import mean

@dataclass(frozen=True)
class Trial:
    scene: str
    prompt: str
    target: str
    rgb: str | None
    rgb3d: str | None

def scene_differences(trials):
    groups = defaultdict(list)
    seen = set()
    for t in trials:
        if not all(isinstance(v, str) and v.strip() for v in (t.scene, t.prompt, t.target)):
            raise ValueError('Missing scene, prompt or target')
        key = (t.scene, t.prompt)
        if key in seen:
            raise ValueError('Duplicate paired trial')
        seen.add(key)
        # None is explicit abstention; missing execution must be handled upstream.
        groups[t.scene].append(int(t.rgb3d == t.target) - int(t.rgb == t.target))
    if not groups:
        raise ValueError('Empty benchmark')
    return {scene: mean(groups[scene]) for scene in sorted(groups)}

def cluster_interval(differences, *, families=None, seed=42, replicates=10000):
    """Equal-scene weighted difference; resample independent scene families.

    Without a family map, the caller declares each scene independently sampled.
    A family can contain multiple dependent scenes; preserve equal-scene weighting
    in the point estimate and each resampled cluster ratio.
    """
    if type(replicates) is not int or replicates < 100:
        raise ValueError('At least 100 bootstrap replicates required')
    if families is None:
        families = {scene: scene for scene in differences}
    if set(families) != set(differences) or any(
        not isinstance(family, str) or not family.strip()
        for family in families.values()
    ):
        raise ValueError('Complete scene-family mapping required')
    clusters = defaultdict(list)
    for scene, value in differences.items():
        clusters[families[scene]].append(value)
    values = [(sum(clusters[f]), len(clusters[f])) for f in sorted(clusters)]
    if len(values) < 2:
        raise ValueError('At least two independent scene families required')
    rng = Random(seed)
    n = len(values)
    draws = []
    for _ in range(replicates):
        sample = rng.choices(values, k=n)
        draws.append(sum(x[0] for x in sample) / sum(x[1] for x in sample))
    draws.sort()
    return {'scenes': len(differences), 'families': n,
            'difference': mean(differences.values()),
            'ci95_percentile': [draws[int(.025*(replicates-1))],
                                draws[int(.975*(replicates-1))]],
            'seed': seed, 'replicates': replicates}


def estimate(trials, *, families=None, seed=42, replicates=10000):
    """Paired accuracy contrast, with family-clustered uncertainty."""
    return cluster_interval(scene_differences(trials), families=families,
                            seed=seed, replicates=replicates)
