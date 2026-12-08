import re

import pytest

from cayll.groups import GROUP_ORDER, LABELS, definitions, queries


@pytest.mark.parametrize("icd_list", ["104", "103", "101", "09B", "09N"])
def test_every_group_but_the_remainder_is_defined(icd_list):
    defined = definitions(icd_list)
    expected = [g for g in GROUP_ORDER if g != "all_other"]
    if icd_list in ("09B", "09N"):
        expected.remove("covid")
    assert sorted(defined) == sorted(expected)
    assert set(LABELS) == set(GROUP_ORDER)


@pytest.mark.parametrize("icd_list", ["101", "09B", "09N"])
def test_condensed_lists_use_their_own_codes(icd_list):
    for query in queries(icd_list)[1:]:
        assert query.startswith(f"{icd_list}:")


def test_icd10_detailed_groups_do_not_overlap():
    from who_europe_mcp._wmd import icd10_matcher

    defined = definitions("104")
    probes = [f"{letter}{n:02d}{d}" for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for n in range(100) for d in range(10)]
    hits: dict[str, list[str]] = {}
    for group, terms in defined.items():
        assert all(sign == 1 for sign, _ in terms)
        match = icd10_matcher(",".join(q for _, q in terms))
        for code in probes:
            if match(code):
                hits.setdefault(code, []).append(group)
    assert not {c: g for c, g in hits.items() if len(g) > 1}
    assert {"U071", "U072"} <= set(hits) and "U070" not in hits
    # Codes left to "all other diseases" include the whole of chapters such as G (nervous system) and N.
    assert "G309" not in hits and "N189" not in hits
    assert re.match(r"^[A-Z]\d{3}$", next(iter(hits)))
