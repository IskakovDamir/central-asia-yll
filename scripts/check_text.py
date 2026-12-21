"""Check the writing rules of the public texts: every Markdown file of the repository and the text in figures.

Usage: uv run python scripts/check_text.py

Fails on an em dash or en dash, and on the two contrast-by-negation patterns the texts avoid ("not X, but Y" and
"this isn't X, it's Y", with their Russian form). A sentence with "not" and a later "but" for another reason can be
reworded or, if it is in the plan's fixed text, left: ANALYSIS_PLAN.md is checked for dashes only.

The manuscript in paper/ is checked whether or not it is committed yet. In its Markdown, "--" and "---" outside code
also fail, because pandoc prints them as an en dash and an em dash. In paper/*.bib a dash fails in any field, and "--"
in any field other than pages, url and doi (a page range keeps "--", and paper/filter.lua prints it as a hyphen).
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DASHES = re.compile(f"[{chr(0x2012)}-{chr(0x2015)}]|\\\\text(?:en|em)dash")  # figure, en, em dash, horizontal bar
TEX_DASHES = re.compile(r"--")  # an en dash ("--") or em dash ("---") in pandoc's Markdown and in TeX
CODE_SPAN = re.compile(r"`[^`\n]*`|<!--|-->")
RULE_LINE = re.compile(r"\s*[-|:+\s]*")  # a table separator, a YAML delimiter or a horizontal rule
CONTRASTS = [
    re.compile(r"\bnot\b[^.;:()\n]{0,60}, but\b", re.IGNORECASE),
    re.compile(r"\b(?:isn't|is not|aren't|are not)\b[^.;\n]{0,60}, (?:it's|it is|they're|they are)\b", re.IGNORECASE),
    re.compile(r"(?<![а-яё])не\s[^.;:()\n]{0,60}, а\s", re.IGNORECASE),
]


def files() -> list[str]:
    command = ["git", "ls-files", "*.md", "scripts/figures.py"]
    tracked = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    paper = [path.relative_to(ROOT).as_posix() for path in (ROOT / "paper").glob("*.md")]
    return sorted(set(tracked) | set(paper))


def tex_dashes(name: str, text: str) -> list[str]:
    """Lines of the Markdown of paper/ with "--" or "---" outside code, which pandoc prints as an en or em dash."""
    problems, fenced = [], False
    for number, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or RULE_LINE.fullmatch(line):
            continue
        if TEX_DASHES.search(CODE_SPAN.sub(" ", line)):
            problems.append(f"{name}:{number}: dash typed as hyphens: {line.strip()[:100]}")
    return problems


def bib_dashes(name: str, text: str) -> list[str]:
    problems, field = [], ""
    for number, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith(("%", "@")):
            field = ""
            continue
        start = re.match(r"\s*(\w+)\s*=", line)
        field = start.group(1).lower() if start else field
        if DASHES.search(line):
            problems.append(f"{name}:{number}: dash: {line.strip()[:100]}")
        elif field not in ("pages", "url", "doi") and TEX_DASHES.search(line):
            problems.append(f"{name}:{number}: dash typed as hyphens: {line.strip()[:100]}")
    return problems


def main() -> None:
    names = files()
    problems = []
    for name in names:
        text = (ROOT / name).read_text()
        for number, line in enumerate(text.splitlines(), start=1):
            if DASHES.search(line):
                problems.append(f"{name}:{number}: dash: {line.strip()[:100]}")
            if name != "ANALYSIS_PLAN.md":
                for pattern in CONTRASTS:
                    for match in pattern.finditer(line):
                        problems.append(f"{name}:{number}: contrast by negation: {match.group(0)}")
        if name.startswith("paper/"):
            problems += tex_dashes(name, text)
    bibs = sorted((ROOT / "paper").glob("*.bib"))
    for path in bibs:
        problems += bib_dashes(path.relative_to(ROOT).as_posix(), path.read_text())
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(f"{len(problems)} problems in the public texts")
    print(f"{len(names) + len(bibs)} files checked: no dashes and no contrast by negation")


if __name__ == "__main__":
    main()
