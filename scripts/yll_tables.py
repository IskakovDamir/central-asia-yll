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

from cayll.groups import GROUP_ORDER
from cayll.server import ROOT
from cayll.years import COUNTRIES, SEXES, WINDOWS, YEARS
from cayll.yll import Yll, add_population, crude_rate, load_yll, standardised_rate, wpp_population

OUT = ROOT / "data" / "derived"


def registered() -> dict[tuple[str, int, str], tuple[str, float]]:
    with (OUT / "quality_by_year.csv").open(newline="") as handle:
        return {
            (r["iso3"], int(r["year"]), r["sex"]): (r["icd_list"], float(r["registered_deaths"]))
            for r in csv.DictReader(handle)
        }


def measures(y: Yll, population: dict[int, float]) -> dict[str, str]:
    return {
        "deaths": f"{y.deaths:.1f}",
        "yll": f"{y.yll:.1f}",
        "yll_per_death": f"{y.yll / y.deaths:.3f}" if y.deaths else "",
        "crude_rate": f"{crude_rate(y, population):.2f}",
        "standardised_rate": f"{standardised_rate(y, population):.2f}",
    }


def main(table: str) -> None:
    population = wpp_population()
    reg = registered()
    by_year: dict[tuple[str, int, str], dict[str, Yll]] = {}
    worst = 0.0
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            for sex in SEXES:
                groups = {g: load_yll(table, iso3, year, sex, g) for g in GROUP_ORDER}
                groups["all_causes"] = sum(groups.values(), Yll())
                by_year[(iso3, year, sex)] = groups
                worst = max(worst, abs(groups["all_causes"].deaths - reg[(iso3, year, sex)][1]))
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

    rows = []
    for window, per_country in WINDOWS.items():
        for iso3, years in per_country.items():
            for sex in SEXES:
                present = [y for y in years if (iso3, y, sex) in by_year]
                pop: dict[int, float] = {}
                sums: dict[str, Yll] = {g: Yll() for g in [*GROUP_ORDER, "all_causes"]}
                for year in present:
                    pop = add_population(pop, population[(iso3, year, sex)])
                    for group, y in by_year[(iso3, year, sex)].items():
                        sums[group] = sums[group] + y
                total = sums["all_causes"].yll
                ranked = sorted(GROUP_ORDER, key=lambda g: -sums[g].yll)
                for group, y in sums.items():
                    row = {
                        "iso3": iso3,
                        "window": window,
                        "years": f"{years[0]}-{years[-1]}",
                        "years_present": len(present),
                        "sex": sex,
                        "group": group,
                    }
                    row.update(measures(y, pop))
                    row["share_of_yll"] = f"{y.yll / total:.4f}" if total else ""
                    row["rank"] = ranked.index(group) + 1 if group in ranked and y.yll > 0 else ""
                    rows.append(row)
    with (OUT / f"yll_{table}_by_window.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(by_year)} country-year-sex combinations, {len(rows)} window rows")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "who_ghe")
