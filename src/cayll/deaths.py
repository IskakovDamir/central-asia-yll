"""Deaths by age for each cause group, built from the stored `get_deaths_by_age` answers.

Each answer gives deaths by age group in the reporting format of its rows. Terms of a group, and later the years of a
window, can use different age formats, so they are merged to the coarsest grouping common to all of them (the same
rule `who-europe-mcp` applies within one answer). The neonatal and postneonatal split of age 0 is kept only when every
term with deaths at age 0 reports it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from cayll.groups import GROUP_ORDER, definitions
from cayll.server import load, slug


@dataclass
class AgeDeaths:
    """Deaths by age group (start -> deaths, with the end of each group), unspecified-age deaths and the infant split."""

    groups: dict[int, float] = field(default_factory=dict)
    ends: dict[int, int | None] = field(default_factory=dict)
    unspecified: float = 0.0
    neonatal: float | None = 0.0
    postneonatal: float | None = 0.0

    @property
    def total(self) -> float:
        return sum(self.groups.values()) + self.unspecified

    @classmethod
    def from_answer(cls, answer: dict[str, Any]) -> AgeDeaths:
        groups = {g["age_start"]: float(g["deaths"]) for g in answer["age_groups"]}
        ends = {g["age_start"]: g["age_end"] for g in answer["age_groups"]}
        infant = answer.get("infant")
        age0 = groups.get(0, 0.0) if ends.get(0) == 0 else 0.0
        if infant and infant.get("consistent"):
            neonatal, postneonatal = float(infant["neonatal"]), float(infant["postneonatal"])
        elif age0 == 0:
            neonatal, postneonatal = 0.0, 0.0
        else:
            neonatal = postneonatal = None
        return cls(groups, ends, float(answer["unspecified_age"]), neonatal, postneonatal)


def _starts(items: list[AgeDeaths]) -> list[int]:
    with_groups = [set(item.groups) for item in items if item.groups]
    return sorted(set.intersection(*with_groups)) if with_groups else []


def combine(terms: list[tuple[float, AgeDeaths]]) -> AgeDeaths:
    """Weighted sum of age distributions (weights are +1 or -1), on the coarsest common age grouping."""
    starts = _starts([item for _, item in terms])
    out = AgeDeaths(groups=dict.fromkeys(starts, 0.0))
    for i, start in enumerate(starts):
        out.ends[start] = starts[i + 1] - 1 if i + 1 < len(starts) else None
    # With no age group at all, no term has deaths of known age, so none at age 0: the split is 0 and 0, as for a
    # single answer without deaths at age 0 (ANALYSIS_PLAN.md, amendment 11).
    split_ok = starts[:2] == [0, 1] or not starts
    for weight, item in terms:
        for start, deaths in item.groups.items():
            key = max((s for s in starts if s <= start), default=None)
            if key is None:
                raise ValueError(f"Age group starting at {start} cannot be merged into {starts}.")
            out.groups[key] += weight * deaths
        out.unspecified += weight * item.unspecified
        if item.neonatal is None or item.postneonatal is None:
            split_ok = False
        elif out.neonatal is not None and out.postneonatal is not None:
            out.neonatal += weight * item.neonatal
            out.postneonatal += weight * item.postneonatal
    if not split_ok:
        out.neonatal = out.postneonatal = None
    return out


def group_deaths(iso3: str, year: int, sex: str) -> tuple[str, dict[str, AgeDeaths], dict[str, Any]]:
    """Deaths by age for every cause group of one country, year and sex, from the stored answers."""
    base = Path("deaths") / iso3 / str(year) / sex
    all_answer = load(base / "all.json")
    icd_list = all_answer["cause"]["icd_list"]
    everything = AgeDeaths.from_answer(all_answer)
    result: dict[str, AgeDeaths] = {}
    for group, terms in definitions(icd_list).items():
        parts = [(float(sign), AgeDeaths.from_answer(load(base / f"{slug(query)}.json"))) for sign, query in terms]
        result[group] = combine(parts)
    named = [(-1.0, result[g]) for g in result]
    result["all_other"] = combine([(1.0, everything), *named])
    ordered = {g: result[g] for g in GROUP_ORDER if g in result}
    return icd_list, ordered, all_answer
