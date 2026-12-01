"""Walidacja wygenerowanej zawartości statycznej ARC-XR."""
from pathlib import Path, PurePosixPath
import json
from validate_pages import safe_relative
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def validate(site: Path, root: Path = ROOT) -> list[str]:
    if not site.is_dir() or site.is_symlink():
        return ["Brak bezpiecznego katalogu witryny"]
    errors = []
    try:
        approved = json.loads((root / "config/pages-policy.json").read_text(encoding="utf-8"))["public_files"]
        if not isinstance(approved, list) or not all(safe_relative(p) for p in approved):
            raise ValueError("invalid public file list")
    except (OSError, ValueError, KeyError, TypeError):
        return ["Brak poprawnej listy zatwierdzonych plików witryny"]
    for rel in approved:
        page = PurePosixPath(rel)
        if page.suffix.lower() != ".md":
            continue
        target = (page.parent / "index.html" if page.name.lower() in ("index.md", "readme.md")
                  else page.with_suffix("") / "index.html")
        html = site / target
        if not html.is_file() or html.is_symlink() or not html.resolve().is_relative_to(site.resolve()):
            errors.append("Brak wygenerowanej strony: " + rel)
    forbidden = re.compile(
        r"AGENT_WORKFLOW|CONTRIBUTING[.]md|research-autopilot|"
        r"MatPomGit/devices|neuro_paper_slots|"
        r"/docs/(?:security|adr)/|/manuscripts/P[0-9]+/",
        flags=re.IGNORECASE,
    )
    for html in site.rglob("*.html"):
        if html.is_symlink() or forbidden.search(html.read_text(encoding="utf-8")):
            errors.append("Niedozwolona treść wynikowa: " + str(html.relative_to(site)))
    return errors

if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "build/site")
    problems = validate(root)
    for issue in problems:
        print("FAIL:", issue)
    print("arc-xr-site:", "FAIL" if problems else "PASS")
    raise SystemExit(bool(problems))
