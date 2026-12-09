import pytest

from cayll.gbd import MAPPING, NOT_COMPARED, group_value, ranks, spearman
from cayll.groups import GROUP_ORDER


def test_every_group_is_either_mapped_or_listed_as_not_compared():
    mapped = set(MAPPING) - {"all_causes"}
    assert mapped.isdisjoint(NOT_COMPARED)
    assert mapped | set(NOT_COMPARED) == set(GROUP_ORDER)


def test_other_circulatory_is_cardiovascular_minus_its_two_named_children():
    numbers = {
        ("KAZ", 2020, "Cardiovascular diseases"): (100.0, 90.0, 110.0),
        ("KAZ", 2020, "Ischemic heart disease"): (40.0, 35.0, 45.0),
        ("KAZ", 2020, "Stroke"): (30.0, 25.0, 35.0),
        ("KAZ", 2021, "Cardiovascular diseases"): (10.0, 9.0, 11.0),
        ("KAZ", 2021, "Ischemic heart disease"): (4.0, 3.0, 5.0),
        ("KAZ", 2021, "Stroke"): (3.0, 2.0, 4.0),
    }
    value, lower, upper = group_value(numbers, "KAZ", [2020, 2021], "other_circulatory")
    assert value == pytest.approx(33.0)
    # a subtracted cause takes its upper bound off the lower sum, so the sums stay in order around the value
    assert lower == pytest.approx((90 - 45 - 35) + (9 - 5 - 4))
    assert upper == pytest.approx((110 - 35 - 25) + (11 - 3 - 2))
    assert lower <= value <= upper


def test_ranks_and_spearman():
    assert ranks([5.0, 9.0, 1.0]) == [2.0, 1.0, 3.0]
    assert ranks([2.0, 2.0, 1.0]) == [1.5, 1.5, 3.0]
    assert spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0)
    # one swap of neighbours in five items: 1 - 6 * 2 / (5 * 24) = 0.9
    assert spearman([1, 2, 3, 4, 5], [2, 1, 3, 4, 5]) == pytest.approx(0.9)
