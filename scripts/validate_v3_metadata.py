"""Validate active v3 metadata and preserve historical v2 scientific evidence."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from validate_registry_v2 import file_inside

ROOT = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def main():
    Draft202012Validator(load("schemas/program.v3.schema.json")).validate(load("program.json"))
    validator = Draft202012Validator(load("schemas/paper.v3.schema.json"))
    old = {r["id"]: r for r in load("migration/provenance/papers-v2.json")["papers"]}
    paths = sorted(ROOT.glob("manuscripts/MSC-*/paper.json"))
    areas = {r["id"] for r in load("config/research-lines.json")["lines"]}
    assert set(old).issubset({p.parent.name for p in paths})
    for path in paths:
        record = load(path.relative_to(ROOT))
        validator.validate(record)
        assert record["id"] == path.parent.name
        assert file_inside(ROOT, path.relative_to(ROOT).as_posix())
        assert record["area"] in areas and record["title"].strip()
        if record["id"] in old:
            for key in ("owner", "relation", "publication_stage", "research_state", "public_listing", "manuscript"):
                assert record[key] == old[record["id"]][key], (record["id"], key)
        else:
            assert record["owner"] == {"mode":"local","repository":"MatPomGit/arc-xr","project_id":None}
            assert record["relation"] == "primary" and record["public_listing"] is False
            assert record["publication_stage"] in ("concept", "draft") and record["stage_evidence"] is None
            assert record["manuscript"]["path"] == f'manuscripts/{record["id"]}/main.tex'
            assert record["manuscript"]["format"] == "latex"
        if record["owner"]["mode"] == "local":
            assert file_inside(ROOT, record["manuscript"]["path"])
        if record["study_plan"]:
            assert file_inside(ROOT, record["study_plan"])
    print(f"PASS: {len(paths)} v3 records")
if __name__ == "__main__":
    main()
