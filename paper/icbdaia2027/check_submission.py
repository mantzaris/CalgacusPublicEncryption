#!/usr/bin/env python3
"""Validate the compiled submission before build.sh replaces the tracked PDF."""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
FIGURES = {
    "figures/figure1_protocol.pdf",
    "figures/figure2_capacity.pdf",
    "figures/figure3_stopping.pdf",
    "figures/figure4_scores.pdf",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    errors = []
    source = (ROOT / "main.tex").read_text(encoding="utf-8")
    # Ignore comments, including commented-out examples of forbidden commands.
    active = re.sub(r"(?<!\\)%[^\n]*", "", source)
    tex_files = sorted(
        str(path.relative_to(ROOT))
        for path in ROOT.rglob("*.tex")
        if "build" not in path.relative_to(ROOT).parts
    )
    if tex_files != ["main.tex"]:
        errors.append("All manuscript LaTeX must be in main.tex: " + repr(tex_files))
    if re.search(r"\\(?:input|include|VerbatimInput|verbatiminput|lstinputlisting|import|subimport)\b", active):
        errors.append("External manuscript text inputs are forbidden; inline them in main.tex.")

    bibliography = ROOT / "references.bib"
    bib_keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", bibliography.read_text()))
    aux = (BUILD / "main.aux").read_text()
    cited = {key.strip() for group in re.findall(r"\\citation\{([^}]+)\}", aux) for key in group.split(",")}
    resolved = set(re.findall(r"\\bibcite\{([^}]+)\}", aux))
    if not cited or not cited.issubset(bib_keys) or resolved != cited:
        errors.append("Every cited bibliography key must exist in references.bib and resolve.")
    used_figures = set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", active))
    if not FIGURES.issubset(used_figures) or any(not (ROOT / path).is_file() for path in FIGURES):
        errors.append("The manuscript must include all four retained figure PDFs.")

    log = (BUILD / "main.log").read_text(errors="replace")
    problems = re.findall(
        r"^!.*|^Overfull \\[hv]box.*|^LaTeX Warning: (?:Citation|Reference).*|"
        r"^.*(?:undefined references|Label\(s\) may have changed|Rerun to get cross-references right).*",
        log,
        flags=re.MULTILINE,
    )
    errors.extend(problems)
    pdf = BUILD / "main.pdf"
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE).group(1))
    if not 8 <= pages <= 10:
        errors.append(f"Expected 8–10 pages including references; found {pages}.")
    subprocess.run(["pdftotext", "-layout", str(pdf), str(BUILD / "main.txt")], check=True)
    report = {
        "passed": not errors,
        "pages": pages,
        "resolved_citations": sorted(resolved),
        "main_tex_sha256": digest(ROOT / "main.tex"),
        "bibliography_sha256": digest(bibliography),
        "pdf_sha256": digest(pdf),
        "figure_sha256": {path: digest(ROOT / path) for path in sorted(FIGURES) if (ROOT / path).is_file()},
        "errors": errors,
    }
    (BUILD / "submission_checks.json").write_text(json.dumps(report, indent=2) + "\n")
    if errors:
        print("Submission checks failed:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 1
    print(f"Submission checks passed: {pages} pages, {len(resolved)} resolved references, four figures, single main.tex.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
