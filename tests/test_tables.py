import pytest

from cayll.groups import GROUP_ORDER
from cayll.tables import DISEASES, INJURIES, spread_ill_defined


def answer(rows):
    return {"by_age": [{"age_group": a, "deaths": d, "yll": y} for a, d, y in rows]}


def test_ill_defined_goes_to_disease_groups_in_proportion_within_each_age_group():
    answers = dict.fromkeys(GROUP_ORDER)
    answers["ihd"] = answer([("0", 0, 0), ("60-64", 30, 600)])
    answers["neoplasms"] = answer([("0", 1, 90), ("60-64", 10, 200)])
    answers["transport"] = answer([("0", 0, 0), ("60-64", 50, 1000)])
    answers["ill_defined"] = answer([("0", 2, 180), ("60-64", 8, 160)])
    out = spread_ill_defined(answers)
    # age 0: only neoplasms has deaths, so it takes all of it; 60-64: ihd 3/4, neoplasms 1/4; transport nothing
    assert out["neoplasms"].deaths == pytest.approx(1 + 2 + 10 + 2)
    assert out["neoplasms"].yll == pytest.approx(90 + 180 + 200 + 40)
    assert out["ihd"].yll == pytest.approx(600 + 120)
    assert out["transport"].yll == pytest.approx(1000)
    assert out["ill_defined"].yll == 0 and out["ill_defined"].deaths == 0
    before = 600 + 90 + 200 + 1000 + 180 + 160
    assert sum(y.yll for y in out.values()) == pytest.approx(before)


def test_disease_and_injury_groups_split_the_named_groups():
    assert set(DISEASES) | set(INJURIES) | {"ill_defined"} == set(GROUP_ORDER)
    assert "covid" in DISEASES and "all_other" in DISEASES
