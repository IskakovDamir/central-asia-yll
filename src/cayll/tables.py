"""YLL by country, year, sex and group from the stored answers, and the window tables built from them.

Used by scripts/yll_tables.py for the main tables and by scripts/sections.py for the comparisons of section 7 and
the sensitivity analyses of section 9 (amendment 6).
"""

from __future__ import annotations

import json
from typing import Any

from cayll.groups import GROUP_ORDER
from cayll.server import RAW
from cayll.years import COUNTRIES, SEXES, YEARS
from cayll.yll import Yll, add_population, age_start, bucket, crude_rate, standardised_rate

ByYear = dict[tuple[str, int, str], dict[str, Yll]]
INJURIES = ("transport", "suicide", "homicide", "other_external")
DISEASES = tuple(g for g in GROUP_ORDER if g != "ill_defined" and g not in INJURIES)


def _answer(table: str, iso3: str, year: int, sex: str, group: str) -> dict[str, Any] | None:
    path = RAW / "yll" / table / iso3 / str(year) / sex / f"{group}.json"
    return json.loads(path.read_text())["result"] if path.exists() else None


def _from_rows(rows: dict[str, dict[str, float]]) -> Yll:
    out = Yll(yll=sum(r["yll"] for r in rows.values()), deaths=sum(r["deaths"] for r in rows.values()))
    for label, r in rows.items():
        out.by_age[bucket(age_start(label))] += r["yll"]
    return out


def spread_ill_defined(answers: dict[str, dict[str, Any] | None]) -> dict[str, Yll]:
    """Section 9, item 3: move ill-defined deaths and YLL to the disease groups, age group by age group."""
    rows: dict[str, dict[str, dict[str, float]]] = {}
    labels: set[tuple[str, ...]] = set()
    for group, answer in answers.items():
        by_age = answer["by_age"] if answer else []
        rows[group] = {r["age_group"]: {"deaths": float(r["deaths"]), "yll": float(r["yll"])} for r in by_age}
        if by_age:
            labels.add(tuple(r["age_group"] for r in by_age))
    if len(labels) > 1:
        raise ValueError(f"groups use different age groups: {labels}")
    for label, ill in list(rows["ill_defined"].items()):
        base = {g: rows[g].get(label, {"deaths": 0.0})["deaths"] for g in DISEASES}
        total = sum(base.values())
        if total <= 0:
            continue
        for g, deaths in base.items():
            if deaths <= 0:
                continue
            target = rows[g].setdefault(label, {"deaths": 0.0, "yll": 0.0})
            target["deaths"] += ill["deaths"] * deaths / total
            target["yll"] += ill["yll"] * deaths / total
        rows["ill_defined"][label] = {"deaths": 0.0, "yll": 0.0}
    return {g: _from_rows(r) for g, r in rows.items()}


def year_ylls(table: str, spread: bool = False) -> ByYear:
    """Yll for every country, year with data, sex and group (plus "all_causes")."""
    out: ByYear = {}
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            for sex in SEXES:
                answers = {g: _answer(table, iso3, year, sex, g) for g in GROUP_ORDER}
                if spread:
                    groups = spread_ill_defined(answers)
                else:
                    groups = {g: Yll.from_answer(a) if a else Yll() for g, a in answers.items()}
                groups["all_causes"] = sum(groups.values(), Yll())
                out[(iso3, year, sex)] = groups
    return out


def measures(y: Yll, population: dict[int, float]) -> dict[str, str]:
    return {
        "deaths": f"{y.deaths:.1f}",
        "yll": f"{y.yll:.1f}",
        "yll_per_death": f"{y.yll / y.deaths:.3f}" if y.deaths else "",
        "crude_rate": f"{crude_rate(y, population):.2f}",
        "standardised_rate": f"{standardised_rate(y, population):.2f}",
    }


def window_rows(
    by_year: ByYear, population: dict[tuple[str, int, str], dict[int, float]], windows: dict[str, dict[str, list[int]]]
) -> list[dict[str, Any]]:
    """Window table: YLL, rates, share of all-cause YLL and rank by YLL for every group (rank 1 is the largest)."""
    rows = []
    for window, per_country in windows.items():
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
                    row: dict[str, Any] = {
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
    return rows
