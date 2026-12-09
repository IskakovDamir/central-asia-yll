"""Build the YLL tables of ANALYSIS_PLAN.md section 5 from the stored compute_years_of_life_lost answers.

Usage: uv run python scripts/yll_tables.py [who_ghe|gbd]

Writes data/derived/yll_<table>_by_year.csv and data/derived/yll_<table>_by_window.csv: deaths, YLL, YLL per death,
crude and age-standardised (ESP 1976) YLL rates per 100,000 for every cause group and for all causes, plus each
group's share of all-cause YLL and its rank by YLL within the country, window and sex (rank 1 is the largest; all
19 groups are ranked, as section 5 says). Before writing, it checks that the deaths behind each country, year and
sex add up to the registered all-cause deaths in data/derived/quality_by_year.csv.
"""

from __future__ import annotations

import csv
import sys

from cayll.gbd import has_gbd_life_table_answers
from cayll.server import ROOT
from cayll.tables import measures, window_rows, year_ylls
from cayll.years import WINDOWS
from cayll.yll import wpp_population

OUT = ROOT / "data" / "derived"


def registered() -> dict[tuple[str, int, str], tuple[str, float]]:
    with (OUT / "quality_by_year.csv").open(newline="") as handle:
        return {
            (r["iso3"], int(r["year"]), r["sex"]): (r["icd_list"], float(r["registered_deaths"]))
            for r in csv.DictReader(handle)
        }


def main(table: str) -> None:
    if table == "gbd" and not has_gbd_life_table_answers():
        raise SystemExit("no answers under data/raw/yll/gbd; run scripts/pull_yll.py --gbd first (docs/gbd-request.md)")
    population = wpp_population()
    reg = registered()
    by_year = year_ylls(table)
    worst = max(abs(groups["all_causes"].deaths - reg[key][1]) for key, groups in by_year.items())
    print(f"largest gap between summed group deaths and registered all-cause deaths: {worst:.3f}")
    if worst > 0.5:
        raise SystemExit("group deaths do not add up to all causes; stopping")

    with (OUT / f"yll_{table}_by_year.csv").open("w", newline="") as handle:
        writer = None
        for (iso3, year, sex), groups in sorted(by_year.items()):
            pop = population[(iso3, year, sex)]
            for group, y in groups.items():
                row = {"iso3": iso3, "year": year, "sex": sex, "icd_list": reg[(iso3, year, sex)][0], "group": group}
                row.update(measures(y, pop))
                if writer is None:
                    writer = csv.DictWriter(handle, fieldnames=list(row))
                    writer.writeheader()
                writer.writerow(row)

    rows = window_rows(by_year, population, WINDOWS)
    with (OUT / f"yll_{table}_by_window.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(by_year)} country-year-sex combinations, {len(rows)} window rows")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "who_ghe")
