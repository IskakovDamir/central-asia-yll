import pytest

from cayll.deaths import AgeDeaths, combine


def answer(groups, unspecified=0, infant=None):
    return {
        "age_groups": [{"age_start": s, "age_end": e, "deaths": d} for s, e, d in groups],
        "unspecified_age": unspecified,
        "infant": infant,
    }


def test_combine_merges_to_the_coarsest_common_grouping():
    fine = AgeDeaths.from_answer(answer([(0, 0, 2), (1, 4, 1), (5, 9, 3), (10, None, 4)], unspecified=1))
    coarse = AgeDeaths.from_answer(answer([(0, 0, 1), (1, 9, 1), (10, None, 2)]))
    out = combine([(1.0, fine), (-1.0, coarse)])
    assert out.groups == {0: 1.0, 1: 3.0, 10: 2.0}
    assert out.ends == {0: 0, 1: 9, 10: None}
    assert out.unspecified == 1.0
    assert out.total == pytest.approx(7.0)


def test_infant_split_is_kept_only_when_every_term_has_it():
    split = {"neonatal": 3, "postneonatal": 1, "consistent": True}
    a = AgeDeaths.from_answer(answer([(0, 0, 4), (1, None, 1)], infant=split))
    b = AgeDeaths.from_answer(
        answer([(0, 0, 2), (1, None, 1)], infant={"neonatal": 2, "postneonatal": 0, "consistent": True})
    )
    out = combine([(1.0, a), (-1.0, b)])
    assert (out.neonatal, out.postneonatal) == (1.0, 1.0)
    no_split = AgeDeaths.from_answer(answer([(0, 0, 2), (1, None, 1)]))
    assert combine([(1.0, a), (1.0, no_split)]).neonatal is None


def test_a_term_without_deaths_adds_nothing():
    a = AgeDeaths.from_answer(answer([(0, 0, 4), (1, None, 1)]))
    empty = AgeDeaths.from_answer(answer([]))
    out = combine([(1.0, a), (-1.0, empty)])
    assert out.groups == {0: 4.0, 1: 1.0}
    assert empty.neonatal == 0.0


def test_a_group_without_deaths_keeps_the_infant_split_of_the_residual_group():
    """Amendment 11: a group with no deaths (COVID-19 before 2020) has a split of 0 and 0, so all other keeps its own."""
    everything = AgeDeaths.from_answer(
        answer([(0, 0, 5), (1, None, 3)], infant={"neonatal": 3, "postneonatal": 2, "consistent": True})
    )
    named = AgeDeaths.from_answer(
        answer([(0, 0, 1), (1, None, 1)], infant={"neonatal": 1, "postneonatal": 0, "consistent": True})
    )
    no_deaths = combine([(1.0, AgeDeaths.from_answer(answer([])))])
    assert no_deaths.groups == {}
    assert (no_deaths.neonatal, no_deaths.postneonatal) == (0.0, 0.0)
    residual = combine([(1.0, everything), (-1.0, named), (-1.0, no_deaths)])
    assert residual.groups == {0: 4.0, 1: 2.0}
    assert (residual.neonatal, residual.postneonatal) == (2.0, 2.0)


def test_a_group_with_deaths_at_age_0_and_no_split_still_drops_the_split():
    everything = AgeDeaths.from_answer(
        answer([(0, 0, 5), (1, None, 3)], infant={"neonatal": 3, "postneonatal": 2, "consistent": True})
    )
    unsplit = combine([(1.0, AgeDeaths.from_answer(answer([(0, 0, 1), (1, None, 1)])))])
    assert unsplit.neonatal is None
    assert combine([(1.0, everything), (-1.0, unsplit)]).neonatal is None
