"""Validate active v3 metadata and preserve historical v2 scientific evidence."""
import json
from pathlib import Path
from urllib.parse import urlsplit
from jsonschema import Draft202012Validator, FormatChecker
from validate_registry_v2 import DOI, EVIDENCE, file_inside
from article_metadata import read_paper

ROOT = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def valid_publication_url(value):
    """Validate an HTTPS reference offline; do not resolve or fetch it."""
    if not isinstance(value, str) or not value or any(c.isspace() or ord(c) < 32 or ord(c) == 127 or c == "\\" for c in value):
        return False
    try:
        url = urlsplit(value)
        return (url.scheme == "https" and bool(url.hostname)
                and url.username is None and url.password is None
                and (url.port is None or 0 < url.port <= 65535)
                and FormatChecker().conforms(value, "uri"))
    except ValueError:
        return False


def validate_progress(record):
    """Check evidence shape, not authenticity or owner authorization."""
    stage = record["publication_stage"]
    evidence = record["stage_evidence"]
    if stage in EVIDENCE:
        assert evidence is not None and evidence["kind"] == EVIDENCE[stage], (record["id"], "stage_evidence")
        if stage == "published":
            doi, url = record["doi"], record["publication_url"]
            assert doi is None or (isinstance(doi, str) and DOI.fullmatch(doi)), (record["id"], "DOI syntax")
            assert url is None or valid_publication_url(url), (record["id"], "publication URL syntax")
            assert doi is not None or url is not None, (record["id"], "publication reference")
    else:
        assert evidence is None, (record["id"], "unexpected stage_evidence")


def main():
    Draft202012Validator(load("schemas/program.v3.schema.json")).validate(load("program.json"))
    validator = Draft202012Validator(load("schemas/paper.v3.schema.json"), format_checker=FormatChecker())
    old = {r["id"]: r for r in load("migration/provenance/papers-v2.json")["papers"]}
    paths = sorted({p.parent for pattern in ("manuscripts/MSC-*/paper.json", "manuscripts/MSC-*/article.yaml") for p in ROOT.glob(pattern)})
    areas = {r["id"] for r in load("config/research-lines.json")["lines"]}
    assert set(old).issubset({p.name for p in paths})
    for path in paths:
        record = read_paper(path)
        validator.validate(record)
        assert record["id"] == path.name
        assert file_inside(ROOT, (path / ("article.yaml" if (path / "article.yaml").exists() else "paper.json")).relative_to(ROOT).as_posix())
        assert record["area"] in areas and record["title"].strip()
        if record["id"] in old:
            for key in ("owner", "relation", "public_listing", "manuscript"):
                assert record[key] == old[record["id"]][key], (record["id"], key)
        else:
            assert record["owner"] == {"mode":"local","repository":"MatPomGit/arc-xr","project_id":None}
            assert record["relation"] == "primary" and record["public_listing"] is False
            assert record["manuscript"]["path"] == f'manuscripts/{record["id"]}/main.tex'
            assert record["manuscript"]["format"] == "latex"
        if record["owner"]["mode"] == "external":
            # ARC-XR cannot promote a paper owned by another programme.
            for key in ("publication_stage", "research_state"):
                assert record[key] == old[record["id"]][key], (record["id"], key)
        validate_progress(record)
        if record["owner"]["mode"] == "local":
            assert file_inside(ROOT, record["manuscript"]["path"])
        if record["study_plan"]:
            assert file_inside(ROOT, record["study_plan"])
    print(f"PASS: {len(paths)} v3 records")
if __name__ == "__main__":
    main()
