"""Build the data quality tables of ANALYSIS_PLAN.md section 6 from the stored answers and WPP 2024.

Usage: uv run python scripts/quality.py

Writes data/derived/quality_by_year.csv (every country, year with data and sex) and
data/derived/quality_by_window.csv (every country, window of src/cayll/years.py and sex, with the rule outcomes),
and prints the both-sexes window table. As a cross-check, the ill-defined share built from the cause groups is
compared with the share that `who-europe-mcp` reports in each all-causes answer.
"""

from __future__ import annotations

import csv
from pathlib import Path

from cayll.quality import (
    Counts,
    completeness_class,
    enough_years,
    ill_defined_class,
    unspecified_age_flag,
    wpp_deaths,
    year_counts,
)
from cayll.server import ROOT, load
from cayll.years import COUNTRIES, SEXES, WINDOWS, YEARS

OUT = ROOT / "data" / "derived"


def fmt(value: float | None, digits: int = 4) -> str:
    return "" if value is None else f"{value:.{digits}f}"


def main() -> None:
    estimated = wpp_deaths()
    by_year: dict[tuple[str, int, str], Counts] = {}
    worst_gap = 0.0
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            for sex in SEXES:
                counts = year_counts(iso3, year, sex, estimated)
                by_year[(iso3, year, sex)] = counts
                reported = load(Path("deaths") / iso3 / str(year) / sex / "all.json")["ill_defined_share"]
                if reported is not None and counts.ill_defined_share is not None:
                    worst_gap = max(worst_gap, abs(reported - counts.ill_defined_share))
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "quality_by_year.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "iso3", "year", "sex", "icd_list", "registered_deaths", "wpp_deaths", "completeness",
                "ill_defined_deaths", "ill_defined_share", "unspecified_age_deaths", "unspecified_age_share",
            ]
        )  # fmt: skip
        for (iso3, year, sex), c in sorted(by_year.items()):
            writer.writerow(
                [
                    iso3, year, sex, c.lists[0], f"{c.registered:.0f}", f"{c.estimated:.0f}", fmt(c.completeness),
                    f"{c.ill_defined:.0f}", fmt(c.ill_defined_share), f"{c.unspecified_age:.0f}",
                    fmt(c.unspecified_age_share),
                ]
            )  # fmt: skip
    rows = []
    for window, per_country in WINDOWS.items():
        for iso3, years in per_country.items():
            for sex in SEXES:
                present = [y for y in years if (iso3, y, sex) in by_year]
                total = Counts()
                for y in present:
                    total = total + by_year[(iso3, y, sex)]
                rows.append(
                    {
                        "iso3": iso3,
                        "window": window,
                        "years": f"{years[0]}-{years[-1]}",
                        "years_present": len(present),
                        "enough_years": enough_years(len(present)),
                        "sex": sex,
                        "icd_lists": "+".join(total.lists),
                        "registered_deaths": f"{total.registered:.0f}",
                        "wpp_deaths": f"{total.estimated:.0f}",
                        "completeness": fmt(total.completeness),
                        "completeness_class": completeness_class(total.completeness),
                        "ill_defined_share": fmt(total.ill_defined_share),
                        "ill_defined_class": ill_defined_class(total.ill_defined_share),
                        "unspecified_age_share": fmt(total.unspecified_age_share),
                        "unspecified_age_caveat": unspecified_age_flag(total.unspecified_age_share),
                    }
                )
    with (OUT / "quality_by_window.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(by_year)} country-year-sex rows; largest gap to the server's ill-defined share: {worst_gap:.5f}")
    print("both sexes:")
    for r in rows:
        if r["sex"] == "ALL":
            print(
                f"  {r['iso3']} {r['window']:<12} {r['years']} ({r['years_present']} y, {r['icd_lists']:<7}) "
                f"completeness {r['completeness']} {r['completeness_class']:<8} ill-defined {r['ill_defined_share']} "
                f"{r['ill_defined_class']:<17} unspecified age {r['unspecified_age_share']}"
            )


if __name__ == "__main__":
    main()
