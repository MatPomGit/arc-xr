"""Run the offline, synthetic geometry diagnostic in a single command."""

import argparse
import json
from pathlib import Path

from geometry_baseline import evaluate
from perspective import generate


def run(output: Path, seed: int) -> dict:
    output.mkdir(parents=True, exist_ok=False)
    scenes = output / "synthetic-scenes"
    generate(scenes, seed=seed, n=6)
    result = evaluate(scenes, output / "geometry-baseline.json", limit=2)
    trials = result["trials"]
    summary = {
        "scope": "synthetic_technical_demo",
        "vlm_inference": "NOT_RUN",
        "split": result["split"],
        "seed": seed,
        "scenes_scored": result["n_scenes"],
        "prompts_scored": len(trials),
        "accuracy": result["accuracy"],
        "manifest_sha256": result["manifest_sha256"],
        "truth_sha256": result["truth_sha256"],
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for all diagnostic artifacts")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    try:
        summary = run(args.output, args.seed)
    except FileExistsError:
        parser.error(f"output already exists: {args.output}")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
