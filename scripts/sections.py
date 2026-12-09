"""Comparisons of section 7 and sensitivity analyses of section 9 (ANALYSIS_PLAN.md, amendment 6).

Usage: uv run python scripts/sections.py

Main analysis: YLL with the WHO GHE loss function, early against latest window. Sensitivity analyses:
gbd_life_table (GBD 2023 reference life table), pre_pandemic (pre-pandemic windows in place of the latest, except
Turkmenistan) and ill_defined_spread (ill-defined deaths spread over the disease groups). Writes to data/derived/:
section7_within.csv and section7_between.csv for the main analysis, section9_<name>_within.csv and
section9_<name>_between.csv for each sensitivity analysis, yll_who_ghe_spread_by_window.csv (the window table with
ill-defined deaths spread), section9_differences.csv and section9_rank_correlations.csv.

The gbd_life_table analysis needs the answers computed with IHME's reference life table (scripts/pull_yll.py --gbd),
which IHME does not allow to be redistributed. Without them the script skips that analysis: it leaves
section9_gbd_life_table_within.csv and section9_gbd_life_table_between.csv as they are and keeps the gbd_life_table
rows that section9_differences.csv and section9_rank_correlations.csv already hold.
"""

from __future__ import annotations

import csv
from collections import Counter
from typing import Any

from cayll.compare import between, differences, quality, within
from cayll.gbd import has_gbd_life_table_answers
from cayll.server import ROOT
from cayll.tables import window_rows, year_ylls
from cayll.years import WINDOWS
from cayll.yll import wpp_population

OUT = ROOT / "data" / "derived"
MAIN_WINDOWS = {"early": WINDOWS["early"], "latest": WINDOWS["latest"]}
PRE_PANDEMIC_WINDOWS = {"early": WINDOWS["early"], "latest": {**WINDOWS["latest"], **WINDOWS["pre_pandemic"]}}


def write(name: str, rows: list[dict[str, Any]]) -> None:
    with (OUT / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def kept(name: str, sensitivity: str) -> list[dict[str, Any]]:
    """The rows that a table in data/derived/ already holds for one sensitivity analysis."""
    with (OUT / name).open(newline="") as handle:
        return [r for r in csv.DictReader(handle) if r["sensitivity"] == sensitivity]


def main() -> None:
    population = wpp_population()
    q = quality()
    ghe = year_ylls("who_ghe")
    main_rows = window_rows(ghe, population, MAIN_WINDOWS)
    main_w, main_b = within(main_rows, q), between(main_rows, q)
    write("section7_within.csv", main_w)
    write("section7_between.csv", main_b)

    spread_rows = window_rows(year_ylls("who_ghe", spread=True), population, MAIN_WINDOWS)
    write("yll_who_ghe_spread_by_window.csv", spread_rows)
    sensitivities = {
        "pre_pandemic": window_rows(ghe, population, PRE_PANDEMIC_WINDOWS),
        "ill_defined_spread": spread_rows,
    }
    found, correlations = [], []
    if has_gbd_life_table_answers():
        sensitivities = {"gbd_life_table": window_rows(year_ylls("gbd"), population, MAIN_WINDOWS), **sensitivities}
    else:
        print("no answers under data/raw/yll/gbd: the gbd_life_table analysis is skipped and its tables are kept")
        found = kept("section9_differences.csv", "gbd_life_table")
        correlations = kept("section9_rank_correlations.csv", "gbd_life_table")
    for name, rows in sensitivities.items():
        w, b = within(rows, q), between(rows, q)
        write(f"section9_{name}_within.csv", w)
        write(f"section9_{name}_between.csv", b)
        f, c = differences(name, main_rows, rows, main_w, w, main_b, b)
        found += f
        correlations += c
    write("section9_differences.csv", found)
    write("section9_rank_correlations.csv", correlations)

    print("section 7, item 1, both sexes, all causes:")
    for r in main_w:
        if r["sex"] == "ALL" and r["group"] == "all_causes":
            print(
                f"  {r['iso3']} {r['early_years']} -> {r['latest_years']}: rate {r['early_rate']} -> {r['latest_rate']} "
                f"(ratio {r['rate_ratio']}, usable {r['rate_change_usable']})"
            )
    print(
        "section 9, differences by sensitivity and kind:", dict(Counter((f["sensitivity"], f["kind"]) for f in found))
    )
    for name in sorted({c["sensitivity"] for c in correlations}):
        rhos = [float(c["spearman"]) for c in correlations if c["sensitivity"] == name]
        print(f"  {name}: rank correlation with the main analysis from {min(rhos):.3f} to {max(rhos):.3f}")


if __name__ == "__main__":
    main()
