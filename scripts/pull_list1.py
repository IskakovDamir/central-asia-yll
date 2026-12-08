"""Pull deaths by age for each most specific List 1 category in the latest window of each country.

Usage: uv run python scripts/pull_list1.py

Countries reporting detailed ICD-10 (lists 103 and 104) are asked for the category's ICD-10 ranges; Turkmenistan,
which reports in list 101, is asked for the category code itself. Answers go to data/raw/deaths_list1/.
"""

from __future__ import annotations

import asyncio
import time
from pathlib import Path

from cayll.list1 import load_table8, most_specific, remainders
from cayll.server import Server, load
from cayll.years import COUNTRIES, SEXES, WINDOWS


async def main() -> None:
    list1 = await load_table8()
    leaves = most_specific(list1)
    extra = remainders(list1)
    print(f"{len(leaves)} most specific List 1 categories and {len(extra)} remainder categories")
    started, calls = time.monotonic(), 0
    async with Server() as server:
        for iso3 in COUNTRIES:
            for year in WINDOWS["latest"][iso3]:
                icd_list = load(Path("deaths") / iso3 / str(year) / "ALL" / "all.json")["cause"]["icd_list"]
                plan = {}
                for code, entry in leaves.items():
                    if icd_list == "101":
                        plan[code] = f"101:{code}"
                    elif icd_list == "103" and code == "1903":
                        plan[code] = "U07"  # three-character data cannot separate COVID-19 from U07.0
                    elif icd_list == "103" and code == "1902":
                        continue  # U07.0 is not separable in three-character data
                    else:
                        plan[code] = entry["query"]
                for code, entry in extra.items():
                    # In list 101 the remainder is the aggregate minus its subcategories, so ask for the aggregate.
                    plan[code] = f"101:{entry['aggregate']}" if icd_list == "101" else entry["query"]
                for sex in SEXES:
                    for code, cause in plan.items():
                        await server.call(
                            "get_deaths_by_age",
                            {"country": iso3, "year": year, "cause": cause, "sex": sex},
                            Path("deaths_list1") / iso3 / str(year) / sex / f"{code}.json",
                        )
                        calls += 1
                server.flush()
                print(f"{iso3} {year}: list {icd_list}", flush=True)
    print(f"{calls} queries in {time.monotonic() - started:.0f} s")


if __name__ == "__main__":
    asyncio.run(main())
