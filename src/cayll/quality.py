"""Data quality per country, year and window: the completeness rules of ANALYSIS_PLAN.md section 6.

Registered deaths, ill-defined deaths and deaths of unspecified age come from the stored `get_deaths_by_age`
answers (through `cayll.deaths.group_deaths`); estimated deaths come from UN WPP 2024. Window figures are ratios of
sums over the years of the window that have data, as section 3 sums deaths and population over a window.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from dataclasses import dataclass

from cayll.deaths import group_deaths
from cayll.server import ROOT

WPP_COLUMN = {"MALE": "male", "FEMALE": "female", "ALL": "total"}


def wpp_deaths() -> dict[tuple[str, int, str], float]:
    """WPP 2024 estimated deaths, all ages, by country, year and sex (MALE, FEMALE, ALL), in persons."""
    out: dict[tuple[str, int, str], float] = defaultdict(float)
    with (ROOT / "data" / "wpp" / "deaths_age5.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            for sex, column in WPP_COLUMN.items():
                out[(row["iso3"], int(row["year"]), sex)] += float(row[column]) * 1000
    return dict(out)


@dataclass
class Counts:
    """Death counts behind the quality measures for one country, sex and one year or window."""

    registered: float = 0.0
    estimated: float = 0.0
    ill_defined: float = 0.0
    unspecified_age: float = 0.0
    years: tuple[int, ...] = ()
    lists: tuple[str, ...] = ()

    def __add__(self, other: Counts) -> Counts:
        return Counts(
            self.registered + other.registered,
            self.estimated + other.estimated,
            self.ill_defined + other.ill_defined,
            self.unspecified_age + other.unspecified_age,
            self.years + other.years,
            tuple(sorted(set(self.lists) | set(other.lists))),
        )

    @property
    def completeness(self) -> float | None:
        return self.registered / self.estimated if self.estimated else None

    @property
    def ill_defined_share(self) -> float | None:
        return self.ill_defined / self.registered if self.registered else None

    @property
    def unspecified_age_share(self) -> float | None:
        return self.unspecified_age / self.registered if self.registered else None


def year_counts(iso3: str, year: int, sex: str, estimated: dict[tuple[str, int, str], float]) -> Counts:
    """Counts for one country, year and sex from the stored answers and WPP."""
    icd_list, groups, answer = group_deaths(iso3, year, sex)
    return Counts(
        registered=float(answer["total"]),
        estimated=estimated[(iso3, year, sex)],
        ill_defined=groups["ill_defined"].total,
        unspecified_age=float(answer["unspecified_age"]),
        years=(year,),
        lists=(icd_list,),
    )


def completeness_class(value: float | None) -> str:
    """Rule 1: high at 0.90 or more, moderate from 0.80 to under 0.90, low below 0.80."""
    if value is None:
        return "unknown"
    if value >= 0.90:
        return "high"
    return "moderate" if value >= 0.80 else "low"


def ill_defined_class(value: float | None) -> str:
    """Rule 2: acceptable below 0.10, caveat from 0.10 to under 0.20, broad groups only at 0.20 or more."""
    if value is None:
        return "unknown"
    if value >= 0.20:
        return "broad groups only"
    return "caveat" if value >= 0.10 else "acceptable"


def unspecified_age_flag(value: float | None) -> bool:
    """Rule 4: a share of deaths of unspecified age above 0.05 is a caveat."""
    return value is not None and value > 0.05


def enough_years(present: int) -> bool:
    """Rule 3: a window counts only if at least three of its five years have data."""
    return present >= 3
