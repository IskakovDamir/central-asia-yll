"""Pull registered deaths by age for every country, year, sex and cause query the analysis needs.

Usage: uv run python scripts/pull_deaths.py [ISO3 ...]

For each country-year the script first asks for all causes, reads which cause list the year uses, then asks for
every query in that list's group definitions (src/cayll/groups.py). Answers are stored under data/raw/deaths/ and
listed in data/manifest.csv.
"""

from __future__ import annotations

import asyncio
import sys
import time
from pathlib import Path

from cayll.groups import queries
from cayll.server import Server, slug
from cayll.years import COUNTRIES, SEXES, YEARS


async def main(countries: list[str]) -> None:
    started = time.monotonic()
    calls = 0
    async with Server() as server:
        for iso3 in countries:
            for year in YEARS[iso3]:
                lists = set()
                for sex in SEXES:
                    base = Path("deaths") / iso3 / str(year) / sex
                    total = await server.call(
                        "get_deaths_by_age",
                        {"country": iso3, "year": year, "cause": "all", "sex": sex},
                        base / "all.json",
                    )
                    icd_list = total["cause"]["icd_list"]
                    lists.add(icd_list)
                    for query in queries(icd_list)[1:]:
                        await server.call(
                            "get_deaths_by_age",
                            {"country": iso3, "year": year, "cause": query, "sex": sex},
                            base / f"{slug(query)}.json",
                        )
                        calls += 1
                server.flush()
                print(f"{iso3} {year}: list {', '.join(sorted(lists))}", flush=True)
    print(f"{calls} cause queries in {time.monotonic() - started:.0f} s")


if __name__ == "__main__":
    asyncio.run(main([c.upper() for c in sys.argv[1:]] or list(COUNTRIES)))
