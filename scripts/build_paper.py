"""Build paper/manuscript.pdf from paper/manuscript.template.md, and record what it was built from.

Usage:
    uv run --with pypandoc_binary==1.17 python scripts/build_paper.py          # render, convert, compile, record
    uv run --with pypandoc_binary==1.17 python scripts/build_paper.py --final  # the PDF to upload (see below)
    uv run python scripts/build_paper.py --check  # fails if paper/build.json no longer matches the inputs or the PDF

The build needs pandoc, which the pypandoc_binary wheel brings, and tectonic on PATH (or its path in $TECTONIC).
tectonic downloads the TeX packages it needs on the first run and caches them ($TECTONIC_CACHE_DIR sets where).

1. scripts/render_writeup.py renders every document, paper/manuscript.md among them, from data/derived/. It fails on
   a placeholder without a source, a claim that does not hold, or a number typed by hand outside TYPED.
2. pandoc turns paper/manuscript.md into LaTeX in paper/build/ (not in git): citeproc with paper/references.bib in
   pandoc's built-in Chicago author-date style, the filter paper/filter.lua and the header paper/header.tex, on A4
   paper in 11pt. It fails on any warning, such as a citation key missing from the .bib.
3. tectonic compiles the LaTeX in the repository root, where it looks for the figures (-Z search-path), and the PDF is
   copied to paper/manuscript.pdf. A character that the font lacks fails the build.
4. paper/build.json records the SHA-256 of every input (the Markdown, the .bib, the header, the filter, this script
   and each figure the text shows), the SHA-256 of the PDF, the mode, the date of the build and the versions of pandoc,
   tectonic and tectonic's bundle. tests/test_paper_build.py runs the same comparison as --check in CI, so a PDF older
   than its inputs fails CI.

The build is reproducible: tectonic writes BUILD_DATE (through SOURCE_DATE_EPOCH) where it would write the time of the
run, so a rebuild from the same inputs with the same tools gives the SHA-256 that build.json records. BUILD_DATE is
also the date on the title page of the draft; change it when the text changes.

A draft carries "Draft for submission to medRxiv. Not peer reviewed." on every page and the date of the draft on its
title page. --final leaves both out (medRxiv stamps its own notice) and refuses to build while the text still holds a
bracketed note for the author or an abstract of more than ABSTRACT_WORDS words.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import UTC, date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
MANUSCRIPT = PAPER / "manuscript.md"
BIB = PAPER / "references.bib"
HEADER = PAPER / "header.tex"
FILTER = PAPER / "filter.lua"
SCRIPT = Path(__file__).resolve()
PDF = PAPER / "manuscript.pdf"
RECORD = PAPER / "build.json"
BUILD = PAPER / "build"
PYPANDOC = "pypandoc_binary==1.17"
COMMAND = f"uv run --with {PYPANDOC} python scripts/build_paper.py"
BUILD_DATE = date(2026, 12, 21)  # the date of the draft on its title page, and SOURCE_DATE_EPOCH for tectonic
ABSTRACT_WORDS = 300  # the longest abstract the manuscript allows itself, labels of its parts included
AUTHOR_NOTES = re.compile(r"\[(?:To be completed|To be confirmed|the tag is fixed|An expert reader)[^\]]*\]")

IMAGE = re.compile(r"!\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*<?([^)\s>]+)")  # the path of a Markdown image
CITATION = re.compile(r"(?<![\w.])@\w")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.DOTALL)
PANDOC_OPTIONS = [
    "--from=markdown",
    "--to=latex",
    "--standalone",
    "--citeproc",  # before the filter, so that the filter also sees the reference list
    f"--lua-filter={FILTER.relative_to(ROOT)}",
    f"--include-in-header={HEADER.relative_to(ROOT)}",
    "--metadata=link-citations:true",
    "--metadata=lang:en-GB",
    "--variable=documentclass:article",
    "--variable=fontsize:11pt",
    "--variable=papersize:a4",
    "--variable=geometry:margin=2.5cm",
    "--variable=colorlinks:true",
    "--variable=linkcolor:black",
    "--variable=citecolor:black",
    "--variable=urlcolor:NavyBlue",
    "--fail-if-warnings",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def name(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def resolve(src: str) -> Path:
    """An image path as paper/filter.lua reads it: beside paper/manuscript.md, as GitHub does, or from the root."""
    if src.startswith("/"):
        return Path(src)
    if src.startswith("../"):
        return (ROOT / src[3:]).resolve()
    beside = (PAPER / src).resolve()
    return beside if beside.exists() else (ROOT / src).resolve()


def figures(markdown: str) -> list[Path]:
    """The image files that the manuscript shows, in the order of the text."""
    return list(dict.fromkeys(resolve(src) for src in IMAGE.findall(CODE.sub(" ", markdown))))


def inputs() -> dict[str, str]:
    """The SHA-256 of every file the PDF is built from, by its path in the repository."""
    paths = [MANUSCRIPT, *([BIB] if BIB.exists() else []), HEADER, FILTER, SCRIPT, *figures(MANUSCRIPT.read_text())]
    missing = [str(path) for path in paths if not path.exists()]
    if missing:
        raise SystemExit(f"inputs of the PDF are missing: {missing}")
    return {name(path): sha256(path) for path in paths}


def stale() -> list[str]:
    """What differs between paper/build.json and the files as they are now (empty if the PDF is current)."""
    recorded = json.loads(RECORD.read_text())
    now = inputs()
    problems = [f"{path}: a new input since the PDF was built" for path in now if path not in recorded["inputs"]]
    problems += [f"{path}: no longer an input" for path in recorded["inputs"] if path not in now]
    problems += [
        f"{path}: changed since the PDF was built"
        for path, digest in now.items()
        if path in recorded["inputs"] and recorded["inputs"][path] != digest
    ]
    for path, digest in recorded["output"].items():
        if not (ROOT / path).exists() or sha256(ROOT / path) != digest:
            problems.append(f"{path}: differs from the PDF that the build recorded")
    return problems


def abstract_words(markdown: str) -> int:
    """Words of the abstract, from its first part to the keywords, the labels of its parts included."""
    found = re.search(r"^# Abstract\s*$(.*?)^\*\*Keywords:\*\*", markdown, flags=re.MULTILINE | re.DOTALL)
    if not found:
        raise SystemExit(f"{name(MANUSCRIPT)} has no '# Abstract' followed by '**Keywords:**'")
    return len(found.group(1).split())


def final_problems(markdown: str) -> list[str]:
    """What stops the PDF that is uploaded to medRxiv: notes left for the author and a long abstract."""
    problems = [f"a note for the author is still in the text: {note[:80]}" for note in AUTHOR_NOTES.findall(markdown)]
    words = abstract_words(markdown)
    if words > ABSTRACT_WORDS:
        problems.append(f"the abstract has {words} words, more than {ABSTRACT_WORDS}")
    return problems


def tectonic_bundle() -> dict[str, str]:
    """The bundle of TeX files that tectonic used, by its address and digest, as its cache records them."""
    cache = os.environ.get("TECTONIC_CACHE_DIR")
    folder = Path(cache) / "bundles" / "hashes" if cache else None
    if not folder or not folder.is_dir():
        return {}
    found = {}
    for path in sorted(folder.iterdir()):
        if path.suffix == ".tar":  # files named after the address, with ":" and "/" written as ",58," and ",47,"
            address = path.name.replace(",58,", ":").replace(",47,", "/")
            found[address] = path.read_text().strip()
    return found


def emails(*paths: Path) -> list[str]:
    """Email addresses in the files of the manuscript: correspondence goes through the repository's issue tracker."""
    return [f"{name(p)}: {m}" for p in paths if p.exists() for m in EMAIL.findall(CODE.sub(" ", p.read_text()))]


def run(command: list[str], env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False, env=env)
    if result.returncode != 0:
        print(result.stdout, result.stderr, sep="\n", file=sys.stderr)
        raise SystemExit(f"failed: {' '.join(map(str, command))}")
    return result


def tectonic() -> str:
    found = os.environ.get("TECTONIC") or shutil.which("tectonic")
    if not found:
        raise SystemExit("tectonic is not on PATH; install it (https://tectonic-typesetting.github.io) or set TECTONIC")
    return found


def build(final: bool = False) -> None:
    try:
        import pypandoc
    except ImportError:
        raise SystemExit(f"pandoc comes from {PYPANDOC}; run: {COMMAND}") from None
    pandoc = pypandoc.get_pandoc_path()
    run([sys.executable, "scripts/render_writeup.py"])
    markdown = MANUSCRIPT.read_text()
    words = abstract_words(markdown)
    if words > ABSTRACT_WORDS:
        raise SystemExit(f"the abstract has {words} words, more than {ABSTRACT_WORDS}")
    if final and final_problems(markdown):
        raise SystemExit("not ready for upload:\n" + "\n".join(final_problems(markdown)))
    found = emails(MANUSCRIPT, BIB)
    if found:
        raise SystemExit(f"an email address is in the manuscript; use the repository's issue tracker: {found}")
    if CITATION.search(CODE.sub(" ", markdown)) and not BIB.exists():
        raise SystemExit(f"the manuscript cites sources and {name(BIB)} does not exist")
    BUILD.mkdir(exist_ok=True)
    tex = BUILD / "manuscript.tex"
    mode = BUILD / "mode.tex"  # read by paper/header.tex: \paperfinal leaves out the notice of the draft
    mode.write_text("\\def\\paperfinal{}\n" if final else "% a draft\n")
    bibliography = [f"--bibliography={name(BIB)}"] if BIB.exists() else []
    when = [] if final else [f"--metadata=date:Draft of {BUILD_DATE.day} {BUILD_DATE:%B %Y}"]
    run([pandoc, name(MANUSCRIPT), f"--include-in-header={name(mode)}", *PANDOC_OPTIONS, *bibliography, *when,
         f"--output={name(tex)}"])  # fmt: skip
    epoch = int(datetime(BUILD_DATE.year, BUILD_DATE.month, BUILD_DATE.day, tzinfo=UTC).timestamp())
    environment = {**os.environ, "SOURCE_DATE_EPOCH": str(epoch), "TZ": "UTC"}  # the same PDF in every time zone
    run([tectonic(), "--keep-logs", "--chatter=minimal", "-Z", "search-path=.", f"--outdir={name(BUILD)}", name(tex)],
        env=environment)  # fmt: skip
    log = (BUILD / "manuscript.log").read_text(errors="replace")
    missing = sorted(set(re.findall(r"Missing character: There is no (.+?) in font", log)))
    if missing:
        raise SystemExit(f"the font has no glyph for {missing}; see {name(BUILD / 'manuscript.log')}")
    overfull = re.findall(r"Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide\)", log)
    wide = [float(points) for points in overfull if float(points) > 1]
    if wide:
        print(f"note: {len(wide)} lines run into the margin by more than 1pt (at most {max(wide):.1f}pt)")
    shutil.copyfile(BUILD / "manuscript.pdf", PDF)
    record = {
        "built_by": COMMAND + (" --final" if final else ""),
        "checked_by": "tests/test_paper_build.py and scripts/build_paper.py --check",
        "mode": "final" if final else "draft",
        "build_date": BUILD_DATE.isoformat(),
        "source_date_epoch": epoch,
        "inputs": inputs(),
        "output": {name(PDF): sha256(PDF)},
        "tools": {
            "pandoc": pypandoc.get_pandoc_version(),
            "pypandoc_binary": PYPANDOC.split("==")[1],
            "tectonic": run([tectonic(), "--version"]).stdout.split()[-1],
            "tectonic_bundle": tectonic_bundle() or "not found in $TECTONIC_CACHE_DIR",
            "citation_style": "pandoc's built-in Chicago Manual of Style author-date",
        },
    }
    RECORD.write_text(json.dumps(record, indent=2) + "\n")
    print(f"wrote {name(PDF)} and {name(RECORD)} ({len(record['inputs'])} inputs)")


def main() -> None:
    if "--check" not in sys.argv:
        build(final="--final" in sys.argv)
        return
    if not RECORD.exists():
        raise SystemExit(f"{name(RECORD)} does not exist; run: {COMMAND}")
    problems = stale()
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(f"the PDF is out of date; run: {COMMAND}")
    print(f"{name(PDF)} was built from the current inputs")


if __name__ == "__main__":
    main()
