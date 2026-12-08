"""Post hoc (amendment 4): pull deaths coded to diseases of the nervous system for every ICD-10 country-year.

Usage: uv run python scripts/pull_nervous.py

Added on 2026-12-08 after the WHO GHE YLL were computed, when Kazakhstan's "all other diseases" group turned out
to grow from 2 % to 25 % of registered deaths. For every country, ICD-10 year and sex it asks `who-europe-mcp` for
G00-G99 and, where the year uses detailed codes (lists 103 and 104), for G93 (other disorders of brain) and G31
(other degenerative diseases of nervous system). List 101 cannot isolate G93 or G31, so its years get G00-G99 only.
Answers are stored under data/raw/posthoc/nervous/ and listed in data/manifest.csv.
"""

from __future__ import annotations

import asyncio
from pathlib import Path

from cayll.server import Server, load, slug
from cayll.years import COUNTRIES, SEXES, YEARS

ICD10_LISTS = {"101", "103", "104"}
DETAILED = {"103", "104"}


async def main() -> None:
    calls = 0
    async with Server() as server:
        for iso3 in COUNTRIES:
            for year in YEARS[iso3]:
                icd_list = load(Path("deaths") / iso3 / str(year) / "ALL" / "all.json")["cause"]["icd_list"]
                if icd_list not in ICD10_LISTS:
                    continue
                queries = ["G00-G99", "G93", "G31"] if icd_list in DETAILED else ["G00-G99"]
                for sex in SEXES:
                    for query in queries:
                        store = Path("posthoc") / "nervous" / iso3 / str(year) / sex / f"{slug(query)}.json"
                        await server.call(
                            "get_deaths_by_age", {"country": iso3, "year": year, "cause": query, "sex": sex}, store
                        )
                        calls += 1
                server.flush()
            print(f"{iso3} done ({calls} calls so far)", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
