"""Build the public catalogue from reviewed local PDF bytes and canonical metadata."""
from __future__ import annotations

import json
import re
from pathlib import Path
from validate_pages import ROOT, BANNED, reviewed_pdf, valid_pdf_registry
from article_metadata import read_paper

STAGES = {"concept": "koncepcja", "protocol": "protokół", "preregistered": "prerejestracja",
          "collection": "zbieranie danych", "analysis": "analiza", "draft": "szkic",
          "submitted": "zgłoszony", "accepted": "zaakceptowany", "published": "opublikowany",
          "archived": "archiwalny", "withdrawn": "wycofany"}


def render(root: Path) -> str:
    def load(name):
        return json.loads((root / name).read_text(encoding="utf-8"))
    policy = load("config/pages-policy.json")
    program = load("program.json")
    if not valid_pdf_registry(policy):
        raise ValueError("Invalid PDF registry")
    lines = ["## Manuskrypty PDF", "", "Szkice i publikacje z dostępnym PDF. Etap nie oznacza akceptacji przez czasopismo.", ""]
    for name in sorted(policy.get("approved_pdf_sha256", {})):
        ident = Path(name).stem
        if (program.get("repository_visibility") != "public"
                or not reviewed_pdf(root / "site", name, policy)):
            raise ValueError("Unreviewed or nonlocal PDF: " + ident)
        path = root / "manuscripts" / ident / "paper.json"
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError("Unsafe metadata path")
        record = read_paper(path.parent)
        title, stage = record.get("title"), record.get("publication_stage")
        if (record.get("id") != ident or record.get("owner", {}).get("mode") != "local"
                or record.get("owner", {}).get("repository") != program.get("repository_full_name")
                or stage not in STAGES or not isinstance(title, str) or not title.strip()
                or any(ord(c) < 32 for c in title) or any(p.search(title) for p in BANNED)):
            raise ValueError("Invalid public metadata: " + ident)
        title = re.sub(r"([\\*_{}\[\]()!<>|`])", r"\\\1", title)
        lines.append(f"- **{ident}**: {title}. Etap: {STAGES[stage]}. [PDF]({name})")
    if len(lines) == 4:
        lines.append("Obecnie nie ma udostępnionych plików PDF.")
    return "\n".join(lines) + "\n"


def render_articles(root: Path) -> str:
    page = root / "site/articles.md"
    if page.is_symlink() or page.parent.is_symlink():
        raise ValueError("Unsafe article page")
    return page.read_text(encoding="utf-8").split("\n## Manuskrypty PDF", 1)[0].rstrip() + "\n\n" + render(root)


def main() -> int:
    target = ROOT / "site/articles.md"
    policy = json.loads((ROOT / "config/pages-policy.json").read_text(encoding="utf-8"))
    if target.is_symlink() or target.parent.is_symlink() or "articles.md" not in policy["public_files"]:
        raise ValueError("Article catalogue not allowlisted")
    target.write_text(render_articles(ROOT), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
