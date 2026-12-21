"""Render WRITEUP.md, writeup/SUMMARY.ru.md and paper/manuscript.md from their templates, and check them.

Usage:
    uv run python scripts/render_writeup.py          # writes the three documents and their logs
    uv run python scripts/render_writeup.py --check  # fails if a document or a log differs from a fresh render

Three things tie the text to the tables, and both modes run all three (src/cayll/writeup.py holds the lists):

1. Every result is a placeholder such as {{kaz_latest_completeness}} in a template, filled from the table, row and
   column that NUMBERS names, or a table built by TABLES. The render fails on a placeholder without a source, and
   writeup/numbers.csv lists every value of the three documents with its source.
2. A sentence that counts or ranks is listed in CLAIMS (the write-up and the Russian summary) or PAPER_CLAIMS (the
   manuscript) with the exact phrase that states it and a test against the tables. The render fails if the test fails
   or the phrase is no longer in the template. writeup/claims.csv and paper/claims.csv list them.
3. A number typed into a template by hand must match one of the forms in TYPED. Anything else fails. A range of
   years is no such form, so every period comes from a table. A placeholder whose name holds a year, such as
   {{kaz_circ_2008}}, must stand in a paragraph that names that year.

Statements that are not in CLAIMS or PAPER_CLAIMS are not tested: the script cannot tell whether a sentence without a
count or a rank says more than its numbers support. scripts/build_paper.py turns paper/manuscript.md into the PDF.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

from cayll import writeup
from cayll.server import ROOT
from cayll.writeup import (
    CLAIMS,
    DOCUMENTS,
    NUMBERS,
    PAPER_CLAIMS,
    TABLES,
    TYPED,
    key_years_not_typed,
    style,
    typed_numbers,
)

LOG = ROOT / "writeup" / "numbers.csv"
CLAIMS_LOG = ROOT / "writeup" / "claims.csv"
PAPER_CLAIMS_LOG = ROOT / "paper" / "claims.csv"


def render(document: str) -> tuple[str, list[dict[str, str]]]:
    lang, path, _ = DOCUMENTS[document]
    writeup.LANG = lang
    template = path.read_text()
    stray = typed_numbers(template)
    if stray:
        raise SystemExit(f"{path.name}: numbers typed by hand that TYPED does not allow: {stray}")
    unnamed = key_years_not_typed(template)
    if unnamed:
        raise SystemExit(f"{path.name}: placeholders of a year that their paragraph does not name: {unnamed}")
    values: dict[str, str] = {}
    log = []
    for key in sorted(set(re.findall(r"\{\{([a-z0-9_]+)\}\}", template))):
        if key in TABLES:
            values[key], where = TABLES[key]()
            log.append({"key": key, "value": "(a table of the text)", "raw": "", "source": where})
        elif key in NUMBERS:
            getter, how = NUMBERS[key]
            raw, where = getter()
            values[key] = style(how(raw))
            log.append({"key": key, "value": how(raw), "raw": repr(raw), "source": where})
        else:
            raise SystemExit(f"placeholder {{{{{key}}}}} has no source in NUMBERS or TABLES")
    return re.sub(r"\{\{([a-z0-9_]+)\}\}", lambda m: values[m.group(1)], template), log


def check_claims() -> list[dict[str, str]]:
    templates = {document: d.template.read_text() for document, d in DOCUMENTS.items()}
    log = []
    for en, ru, test, where in CLAIMS:
        for document, phrase in (("writeup", en), ("summary", ru)):
            if phrase and phrase not in templates[document]:
                raise SystemExit(f"claim not found in {DOCUMENTS[document].template.name}: {phrase!r}")
        if not test():
            raise SystemExit(f"claim does not hold against the tables: {en!r}")
        log.append({"phrase_en": en, "phrase_ru": ru, "tested_against": where, "holds": "True"})
    return log


def check_paper_claims() -> list[dict[str, str]]:
    template = DOCUMENTS["paper"].template.read_text()
    log = []
    for phrase, test, where in PAPER_CLAIMS:
        if phrase not in template:
            raise SystemExit(f"claim not found in {DOCUMENTS['paper'].template.name}: {phrase!r}")
        if not test():
            raise SystemExit(f"claim of the manuscript does not hold against the tables: {phrase!r}")
        log.append({"phrase": phrase, "tested_against": where, "holds": "True"})
    return log


def write_csv(path: Path, fields: list[str], rows_: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows_)


def main() -> None:
    check = "--check" in sys.argv
    claims = check_claims()
    paper_claims = check_paper_claims()
    logs: dict[str, dict[str, str]] = {}
    for document, (_, _, output) in DOCUMENTS.items():
        rendered, log = render(document)
        logs.update({row["key"]: row for row in log})
        name = output.relative_to(ROOT)
        if check:
            if not output.exists() or output.read_text() != rendered:
                raise SystemExit(f"{name} differs from a fresh render; run scripts/render_writeup.py")
            print(f"{name} matches the tables ({len(log)} placeholders, no other typed number)")
        else:
            output.write_text(rendered)
            print(f"wrote {name} with {len(log)} placeholders")
    typed = [{"key": "(typed by hand)", "value": pattern, "raw": "", "source": what} for pattern, what in TYPED]
    numbers = sorted(logs.values(), key=lambda r: r["key"]) + typed
    files = (
        (LOG, ["key", "value", "raw", "source"], numbers),
        (CLAIMS_LOG, ["phrase_en", "phrase_ru", "tested_against", "holds"], claims),
        (PAPER_CLAIMS_LOG, ["phrase", "tested_against", "holds"], paper_claims),
    )
    for path, fields, expected in files:
        if not check:
            write_csv(path, fields, expected)
            continue
        if not path.exists():
            raise SystemExit(f"{path.relative_to(ROOT)} is missing; run scripts/render_writeup.py")
        with path.open(newline="") as handle:
            if list(csv.DictReader(handle)) != expected:
                raise SystemExit(f"{path.relative_to(ROOT)} is out of date; run scripts/render_writeup.py")
    print(f"{len(claims)} claims of the write-up and {len(paper_claims)} of the manuscript hold against the tables")


if __name__ == "__main__":
    main()
