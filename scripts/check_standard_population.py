"""Check which European standard population WHO/Europe's HFA-MDB SDRs use (ANALYSIS_PLAN.md section 5).

Usage: uv run python scripts/check_standard_population.py

HFA-MDB's notes say only "standard European population structure". For every country-year that has both an
all-cause SDR in HFA-MDB (stored by scripts/pull_sdr.py) and registered deaths by age (stored by
scripts/pull_deaths.py), the script recomputes the all-cause SDR, both sexes, from those deaths and the UN WPP 2024
population, once with ESP 1976 and once with ESP 2013, and prints how far each lands from WHO/Europe's value.
WHO/Europe divides by the population that countries report, and this script by WPP's, so neither standard is
expected to match exactly; the check is which one lands close. The summary per standard is also written to
data/derived/standard_population_check.csv, so that the write-up can quote it.
"""

from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict

from cayll.server import RAW, ROOT
from cayll.standard import ESP_1976, ESP_2013, weights_for
from cayll.years import COUNTRIES, YEARS


def wpp_population() -> dict[tuple[str, int], dict[int, float]]:
    """Both-sexes WPP 2024 population by five-year group start, in persons."""
    out: dict[tuple[str, int], dict[int, float]] = defaultdict(dict)
    with (ROOT / "data" / "wpp" / "population_age5.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            out[(row["iso3"], int(row["year"]))][int(row["age_start"])] = float(row["total"]) * 1000
    return out


def hfa_sdr() -> dict[tuple[str, int], float]:
    """All-cause SDR, both sexes, per country and year, from the stored HFA-MDB answers."""
    out = {}
    for path in sorted((RAW / "sdr" / "HFAMDB_113").glob("data_*.json")):
        for row in json.loads(path.read_text())["result"]["rows"]:
            if row["country"] and row["value"] is not None:
                out[(row["country"], int(row["year"]))] = float(row["value"])
    return out


def sdr(deaths: dict, population: dict[int, float], standard: dict[int, int]) -> float:
    """Directly standardised rate per 100,000 on the coarsest groups that both deaths and population support."""
    death_starts = sorted(g["age_start"] for g in deaths["age_groups"])
    top = min(max(death_starts), 85 if standard is ESP_1976 else 95)
    starts = [0] + list(range(5, top + 1, 5))
    if not all(s in death_starts or s < 5 for s in starts[1:]):
        raise ValueError("deaths are not in five-year groups")
    known = sum(g["deaths"] for g in deaths["age_groups"])
    scale = (known + deaths["unspecified_age"]) / known
    d = {s: 0.0 for s in starts}
    p = {s: 0.0 for s in starts}
    for g in deaths["age_groups"]:
        d[max(s for s in starts if s <= g["age_start"])] += g["deaths"] * scale
    for start, persons in population.items():
        p[max(s for s in starts if s <= start)] += persons
    w = weights_for(standard, starts)
    return sum(w[s] * d[s] / p[s] for s in starts) / sum(w.values()) * 100_000


def main() -> None:
    population = wpp_population()
    reference = hfa_sdr()
    gaps: dict[str, list[float]] = {"ESP 1976": [], "ESP 2013": []}
    print("country year  HFA-MDB  ESP1976  ESP2013")
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            stored = RAW / "deaths" / iso3 / str(year) / "ALL" / "all.json"
            if (iso3, year) not in reference or not stored.exists():
                continue
            deaths = json.loads(stored.read_text())["result"]
            ours = {
                name: sdr(deaths, population[(iso3, year)], std)
                for name, std in (("ESP 1976", ESP_1976), ("ESP 2013", ESP_2013))
            }
            ref = reference[(iso3, year)]
            for name, value in ours.items():
                gaps[name].append(value / ref - 1)
            if year % 5 == 0 or year == YEARS[iso3][-1]:
                print(f"{iso3} {year}  {ref:8.1f} {ours['ESP 1976']:8.1f} {ours['ESP 2013']:8.1f}")
    with (ROOT / "data" / "derived" / "standard_population_check.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["standard", "country_years", "median_relative_difference", "median_absolute", "largest_absolute"]
        )
        for name, values in gaps.items():
            abs_values = [abs(v) for v in values]
            summary = [f"{statistics.median(values):+.3f}", f"{statistics.median(abs_values):.3f}"]
            writer.writerow([name, len(values), *summary, f"{max(abs_values):.3f}"])
            print(
                f"{name}: {len(values)} country-years, median relative difference {summary[0]}, "
                f"median absolute {summary[1]}, largest absolute {max(abs_values):.3f}"
            )


if __name__ == "__main__":
    main()
