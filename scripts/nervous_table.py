"""Post hoc (amendment 4): table of nervous system deaths beside circulatory deaths, every ICD-10 country-year.

Usage: uv run python scripts/nervous_table.py

Reads the answers stored by scripts/pull_nervous.py and the cause groups of src/cayll/deaths.py and writes
data/derived/posthoc_nervous_system.csv: registered deaths from all causes, from the three circulatory groups
(ischaemic heart disease, cerebrovascular disease, other circulatory diseases, together I00-I99), from G00-G99,
G93 and G31, and from the residual group "all other diseases", each also as a share of all causes. G93 and G31
are empty for list 101 years, which cannot isolate them.
"""

from __future__ import annotations

import csv
from pathlib import Path

from cayll.deaths import group_deaths
from cayll.server import RAW, ROOT, load, slug
from cayll.years import COUNTRIES, SEXES, YEARS

CIRCULATORY = ("ihd", "cerebrovascular", "other_circulatory")


def stored_total(iso3: str, year: int, sex: str, query: str) -> float | None:
    path = Path("posthoc") / "nervous" / iso3 / str(year) / sex / f"{slug(query)}.json"
    return float(load(path)["total"]) if (RAW / path).exists() else None


def main() -> None:
    rows = []
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            for sex in SEXES:
                nervous = stored_total(iso3, year, sex, "G00-G99")
                if nervous is None:
                    continue
                icd_list, groups, answer = group_deaths(iso3, year, sex)
                total = float(answer["total"])
                values = {
                    "circulatory": sum(groups[g].total for g in CIRCULATORY),
                    "nervous_g00_g99": nervous,
                    "g93": stored_total(iso3, year, sex, "G93"),
                    "g31": stored_total(iso3, year, sex, "G31"),
                    "all_other": groups["all_other"].total,
                }
                row: dict[str, object] = {"iso3": iso3, "year": year, "icd_list": icd_list, "sex": sex}
                row["all_causes"] = f"{total:.0f}"
                for name, value in values.items():
                    row[name] = "" if value is None else f"{value:.0f}"
                    row[f"{name}_share"] = "" if value is None else f"{value / total:.4f}"
                rows.append(row)
    out = ROOT / "data" / "derived" / "posthoc_nervous_system.csv"
    with out.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} rows")
    for r in rows:
        if r["sex"] == "ALL":
            print(
                f"{r['iso3']} {r['year']} {r['icd_list']}  circulatory {r['circulatory_share']}  "
                f"G00-G99 {r['nervous_g00_g99_share']}  G93 {r['g93_share'] or '-':>6}  G31 {r['g31_share'] or '-':>6}  "
                f"all other {r['all_other_share']}"
            )


if __name__ == "__main__":
    main()
