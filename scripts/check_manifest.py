"""Compare the stored answers under data/raw/ with the manifest of a commit, row by row.

Usage:
    uv run python scripts/check_manifest.py                # the manifest of the last commit
    uv run python scripts/check_manifest.py --commit REF   # the manifest of another commit

The pull scripts rewrite data/manifest.csv in the working tree, so a rebuild is compared with the committed version.
For every row the script computes the SHA-256 of the arguments in the stored answer and compares it, the tool and the
query with the row. For a YLL call the arguments are the deaths by age of a cause group, so the same hash means that
the rebuild passed the same deaths to the tool. The script fails when a call differs or when a stored answer has no
row, as happens when a cause group had no deaths before. It also counts the files that are the same byte for byte,
which only the copies on the author's machine are, since each file holds its retrieval time. Rows without a stored
answer are counted by folder and are no failure: the GBD step is optional.
"""

from __future__ import annotations

import argparse
import csv
import io
import subprocess

from cayll.manifest import FIELDS, compare
from cayll.server import ROOT


def committed_rows(commit: str) -> list[dict[str, str]]:
    command = ["git", "show", f"{commit}:data/manifest.csv"]
    text = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != FIELDS:
        raise SystemExit(f"the manifest of {commit} has other columns: {reader.fieldnames} (see amendment 10)")
    return list(reader)


def main(commit: str) -> None:
    rows = committed_rows(commit)
    found = compare(rows, ROOT)
    stored = len(rows) - found.missing.total()
    print(f"{len(rows):,} rows in the manifest of {commit}, {stored:,} with a stored answer on this machine")
    for folder, count in sorted(found.missing.items()):
        print(f"  no stored answer: {count:,} rows under {folder}")
    print(f"{found.same:,} calls have the tool, query and arguments of their row")
    print(f"{found.same_file:,} stored files are the same byte for byte")
    for row in found.different[:20]:
        print(f"  differs: {row['path']}")
    for path in found.unlisted[:20]:
        print(f"  no row: {path}")
    if found.different or found.unlisted:
        raise SystemExit(
            f"{len(found.different):,} calls differ and {len(found.unlisted):,} stored answers have no row"
        )
    if not stored:
        raise SystemExit("there is nothing to compare: run the pull scripts first")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", default="HEAD", help="commit whose manifest is used (default: HEAD)")
    main(parser.parse_args().commit)
