"""Compile registered ARC XR plans in isolated temporary output directories."""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from article_metadata import read_paper

ROOT = Path(__file__).resolve().parents[1]
TOOLS = {"latexmk": "TeX Live/MiKTeX", "pdflatex": "TeX Live/MiKTeX",
         "bibtex": "TeX Live/MiKTeX", "biber": "TeX Live/MiKTeX",
         "pdfinfo": "Poppler"}


def require_tools(*, install: bool = False) -> None:
    # Missing Biber must not prevent the independent export of non-Biber manuscripts.
    # Local MSC-ADHD-P04 requires Biber and will fail independently in latexmk.
    missing = [f"{name} ({provider})" for name, provider in TOOLS.items()
               if not (install and name == "biber") and not shutil.which(name)]
    if missing:
        raise ValueError("Missing executables in PATH: " + ", ".join(missing) +
                         ". Install the indicated tools, reopen the terminal and retry.")


def compile_all(root: Path = ROOT, pdf_dir: Path | None = None, *, install: bool = False) -> None:
    root = root.resolve()
    build = root / "build"
    if install and pdf_dir is not None:
        raise ValueError("Choose local installation or a candidate export, not both")
    if install and (build.is_symlink() or build.resolve() != build):
        raise ValueError("Unsafe local build directory")
    if pdf_dir is not None:
        pdf_dir = pdf_dir.absolute()
        if (build.is_symlink() or pdf_dir.resolve() != pdf_dir or pdf_dir.parent != build
                or pdf_dir.name == "site" or pdf_dir.exists() or pdf_dir.is_symlink()):
            raise ValueError("Export requires a new direct child of build/, except build/site")
    program = json.loads((root / "program.json").read_text(encoding="utf-8"))
    sources = sorted(root.glob("manuscripts/MSC-*/main.tex"))
    if not sources or (root / "manuscripts").is_symlink():
        raise ValueError("Missing or unsafe manuscript inventory")
    require_tools(install=install)
    if install:
        build.mkdir(exist_ok=True)
    failures = []
    validated = installed = 0
    with tempfile.TemporaryDirectory(prefix="arc-xr-tex-", dir=build if install else None) as tmp:
        staging = Path(tmp) / "export"
        staging.mkdir()
        for source in sources:
            ident = source.parent.name
            try:
                meta = source.parent / "paper.json"
                if (not re.fullmatch(r"MSC-[A-Z0-9]+(?:-[A-Z0-9]+)*", ident)
                        or source.is_symlink() or source.parent.is_symlink() or meta.is_symlink()
                        or source.parent.resolve() != source.parent):
                    raise ValueError("Unsafe manuscript path")
                record = read_paper(source.parent)
                if not isinstance(record, dict) or record.get("id") != ident:
                    raise ValueError("Metadata identity mismatch")
                owner = record.get("owner")
                if not isinstance(owner, dict) or owner.get("mode") not in {"local", "external"}:
                    raise ValueError("Invalid metadata owner")
                repository = owner.get("repository")
                local = owner["mode"] == "local"
                if "repository" not in owner or (local and repository != program["repository_full_name"]) or (
                        not local and repository is not None and
                        (not isinstance(repository, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository))):
                    raise ValueError("Invalid metadata owner repository")
                if install and not local:
                    print("SKIP external:", ident)
                    continue
                destination = None
                if install:
                    if (source.parent / ".git").exists():
                        raise ValueError("Refusing to replace PDF in a nested Git repository")
                    destination = source.parent / (ident + ".pdf")
                    if (destination.is_symlink() or destination.resolve() != destination or
                            (destination.exists() and not destination.is_file())):
                        raise ValueError("Unsafe local PDF destination: " + ident)
                target = Path(tmp) / ident
                target.mkdir()
                result = subprocess.run(
                    ["latexmk", "-norc", "-pdf", "-cd", "-interaction=nonstopmode", "-halt-on-error",
                     f"-outdir={target}", "-pdflatex=pdflatex -no-shell-escape -file-line-error %O %S",
                     str(source)],
                    cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                    errors="replace", timeout=240, check=False,
                )
                if result.returncode:
                    raise ValueError(ident + ": LaTeX failed\n" + "\n".join(result.stdout.splitlines()[-100:]))
                pdf = target / "main.pdf"
                info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True, errors="replace")
                match = re.search(r"(?m)^Pages:\s+(\d+)", info.stdout)
                if not pdf.is_file() or not match or int(match.group(1)) < 1:
                    raise ValueError("No valid PDF: " + ident)
                validated += 1
                if destination is not None:
                    # The build directory and manuscript are on the same filesystem.
                    os.replace(pdf, destination)
                    installed += 1
                    print("Installed:", destination)
                if pdf_dir is not None and local:
                    shutil.copyfile(pdf, staging / (ident + ".pdf"))
                print(f"PASS {ident}: {match.group(1)} page(s)")
            except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError) as exc:
                if not install:
                    raise
                failures.append(ident)
                print(f"FAIL {ident}: {exc}")
        if pdf_dir is not None:
            shutil.copytree(staging, pdf_dir)
    if failures:
        raise ValueError(f"{len(failures)}/{len(sources)} manuscripts failed: " +
                         ", ".join(failures) + f"; {validated} valid, {installed} locally installed")
    print(f"PASS: {validated} valid PDFs; publication NOT_RUN")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--pdf-dir", type=Path)
    output.add_argument("--export", action="store_true", help="Build in an isolated build/ directory and refresh local manuscript PDFs")
    args = parser.parse_args()
    try:
        compile_all(pdf_dir=args.pdf_dir, install=args.export)
        if args.pdf_dir is not None:
            print("PDF candidates:", args.pdf_dir)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError) as exc:
        print("FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
