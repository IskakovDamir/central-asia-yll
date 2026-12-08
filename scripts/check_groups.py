"""Check the cause group definitions against the stored answers for every country, year and sex.

Usage: uv run python scripts/check_groups.py

A group must never come out negative in any age group, the groups other than "all_other" must not exceed all causes,
and male plus female deaths must not exceed both sexes (which also holds deaths of unknown sex).
"""

from __future__ import annotations

from collections import Counter

from cayll.deaths import group_deaths
from cayll.years import COUNTRIES, YEARS


def main() -> None:
    problems: list[str] = []
    lists: Counter[str] = Counter()
    checked = 0
    for iso3 in COUNTRIES:
        for year in YEARS[iso3]:
            by_sex = {}
            for sex in ("MALE", "FEMALE", "ALL"):
                icd_list, groups, answer = group_deaths(iso3, year, sex)
                lists[icd_list] += 1
                checked += 1
                by_sex[sex] = groups
                for name, deaths in groups.items():
                    negative = {s: d for s, d in deaths.groups.items() if d < -1e-9}
                    if negative or deaths.unspecified < -1e-9:
                        problems.append(f"{iso3} {year} {sex} {name}: negative deaths {negative or deaths.unspecified}")
                total = sum(d.total for d in groups.values())
                if abs(total - answer["total"]) > 1e-6:
                    problems.append(f"{iso3} {year} {sex}: groups add up to {total}, all causes {answer['total']}")
            for name in by_sex["ALL"]:
                if by_sex["MALE"][name].total + by_sex["FEMALE"][name].total > by_sex["ALL"][name].total + 1e-6:
                    problems.append(f"{iso3} {year} {name}: men plus women exceed both sexes")
    print(f"checked {checked} country-year-sex combinations; lists: {dict(lists)}")
    print(f"{len(problems)} problems")
    for line in problems[:40]:
        print("  ", line)


if __name__ == "__main__":
    main()
