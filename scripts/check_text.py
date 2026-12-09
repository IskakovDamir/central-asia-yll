"""Check the writing rules of the public texts: every Markdown file of the repository and the text in figures.

Usage: uv run python scripts/check_text.py

Fails on an em dash or en dash, and on the two contrast-by-negation patterns the texts avoid ("not X, but Y" and
"this isn't X, it's Y", with their Russian form). A sentence with "not" and a later "but" for another reason can be
reworded or, if it is in the plan's fixed text, left: ANALYSIS_PLAN.md is checked for dashes only.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DASHES = re.compile(f"[{chr(0x2012)}-{chr(0x2015)}]")  # figure dash, en dash, em dash, horizontal bar
CONTRASTS = [
    re.compile(r"\bnot\b[^.;:()\n]{0,60}, but\b", re.IGNORECASE),
    re.compile(r"\b(?:isn't|is not|aren't|are not)\b[^.;\n]{0,60}, (?:it's|it is|they're|they are)\b", re.IGNORECASE),
    re.compile(r"(?<![а-яё])не\s[^.;:()\n]{0,60}, а\s", re.IGNORECASE),
]


def main() -> None:
    command = ["git", "ls-files", "*.md", "scripts/figures.py"]
    tracked = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=True)
    problems = []
    for name in tracked.stdout.split():
        for number, line in enumerate((ROOT / name).read_text().splitlines(), start=1):
            if DASHES.search(line):
                problems.append(f"{name}:{number}: dash: {line.strip()[:100]}")
            if name != "ANALYSIS_PLAN.md":
                for pattern in CONTRASTS:
                    for match in pattern.finditer(line):
                        problems.append(f"{name}:{number}: contrast by negation: {match.group(0)}")
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(f"{len(problems)} problems in the public texts")
    print(f"{len(tracked.stdout.split())} files checked: no dashes and no contrast by negation")


if __name__ == "__main__":
    main()
