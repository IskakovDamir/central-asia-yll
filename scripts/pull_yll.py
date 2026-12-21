"""Compute YLL for every cause group, country, year and sex with `who-europe-mcp`'s compute_years_of_life_lost.

Usage:
    uv run python scripts/pull_yll.py                      # WHO GHE standard loss function (plan section 5)
    uv run python scripts/pull_yll.py --gbd PATH_TO_TMRLT  # GBD 2023 reference life table (plan section 8)
    uv run python scripts/pull_yll.py --changed [--gbd PATH_TO_TMRLT]  # only the calls whose arguments changed

Deaths by age come from the stored `get_deaths_by_age` answers, built into cause groups by `cayll.deaths`, and are
passed to the tool with their deaths of unspecified age (spread in proportion, as plan section 5 says) and, where
every term of a group reports it, the neonatal and postneonatal split of age 0. The GBD table is a local file that
IHME does not allow to be redistributed; its path goes to the server as an environment variable, so it is not
written into the public manifest. Answers are stored under data/raw/yll/<table>/ and listed in data/manifest.csv.
The arguments of these calls are the deaths by age of the group, so the manifest records the country, year, sex, cause
group and life table of each call and the SHA-256 of its arguments, without the deaths (data/README.md).
A group without registered deaths gets no tool call; its YLL are zero.
With --changed the tool is called only for the groups whose stored answer is missing or was computed from other
arguments, and every other stored answer keeps its file and its row of the manifest (ANALYSIS_PLAN.md, amendment 11).
"""

from __future__ import annotations

import argparse
import asyncio
import json
import time
from pathlib import Path
from typing import Any

from cayll.deaths import AgeDeaths, group_deaths
from cayll.manifest import YLL_TOOL, yll_path, yll_query
from cayll.server import RAW, Server
from cayll.years import COUNTRIES, SEXES, YEARS

GBD_ENV = "WHO_EUROPE_MCP_GBD_LIFE_TABLE"


def clean(value: float) -> float:
    """Drop the rounding noise that subtracting groups leaves (|x| below 1e-9)."""
    return 0.0 if abs(value) < 1e-9 else value


def arguments(deaths: AgeDeaths, life_table: str) -> dict[str, Any] | None:
    """Tool arguments for one group's deaths, or None when the group has no registered deaths."""
    rows = [
        {"age_start": start, "age_end": deaths.ends[start], "deaths": clean(value)}
        for start, value in sorted(deaths.groups.items())
    ]
    if not any(r["deaths"] for r in rows):
        return None
    args: dict[str, Any] = {
        "deaths": rows,
        "unspecified_age_deaths": clean(deaths.unspecified),
        "life_table": life_table,
    }
    age0 = deaths.groups.get(0, 0.0)
    if deaths.ends.get(0) == 0 and age0 and deaths.neonatal is not None and deaths.postneonatal is not None:
        args["infant_deaths"] = {"neonatal": clean(deaths.neonatal), "postneonatal": clean(deaths.postneonatal)}
    return args


def stored_arguments(query: dict[str, Any]) -> dict[str, Any] | None:
    """The arguments of the stored answer to a YLL call, or None when there is no stored answer."""
    path = RAW / yll_path(query)
    return json.loads(path.read_text())["arguments"] if path.exists() else None


async def main(life_table: str, env: dict[str, str] | None, changed_only: bool = False) -> None:
    started = time.monotonic()
    calls = skipped = kept = 0
    async with Server(env=env) as server:
        for iso3 in COUNTRIES:
            for year in YEARS[iso3]:
                for sex in SEXES:
                    _, groups, _ = group_deaths(iso3, year, sex)
                    for name, deaths in groups.items():
                        args = arguments(deaths, life_table)
                        if args is None:
                            skipped += 1
                            continue
                        query = yll_query(life_table, iso3, year, sex, name)
                        if changed_only and stored_arguments(query) == args:
                            kept += 1
                            continue
                        await server.call(YLL_TOOL, args, yll_path(query), query)
                        calls += 1
                server.flush()
            print(f"{iso3} done ({calls} calls so far)", flush=True)
    print(
        f"{calls} tool calls, {kept} stored answers kept, {skipped} groups without deaths, "
        f"{time.monotonic() - started:.0f} s"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--gbd", metavar="PATH", help="path of IHME's GBD 2023 TMRLT CSV; uses the GBD table")
    parser.add_argument(
        "--changed", action="store_true", help="call the tool only where the stored answer holds other arguments"
    )
    options = parser.parse_args()
    if options.gbd:
        asyncio.run(main("gbd", {GBD_ENV: str(Path(options.gbd).expanduser().resolve())}, options.changed))
    else:
        asyncio.run(main("who_ghe", None, options.changed))
