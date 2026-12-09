from cayll import writeup


def test_numbers_typed_by_hand_are_found():
    text = "The share rose to 22.2% in 2012, and 49 of the 134 comparisons differ."
    assert writeup.typed_numbers(text) == ["22.2%", "49", "134"]


def test_placeholders_and_the_allowed_forms_pass():
    text = (
        "In 2020-2024 deaths under U07.1 and B34.2 (ICD-10) reached {{uzb_b342_2020}}, see amendment 7 and "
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
    assert len(writeup.CLAIMS) > 40
    for english, _russian, test, where in writeup.CLAIMS:
        assert english and callable(test) and ".csv" in where
    assert len({english for english, *_ in writeup.CLAIMS}) == len(writeup.CLAIMS)


def test_a_table_of_the_text_is_built_as_markdown():
    assert writeup.markdown(["a", "b"], [["1", "2"]]) == "| a | b |\n| --- | --- |\n| 1 | 2 |"
