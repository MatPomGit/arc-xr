"""Walidacja wygenerowanej zawartości statycznej ARC-XR."""
from pathlib import Path, PurePosixPath
import json
from html.parser import HTMLParser
from validate_pages import BANNED, safe_relative, reviewed_pdf, valid_pdf_registry
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

class PublicContent(HTMLParser):
    """Inspect text and comments without matching HTML attribute names."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.annotations = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_comment(self, data):
        self.annotations.append(data)

    def handle_starttag(self, tag, attrs):
        if tag in {"address", "article", "aside", "blockquote", "br", "div", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section", "table", "td", "th", "tr", "ul"}:
            self.parts.append(" ")
        self.annotations.extend(value for name, value in attrs
                          if value and name in {"title", "alt", "aria-label", "placeholder", "content"})


def validate(site: Path, root: Path = ROOT) -> list[str]:
    if not site.is_dir() or site.is_symlink():
        return ["Brak bezpiecznego katalogu witryny"]
    errors = []
    try:
        policy = json.loads((root / "config/pages-policy.json").read_text(encoding="utf-8"))
        approved = policy["public_files"]
        if not valid_pdf_registry(policy):
            raise ValueError("invalid PDF registry")
        if not isinstance(approved, list) or not all(safe_relative(p) for p in approved):
            raise ValueError("invalid public file list")
    except (OSError, ValueError, KeyError, TypeError):
        return ["Brak poprawnej listy zatwierdzonych plików witryny"]
    actual_pdfs = {p.relative_to(site).as_posix() for p in site.rglob("*") if p.suffix.lower() == ".pdf"}
    if actual_pdfs != set(policy.get("approved_pdf_sha256", {})):
        errors.append("PDF inventory differs from approved registry")
    for rel in sorted(actual_pdfs):
        if not reviewed_pdf(site, rel, policy):
            errors.append("Unapproved rendered PDF: " + rel)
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
        rel = str(html.relative_to(site))
        if html.is_symlink() or not html.resolve().is_relative_to(site.resolve()):
            errors.append("Niedozwolona treść wynikowa: " + rel)
            continue
        try:
            body = html.read_text(encoding="utf-8")
            parser = PublicContent()
            parser.feed(body)
            parser.close()
            content = "".join(parser.parts) + " " + " ".join(parser.annotations)
            if forbidden.search(body) or any(pattern.search(content) for pattern in BANNED):
                errors.append("Niedozwolona treść wynikowa: " + rel)
        except (OSError, UnicodeError, ValueError):
            errors.append("Niedozwolona treść wynikowa: " + rel)
    return errors

if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "build/site")
    problems = validate(root)
    for issue in problems:
        print("FAIL:", issue)
    print("arc-xr-site:", "FAIL" if problems else "PASS")
    raise SystemExit(bool(problems))
