"""YLL measures of ANALYSIS_PLAN.md section 5, built from the stored compute_years_of_life_lost answers.

- Crude YLL rate per 100,000: YLL divided by the WPP 2024 population of the same country, sex and years.
- Age-standardised YLL rate per 100,000: age-specific YLL rates weighted by the 1976 European standard population
  (the standard WHO/Europe's HFA-MDB SDRs use, see scripts/check_standard_population.py). WPP gives five-year groups
  from 0-4, so the standard's 0 and 1-4 are joined; the top group is 85+.
- Over a window, YLL, deaths and population are summed over the years with data before rates are taken.
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from dataclasses import dataclass, field

from cayll.server import RAW, ROOT
from cayll.standard import ESP_1976, weights_for

STARTS = [0, *range(5, 90, 5)]  # 0-4, 5-9, ..., 80-84, 85+
WPP_COLUMN = {"MALE": "male", "FEMALE": "female", "ALL": "total"}


def age_start(label: str) -> int:
    """First year of an age group label such as "0", "1-4", "85+"."""
    return int(label.split("-")[0].rstrip("+"))


def bucket(start: int) -> int:
    """The standardisation group (0-4, 5-9, ..., 85+) that an age group starting at ``start`` falls in."""
    return max(s for s in STARTS if s <= start)


@dataclass
class Yll:
    """YLL and deaths in total and by standardisation group, for one or more years."""

    yll: float = 0.0
    deaths: float = 0.0
    by_age: dict[int, float] = field(default_factory=lambda: dict.fromkeys(STARTS, 0.0))

    def __add__(self, other: Yll) -> Yll:
        return Yll(
            self.yll + other.yll,
            self.deaths + other.deaths,
            {s: self.by_age[s] + other.by_age[s] for s in STARTS},
        )

    @classmethod
    def from_answer(cls, answer: dict) -> Yll:
        out = cls(yll=float(answer["yll_total"]), deaths=float(answer["deaths_used"]))
        for row in answer["by_age"]:
            out.by_age[bucket(age_start(row["age_group"]))] += float(row["yll"])
        return out


def load_yll(table: str, iso3: str, year: int, sex: str, group: str) -> Yll:
    """The stored answer for one group, or zero when the group had no deaths (and so no tool call)."""
    path = RAW / "yll" / table / iso3 / str(year) / sex / f"{group}.json"
    if not path.exists():
        return Yll()
    return Yll.from_answer(json.loads(path.read_text())["result"])


def wpp_population() -> dict[tuple[str, int, str], dict[int, float]]:
    """WPP 2024 population (persons) by country, year and sex, in the standardisation groups."""
    out: dict[tuple[str, int, str], dict[int, float]] = defaultdict(lambda: dict.fromkeys(STARTS, 0.0))
    with (ROOT / "data" / "wpp" / "population_age5.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            for sex, column in WPP_COLUMN.items():
                out[(row["iso3"], int(row["year"]), sex)][bucket(int(row["age_start"]))] += float(row[column]) * 1000
    return dict(out)


ESP_WEIGHTS = weights_for(ESP_1976, STARTS)


def crude_rate(yll: Yll, population: dict[int, float]) -> float:
    """YLL per 100,000 population."""
    return yll.yll / sum(population.values()) * 100_000


def standardised_rate(yll: Yll, population: dict[int, float], weights: dict[int, float] = ESP_WEIGHTS) -> float:
    """Directly age-standardised YLL per 100,000 population."""
    total = sum(weights.values())
    return sum(weights[s] * yll.by_age[s] / population[s] for s in STARTS) / total * 100_000


def add_population(a: dict[int, float], b: dict[int, float]) -> dict[int, float]:
    return {s: a.get(s, 0.0) + b.get(s, 0.0) for s in STARTS}
