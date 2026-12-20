import asyncio
import csv
import json
import re
from pathlib import Path
from types import SimpleNamespace

import pytest

from cayll import manifest, server

DEATHS = {
    "deaths": [{"age_start": 0, "age_end": 0, "deaths": 4.0}, {"age_start": 1, "age_end": None, "deaths": 7.0}],
    "life_table": "who_ghe",
    "unspecified_age_deaths": 0.0,
}
QUERY = manifest.yll_query("who_ghe", "KAZ", 1991, "ALL", "suicide")


def stored(root: Path, arguments: dict, retrieved_at: str = "2026-12-08T14:07:25Z") -> dict[str, str]:
    """Write one YLL answer below ``root`` and return the manifest row that describes it."""
    record = {"tool": manifest.YLL_TOOL, "arguments": arguments, "retrieved_at": retrieved_at, "result": {}}
    path = Path("data") / "raw" / manifest.yll_path(QUERY)
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(record, sort_keys=True).encode()
    (root / path).write_bytes(data)
    return {
        "path": str(path),
        "sha256": manifest.sha256(data),
        "tool": manifest.YLL_TOOL,
        "query": manifest.query_text(arguments, QUERY),
        "arguments_sha256": manifest.arguments_sha256(arguments),
    }


def test_the_manifest_of_the_repository_holds_queries_and_no_deaths():
    with server.MANIFEST.open(newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == manifest.FIELDS
        rows = list(reader)
    assert rows and len(rows) == len({r["path"] for r in rows})
    for row in rows:
        query = json.loads(row["query"])
        assert manifest.query_text(query) == row["query"]  # refuses any field outside QUERY_FIELDS
        assert re.fullmatch(r"[0-9a-f]{64}", row["arguments_sha256"])
        if row["tool"] == manifest.YLL_TOOL:
            assert row["path"] == f"data/raw/{manifest.yll_path(query)}"
        else:
            assert row["arguments_sha256"] == manifest.arguments_sha256(query)


def test_the_hash_is_that_of_the_text_described_in_the_data_readme():
    text = '{"cause": "09B:B01", "country": "KAZ", "sex": "ALL", "year": 1991}'
    arguments = {"year": 1991, "country": "KAZ", "cause": "09B:B01", "sex": "ALL"}
    assert manifest.canonical(arguments) == text
    # printf '%s' '<text>' | shasum -a 256
    expected = "dbcbc55ced1ca4ce2d963fa178922a1b7906f00a68dac197d7d102b6286f1ca2"
    assert manifest.arguments_sha256(arguments) == expected


def test_arguments_that_hold_deaths_are_refused_as_a_query():
    with pytest.raises(ValueError, match="deaths, unspecified_age_deaths"):
        manifest.query_text(DEATHS)
    with pytest.raises(ValueError, match="deaths"):
        manifest.query_text(DEATHS, {**QUERY, "deaths": 11.0})
    assert json.loads(manifest.query_text(DEATHS, QUERY)) == QUERY


def test_a_rebuild_with_the_same_deaths_passes_and_one_other_death_is_found(tmp_path):
    row = stored(tmp_path, DEATHS)
    found = manifest.compare([row], tmp_path)
    assert (found.same, found.same_file, found.different) == (1, 1, [])

    stored(tmp_path, DEATHS, retrieved_at="2027-01-01T00:00:00Z")
    found = manifest.compare([row], tmp_path)
    assert (found.same, found.same_file, found.different) == (1, 0, [])

    ages = [DEATHS["deaths"][0], {**DEATHS["deaths"][1], "deaths": 8.0}]
    stored(tmp_path, {**DEATHS, "deaths": ages})
    found = manifest.compare([row], tmp_path)
    assert (found.same, found.different) == (0, [row])


def test_another_group_a_row_without_an_answer_and_an_answer_without_a_row_are_told_apart(tmp_path):
    row = stored(tmp_path, DEATHS)
    other = {**row, "query": manifest.canonical({**QUERY, "cause_group": "homicide"})}
    absent = {**row, "path": "data/raw/yll/gbd/KAZ/1991/ALL/suicide.json"}
    found = manifest.compare([other, absent], tmp_path)
    assert found.different == [other]
    assert found.missing == {"data/raw/yll/gbd": 1}
    assert found.unlisted == []
    assert manifest.compare([absent], tmp_path).unlisted == [row["path"]]


def test_a_call_writes_its_query_and_the_hash_and_keeps_the_deaths_out(tmp_path, monkeypatch):
    class Client:
        calls = 0

        async def call_tool(self, tool, arguments):
            self.calls += 1
            return SimpleNamespace(is_error=False, structured_content={"yll_total": 1.0})

    monkeypatch.setattr(server, "ROOT", tmp_path)
    monkeypatch.setattr(server, "RAW", tmp_path / "data" / "raw")
    monkeypatch.setattr(server, "MANIFEST", tmp_path / "data" / "manifest.csv")
    session = server.Server()
    session.client = client = Client()

    with pytest.raises(ValueError, match="stays out of the manifest"):
        asyncio.run(session.call(manifest.YLL_TOOL, DEATHS, manifest.yll_path(QUERY)))
    assert client.calls == 0

    asyncio.run(session.call(manifest.YLL_TOOL, DEATHS, manifest.yll_path(QUERY), QUERY))
    session.flush()
    with server.MANIFEST.open(newline="") as handle:
        (row,) = csv.DictReader(handle)
    assert json.loads(row["query"]) == QUERY
    assert row["arguments_sha256"] == manifest.arguments_sha256(DEATHS)
    assert "age_start" not in server.MANIFEST.read_text()
    assert manifest.compare([row], tmp_path).same == 1
