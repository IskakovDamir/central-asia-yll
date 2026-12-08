from cayll.compare import between, usable, within


def window_row(iso3, window, years, group, rate, share="0.5000", rank=1, sex="ALL"):
    return {
        "iso3": iso3,
        "window": window,
        "years": years,
        "sex": sex,
        "group": group,
        "standardised_rate": f"{rate:.2f}",
        "share_of_yll": share,
        "rank": rank,
        "yll": "1.0",
    }


def quality_row(iso3, years, cls, sex="ALL"):
    return {(iso3, years, sex): {"completeness": "0.9", "completeness_class": cls, "ill_defined_class": "acceptable"}}


def test_between_ranks_only_complete_countries_with_yll():
    rows = [
        window_row("AAA", "latest", "2020-2024", "covid", 300.0),
        window_row("BBB", "latest", "2020-2024", "covid", 0.0),
        window_row("CCC", "latest", "2020-2024", "covid", 900.0),
    ]
    q = quality_row("AAA", "2020-2024", "high") | quality_row("BBB", "2020-2024", "moderate")
    q |= quality_row("CCC", "2020-2024", "low")
    out = {r["iso3"]: r for r in between(rows, q) if r["group"] == "covid"}
    assert out["AAA"]["rank_among_included"] == 1
    assert out["BBB"]["included"] and out["BBB"]["rank_among_included"] == ""
    assert not out["CCC"]["included"]


def test_within_marks_rate_change_unusable_when_either_window_is_low():
    rows = [
        window_row("AAA", "early", "1991-1995", "ihd", 100.0),
        window_row("AAA", "latest", "2020-2024", "ihd", 80.0),
    ]
    q = quality_row("AAA", "1991-1995", "low") | quality_row("AAA", "2020-2024", "high")
    (row,) = within(rows, q)
    assert row["rate_difference"] == "-20.00" and row["rate_ratio"] == "0.800"
    assert row["rate_change_usable"] is False
    assert usable({"completeness_class": "moderate"}) and not usable({"completeness_class": "low"})
