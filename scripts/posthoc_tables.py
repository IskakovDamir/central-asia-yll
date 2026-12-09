"""Build the tables added after the two reviews of the write-up (ANALYSIS_PLAN.md, amendments 7 and 8).

Usage: uv run python scripts/posthoc_tables.py

Run it after scripts/sections.py and scripts/sdr_ratios.py. It reads the stored answers under data/raw/ and the
tables already in data/derived/ (the committed GBD comparison tables included), and needs no file from IHME.
src/cayll/posthoc.py says what each table holds. sources.csv describes the answers stored on the machine the
script runs on, so it lacks the row of IHME's life table where the GBD steps were not run. Before writing, the
script checks that the List 1 categories of each country, window and sex add up to the registered deaths in
data/derived/quality_by_window.csv.
"""

from __future__ import annotations

import csv

from cayll import posthoc

TABLES = {
    "posthoc_death_shares_by_year.csv": posthoc.death_shares,
    "posthoc_kazakhstan_by_age.csv": posthoc.kazakhstan_by_age,
    "posthoc_covid_codes.csv": posthoc.covid_codes,
    "posthoc_sdr_all_cause_periods.csv": posthoc.sdr_periods,
    "posthoc_benchmarks.csv": posthoc.benchmarks,
    "posthoc_between_sensitivity.csv": posthoc.between_sensitivity,
    "posthoc_shares_circulatory_combined.csv": posthoc.combined_shares,
    "posthoc_circulatory_combined_change.csv": posthoc.circulatory_change,
    "posthoc_uzbekistan_i11.csv": posthoc.uzbekistan_i11,
    "list1_ranking.csv": posthoc.list1_ranking,
    "results_by_sex.csv": posthoc.results_by_sex,
    "gbd_disagreement_counts.csv": posthoc.gbd_disagreement_counts,
    "sources.csv": posthoc.sources,
}


def check_list1(rows: list[posthoc.Row]) -> None:
    registered = {
        (r["iso3"], r["sex"]): float(r["registered_deaths"])
        for r in posthoc.read("quality_by_window.csv")
        if r["window"] == "latest"
    }
    for key, expected in registered.items():
        total = sum(float(r["deaths"]) for r in rows if (r["iso3"], r["sex"]) == key)
        if abs(total - expected) > 0.5:
            raise SystemExit(f"List 1 categories of {key} add up to {total:.0f}, registered deaths {expected:.0f}")


def main() -> None:
    for name, build in TABLES.items():
        rows = build()
        if name == "list1_ranking.csv":
            check_list1(rows)
        with (posthoc.DERIVED / name).open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print(f"{name}: {len(rows)} rows")


if __name__ == "__main__":
    main()
