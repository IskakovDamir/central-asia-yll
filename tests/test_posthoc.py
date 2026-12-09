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
