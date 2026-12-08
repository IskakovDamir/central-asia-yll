"""ICD-10 Mortality Tabulation List 1 categories for the detailed ranking (ANALYSIS_PLAN.md section 4.2).

Names and ICD-10 ranges come from Table 8 of the WHO Mortality Database documentation, which `who-europe-mcp` reads
from WHO's PDF on the user's machine. Only the most specific categories are ranked: a category is left out when
another category's ICD-10 codes lie strictly inside it (for example 1026, all neoplasms, which holds 1027 to 1047).

Table 8 as WHO prints it leaves some codes of an aggregate outside all of its subcategories (1057 is F20-F99, so the
dementias F01-F09 sit only in 1055; 1073 is J10-J11, so J09 sits only in 1072). Each such aggregate gets one extra
category for its remaining codes, named "<aggregate> R", so that no registered death drops out of the ranking.
"""

from __future__ import annotations

import asyncio
from typing import Any

from who_europe_mcp._http import HttpClient
from who_europe_mcp._wmd_docs import categories, load


async def load_table8() -> dict[str, dict[str, Any]]:
    """List 1 as {code: {"name", "icd10"}} from WHO's documentation."""
    return (await load(HttpClient(timeout=120.0)))["101"]


def table8() -> dict[str, dict[str, Any]]:
    """The same, for code that is not already running an event loop."""
    return asyncio.run(load_table8())


def most_specific(list1: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """The categories that hold no other category, keyed by code, with the query to send for each."""
    sets = {code: categories(entry["icd10"]) for code, entry in list1.items() if entry.get("icd10")}
    leaves = {}
    for code, cats in sets.items():
        if any(other != code and inner < cats for other, inner in sets.items()):
            continue
        leaves[code] = {**list1[code], "query": list1[code]["icd10"].replace(" ", "")}
    return dict(sorted(leaves.items()))


def _compact(cats: set[tuple[str, int]]) -> str:
    """Write three-character categories as a comma list of ranges, for example "F01-F09,J09"."""
    ordered = sorted(cats)
    parts: list[str] = []
    start = prev = ordered[0]
    for cat in ordered[1:] + [None]:
        if cat is not None and cat[0] == prev[0] and cat[1] == prev[1] + 1:
            prev = cat
            continue
        a, b = f"{start[0]}{start[1]:02d}", f"{prev[0]}{prev[1]:02d}"
        parts.append(a if a == b else f"{a}-{b}")
        if cat is not None:
            start = prev = cat
    return ",".join(parts)


def remainders(list1: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """For each aggregate whose subcategories leave codes uncovered: the uncovered codes, as an extra category."""
    sets = {code: categories(entry["icd10"]) for code, entry in list1.items() if entry.get("icd10")}
    leaves = most_specific(list1)
    extra = {}
    for code, cats in sorted(sets.items()):
        if code in leaves:
            continue
        children = [k for k in leaves if sets[k] < cats]
        gap = cats - set().union(*(sets[k] for k in children))
        if gap:
            extra[f"{code}R"] = {
                "name": f"{list1[code]['name']}: codes outside its subcategories",
                "icd10": _compact(gap),
                "query": _compact(gap),
                "aggregate": code,
                "children": children,
            }
    return extra
