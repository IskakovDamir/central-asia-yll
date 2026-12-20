"""The rows of ``data/manifest.csv``: one per stored answer, without any data that the call carried.

``query`` holds the fields that identify a call (country, year, sex, cause or measure, and for a YLL call the cause
group and the life table). ``arguments_sha256`` is the SHA-256 of the canonical text of the call's full arguments, so
a rebuild can be compared with the manifest row by row. The arguments of ``compute_years_of_life_lost`` are deaths by
age derived from the WHO Mortality Database; earlier versions of the file held them as text in a column ``arguments``
(ANALYSIS_PLAN.md, amendment 10).
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

FIELDS = ["path", "sha256", "retrieved_at", "tool", "query", "arguments_sha256", "source_files"]
YLL_TOOL = "compute_years_of_life_lost"

# The only fields that may be written out in the public manifest. A call with any other argument, such as `deaths`,
# has to name its query, and a query with any other field is refused.
QUERY_FIELDS = frozenset(
    {"country", "year", "sex", "cause", "cause_group", "life_table"}
    | {"measure_code", "countries", "regional_averages", "years", "limit", "offset"}
)


def canonical(arguments: dict[str, Any]) -> str:
    """The text that is hashed: JSON with sorted keys, ", " and ": " as separators and non-ASCII characters escaped."""
    return json.dumps(arguments, sort_keys=True)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def arguments_sha256(arguments: dict[str, Any]) -> str:
    return sha256(canonical(arguments).encode())


def query_text(arguments: dict[str, Any], query: dict[str, Any] | None = None) -> str:
    """The identifying fields as JSON: ``query`` where the call names one, else the arguments themselves."""
    fields = arguments if query is None else query
    if other := sorted(set(fields) - QUERY_FIELDS):
        raise ValueError(f"not a field of a query, so it stays out of the manifest: {', '.join(other)}")
    return canonical(fields)


def yll_query(life_table: str, country: str, year: int, sex: str, cause_group: str) -> dict[str, Any]:
    """The query of one YLL call, whose arguments name neither the country nor the year, sex or cause group."""
    return {"life_table": life_table, "country": country, "year": year, "sex": sex, "cause_group": cause_group}


def yll_path(query: dict[str, Any]) -> Path:
    """Where the answer to a YLL call is stored, below ``data/raw/``."""
    folder = Path("yll") / query["life_table"] / query["country"] / str(query["year"]) / query["sex"]
    return folder / f"{query['cause_group']}.json"


@dataclass
class Comparison:
    """What comparing the stored answers with a manifest found.

    ``different`` lists the rows whose call differs and ``unlisted`` the stored answers that have no row.
    """

    same: int = 0
    same_file: int = 0
    different: list[dict[str, str]] = field(default_factory=list)
    missing: Counter[str] = field(default_factory=Counter)
    unlisted: list[str] = field(default_factory=list)


def same_call(row: dict[str, str], tool: str, arguments: dict[str, Any]) -> bool:
    """Whether a stored call is the one its row describes. The query of a YLL call is checked against its path."""
    if tool == YLL_TOOL and row["tool"] == YLL_TOOL:
        query = json.loads(row["query"])
        same_query = row["path"] == f"data/raw/{yll_path(query)}" and query["life_table"] == arguments["life_table"]
    else:
        same_query = row["query"] == canonical(arguments)
    return row["tool"] == tool and same_query and row["arguments_sha256"] == arguments_sha256(arguments)


def compare(rows: Iterable[dict[str, str]], root: Path) -> Comparison:
    """Compare the call in each stored answer below ``root`` with its row: tool, query and hash of the arguments.

    The hash of the stored file is counted apart, because a file holds its retrieval time and differs after every
    new pull. A row without a stored answer is counted under its folder.
    """
    out = Comparison()
    listed = set()
    for row in rows:
        listed.add(row["path"])
        path = root / row["path"]
        if not path.exists():
            out.missing["/".join(row["path"].split("/")[:4])] += 1
            continue
        data = path.read_bytes()
        record = json.loads(data)
        if same_call(row, record["tool"], record["arguments"]):
            out.same += 1
        else:
            out.different.append(row)
        out.same_file += sha256(data) == row["sha256"]
    stored = {path.relative_to(root).as_posix() for path in (root / "data" / "raw").rglob("*.json")}
    out.unlisted = sorted(stored - listed)
    return out
