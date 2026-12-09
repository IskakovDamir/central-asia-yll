import pytest

from cayll import posthoc


def answer(codes, matched):
    return {"cause": {"codes_matched": matched, "top_codes": [{"code": c, "deaths": d} for c, d in codes]}}


def test_listed_deaths_adds_up_the_listed_codes_of_a_category():
    found = posthoc.listed_deaths(answer([("I110", 30), ("I700", 12), ("I119", 5)], matched=40), "I11")
    assert found == (35.0, 35.0)


def test_an_unlisted_code_has_an_upper_bound_and_no_count():
    full_list = answer([("A150", 9), ("B200", 4)], matched=2)
    cut_list = answer([("A150", 9), ("B200", 4)], matched=31)
    assert posthoc.listed_deaths(full_list, "B342") == (None, 0.0)  # every code with deaths is listed
    assert posthoc.listed_deaths(cut_list, "B342") == (None, 4.0)  # at most the smallest listed count


def test_completeness_is_a_ratio_of_sums_over_the_years_with_registered_deaths():
    counts = {("AAA", 2016): (70.0, 100.0), ("AAA", 2017): (90.0, 100.0)}
    value, used = posthoc.completeness_over(counts, "AAA", [2015, 2016, 2017])
    assert value == pytest.approx(0.8) and used == [2016, 2017]
    assert posthoc.completeness_over(counts, "AAA", [2020]) == (None, [])
    assert posthoc.year_range("2018-2022") == [2018, 2019, 2020, 2021, 2022]


def test_circulatory_groups_are_joined_before_ranking(monkeypatch):
    yll = {"ihd": 30, "cerebrovascular": 20, "other_circulatory": 10, "respiratory": 35, "covid": 0, "neoplasms": 5}
    rows = [
        {"iso3": "AAA", "window": "early", "years": "1991-1995", "sex": "ALL", "group": g, "yll": str(v)}
        for g, v in yll.items()
    ]
    rows.append(
        {"iso3": "AAA", "window": "early", "years": "1991-1995", "sex": "ALL", "group": "all_causes", "yll": "100"}
    )
    monkeypatch.setattr(posthoc, "read", lambda name: rows)
    out = {r["group"]: r for r in posthoc.combined_shares()}
    assert out["circulatory"]["rank"] == 1 and out["circulatory"]["share_of_yll"] == "0.6000"
    assert out["respiratory"]["rank"] == 2  # first when the three circulatory groups are ranked one by one
    assert out["covid"]["rank"] == "" and "ihd" not in out and "all_causes" not in out


def test_large_disagreements_are_counted_per_window_and_in_total(monkeypatch):
    ratios = {"neoplasms": "0.921", "ihd": "0.474", "other_circulatory": "1.66", "covid": "", "all_causes": "0.5"}
    rows = [
        {"iso3": "AAA", "window": "latest", "years": "2020-2023", "group": g, "ratio": r} for g, r in ratios.items()
    ]
    monkeypatch.setattr(posthoc, "read", lambda name: rows)
    window, total = posthoc.gbd_disagreement_counts()
    assert (window["groups_compared"], window["below_0_67"], window["above_1_5"]) == (3, 1, 1)
    assert total["iso3"] == "ALL" and total["large_disagreements"] == 2


def by_age(deaths, unspecified=0.0):
    starts = sorted(deaths)
    ends = dict(zip(starts, [s - 1 for s in starts[1:]] + [None], strict=True))
    return posthoc.AgeDeaths(groups=dict(deaths), ends=ends, unspecified=unspecified)


def test_age_bands_split_at_75_and_keep_unspecified_ages_apart():
    heart = by_age({0: 1, 65: 10, 70: 20, 75: 30, 80: 40, 85: 50}, unspecified=2)
    other = by_age({0: 0, 65: 1, 70: 2, 75: 3, 80: 4, 85: 5})
    bands = posthoc.age_bands([heart, other])
    assert (bands["under_75"], bands["age_75_and_over"]) == (34, 132)
    assert (bands["age_70_74"], bands["age_75_79"], bands["unspecified_age"]) == (22, 33, 2)
    assert bands["deaths"] == bands["under_75"] + bands["age_75_and_over"] + bands["unspecified_age"]


def test_age_bands_refuse_age_groups_that_do_not_separate_70_to_79():
    with pytest.raises(ValueError):
        posthoc.age_bands([by_age({0: 5, 65: 10, 75: 30})])


def test_kazakhstan_by_age_joins_the_circulatory_and_the_endocrine_groups(monkeypatch):
    names = {m for members in posthoc.KAZ_STEP_GROUPS.values() for m in members}
    groups = {name: by_age({0: 1, 70: 2, 75: 3, 80: 4}) for name in names}
    answer = {"age_groups": [{"age_start": s, "age_end": None, "deaths": d} for s, d in ((0, 50), (70, 60), (75, 70))]}
    answer["age_groups"].append({"age_start": 80, "age_end": None, "deaths": 80})
    answer["unspecified_age"] = 3
    monkeypatch.setattr(posthoc, "group_deaths", lambda iso3, year, sex: ("101", groups, answer))
    rows = {(r["year"], r["group"]): r for r in posthoc.kazakhstan_by_age()}
    assert len(rows) == len(posthoc.KAZ_STEP_YEARS) * (len(posthoc.KAZ_STEP_GROUPS) + 1)
    assert rows[(2012, "circulatory")]["age_75_and_over"] == "21" and rows[(2012, "endocrine")]["under_75"] == "6"
    assert rows[(2013, "all_causes")]["deaths"] == "263" and rows[(2013, "all_causes")]["age_75_79"] == "70"
