from cayll import writeup


def test_numbers_typed_by_hand_are_found():
    text = "The share rose to 22.2% in 2012, and 49 of the 134 comparisons differ."
    assert writeup.typed_numbers(text) == ["22.2%", "49", "134"]


def test_a_typed_range_of_years_is_found_and_the_ranges_of_cited_sources_pass():
    text = "In 2015-2019 the ratio was {{kaz_sdr_all_pre}}; the records cover 2014-2022 (estimates 2000-2023)."
    assert writeup.typed_numbers(text) == ["2015-2019"]


def test_a_placeholder_of_a_year_needs_that_year_in_its_paragraph():
    good = "The share fell from {{kaz_circ_2008}} in 2008 to {{kaz_circ_2012}} in 2012, a fall of {{kaz_circ_fall_2008_2012}}."
    bad = "The share was {{kaz_circ_2008}} in 2009.\nIn 2008 another paragraph names the year."
    assert writeup.key_years_not_typed(good) == []
    assert writeup.key_years_not_typed(bad) == ["kaz_circ_2008 (2008)"]
    assert writeup.key_years_not_typed("{{std_1976_gap}} with the 1976 standard and {{kaz_latest_years}}") == []


def test_placeholders_and_the_allowed_forms_pass():
    text = (
        "In 2020 deaths under U07.1 and B34.2 (ICD-10) at ages 75-79 reached {{uzb_b342_2020}}, see amendment 7 and "
        "sections 4.2 and 5 of the plan, `scripts/pull_yll.py 3` and [the table](data/derived/list1_ranking.csv). "
        "The threshold is 0.80, the rate is per 100,000, and the commit was made at 07:31 UTC on 8 December 2026.\n"
        "```bash\nuv run step 12345\n```\n"
        "\n## Sources\n\n- A paper. 2025;25:2312."
    )
    assert writeup.typed_numbers(text) == []


def test_russian_numbers_get_a_decimal_comma_and_a_space_between_thousands(monkeypatch):
    monkeypatch.setattr(writeup, "LANG", "ru")
    assert writeup.style("33,381") == "33 381"
    assert writeup.style("19.1%") == "19,1%"
    assert writeup.style("2020-2024") == "2020-2024"
    monkeypatch.setattr(writeup, "LANG", "en")
    assert writeup.style("33,381") == "33,381"


def test_every_claim_names_its_phrase_and_the_tables_it_is_tested_against():
    assert len(writeup.CLAIMS) > 70
    for english, _russian, test, where in writeup.CLAIMS:
        assert english and callable(test) and ".csv" in where
    assert len({english for english, *_ in writeup.CLAIMS}) == len(writeup.CLAIMS)


def test_a_table_of_the_text_is_built_as_markdown():
    assert writeup.markdown(["a", "b"], [["1", "2"]]) == "| a | b |\n| --- | --- |\n| 1 | 2 |"


def test_the_between_country_versions_hold_every_country_that_meets_the_rule(monkeypatch):
    def row(variant, iso3, rate, adjusted, included="True"):
        return {"variant": variant, "group": "all_causes", "iso3": iso3, "standardised_rate": rate,
                "adjusted_rate": adjusted, "included": included}  # fmt: skip

    table = (
        row("latest", "KAZ", "20", "21"), row("latest", "KGZ", "30", "40", "False"), row("latest", "TKM", "25", "30"),
        row("same_years", "KAZ", "22", "23"), row("same_years", "KGZ", "21", "26"), row("same_years", "TKM", "25", "24"),
    )  # fmt: skip
    monkeypatch.setattr(writeup, "table", lambda name: table)
    assert writeup.versions("all_causes") == [("TKM", "KAZ"), ("TKM", "KAZ"), ("TKM", "KAZ", "KGZ"),
                                              ("KGZ", "TKM", "KAZ")]  # fmt: skip
    assert writeup.versions("all_causes", ("KAZ", "TKM"))[3] == ("TKM", "KAZ")
