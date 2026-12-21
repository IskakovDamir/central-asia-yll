"""What amendment 11 of ANALYSIS_PLAN.md changed in the stored answers and in the derived tables.

Usage: uv run python scripts/amendment11_changes.py

Amendment 11 gave the residual group back the neonatal and postneonatal split of its deaths at age 0 where another
group had no deaths, and made the YLL calls concerned again. This script compares the manifest and the derived
tables of the commit of the amendment (BASE), which hold the results from before the correction, with those in the
working tree, and writes data/derived/amendment11_changes.csv with one row for each change:

- source manifest.csv: a YLL call whose arguments changed, with the hash of its arguments before and after, and the
  life table in the column `version`;
- any other source: a value of a column in COLUMNS that changed, with the value before and after. `version` holds
  the window or the variant of the row, and `period` its year or its years.

It reads the git history of the repository, so it needs a clone with that history, and no stored answer.
"""

from __future__ import annotations

import csv
import io
import json
import subprocess
from typing import Any

from cayll.manifest import YLL_TOOL
from cayll.server import ROOT

BASE = "a4f9a87"  # the commit of amendment 11; the tables of the commits after it are the corrected ones
DERIVED = ROOT / "data" / "derived"
OUT = DERIVED / "amendment11_changes.csv"
FIELDS = ["source", "version", "iso3", "period", "sex", "group", "column", "before", "after"]

# The columns compared in each table, and the columns that give the version, period and sex of a row
COLUMNS = {
    "yll_who_ghe_by_year.csv": ["yll", "standardised_rate"],
    "yll_gbd_by_year.csv": ["yll", "standardised_rate"],
    "yll_who_ghe_by_window.csv": ["yll", "standardised_rate", "share_of_yll", "rank"],
    "yll_gbd_by_window.csv": ["yll", "standardised_rate", "share_of_yll", "rank"],
    "yll_who_ghe_spread_by_window.csv": ["yll", "standardised_rate", "share_of_yll", "rank"],
    "section7_between.csv": ["standardised_rate", "rank_among_included"],
    "posthoc_between_sensitivity.csv": ["standardised_rate", "adjusted_rate", "rank", "adjusted_rank"],
}
VERSION = {"window": "window", "variant": "variant"}
PERIOD = ("year", "years")


def committed(path: str) -> list[dict[str, str]]:
    """The rows of a file as it stood at BASE."""
    command = ["git", "show", f"{BASE}:{path}"]
    text = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return list(csv.DictReader(io.StringIO(text)))


def current(path: str) -> list[dict[str, str]]:
    with (ROOT / path).open(newline="") as handle:
        return list(csv.DictReader(handle))


def describe(row: dict[str, str]) -> dict[str, str]:
    """The version, country, period, sex and group of a row of a derived table."""
    version = next((row[c] for c in VERSION if c in row), "")
    period = next((row[c] for c in PERIOD if c in row), "")
    return {
        "version": version,
        "iso3": row["iso3"],
        "period": period,
        "sex": row.get("sex", "ALL"),
        "group": row["group"],
    }


def manifest_changes() -> list[dict[str, Any]]:
    before = {r["path"]: r for r in committed("data/manifest.csv") if r["tool"] == YLL_TOOL}
    after = {r["path"]: r for r in current("data/manifest.csv") if r["tool"] == YLL_TOOL}
    if set(before) != set(after):
        raise SystemExit("the YLL rows of the manifest name other calls than at the commit of amendment 11")
    out = []
    for path, row in sorted(after.items()):
        if row["arguments_sha256"] == before[path]["arguments_sha256"]:
            continue
        query = json.loads(row["query"])
        out.append(
            {
                "source": "manifest.csv",
                "version": query["life_table"],
                "iso3": query["country"],
                "period": str(query["year"]),
                "sex": query["sex"],
                "group": query["cause_group"],
                "column": "arguments_sha256",
                "before": before[path]["arguments_sha256"],
                "after": row["arguments_sha256"],
            }
        )
    return out


def table_changes(name: str, columns: list[str]) -> list[dict[str, Any]]:
    path = f"data/derived/{name}"
    before, after = committed(path), current(path)
    keys = [tuple(describe(r).values()) for r in after]
    if [tuple(describe(r).values()) for r in before] != keys or len(set(keys)) != len(keys):
        raise SystemExit(f"{name} holds other rows than at the commit of amendment 11")
    out = []
    for old, new in zip(before, after, strict=True):
        for column in columns:
            if old[column] != new[column]:
                out.append(
                    {"source": name, **describe(new), "column": column, "before": old[column], "after": new[column]}
                )
    return out


def main() -> None:
    rows = manifest_changes()
    for name, columns in COLUMNS.items():
        rows += table_changes(name, columns)
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    counts: dict[str, int] = {}
    for r in rows:
        counts[f"{r['source']} {r['column']}"] = counts.get(f"{r['source']} {r['column']}", 0) + 1
    for key, count in counts.items():
        print(f"{count:6,} changed: {key}")
    print(f"wrote {OUT.relative_to(ROOT)} with {len(rows):,} rows")


if __name__ == "__main__":
    main()
