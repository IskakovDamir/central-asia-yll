import pytest

from cayll.yll import ESP_WEIGHTS, STARTS, Yll, age_start, bucket, crude_rate, standardised_rate


def test_esp_1976_is_collapsed_onto_five_year_groups_with_85_plus():
    assert STARTS[0] == 0 and STARTS[1] == 5 and STARTS[-1] == 85
    assert ESP_WEIGHTS[0] == 1600 + 6400
    assert ESP_WEIGHTS[85] == 1000
    assert sum(ESP_WEIGHTS.values()) == 100_000


def test_age_labels_fall_into_standardisation_groups():
    assert [age_start(x) for x in ("0", "1", "1-4", "5-9", "85+", "95+")] == [0, 1, 1, 5, 85, 95]
    assert [bucket(x) for x in (0, 1, 4, 5, 84, 85, 90, 95)] == [0, 0, 0, 5, 80, 85, 85, 85]


def test_answer_is_bucketed_and_years_add_up():
    answer = {
        "yll_total": 30.0,
        "deaths_used": 3.0,
        "by_age": [
            {"age_group": "0", "yll": 10.0},
            {"age_group": "1", "yll": 5.0},
            {"age_group": "90-94", "yll": 7.0},
            {"age_group": "95+", "yll": 8.0},
        ],
    }
    one = Yll.from_answer(answer)
    assert one.by_age[0] == 15.0 and one.by_age[85] == 15.0
    two = one + one
    assert two.yll == 60.0 and two.deaths == 6.0 and two.by_age[0] == 30.0


def test_rates_against_a_hand_computed_example():
    yll = Yll(yll=0.0, deaths=0.0)
    yll.by_age[0] = 80.0  # rate 80 / 8,000 = 0.01 in 0-4
    yll.by_age[85] = 50.0  # rate 50 / 1,000 = 0.05 in 85+
    yll.yll = 130.0
    population = dict.fromkeys(STARTS, 1000.0)
    population[0] = 8000.0
    # weights: 8,000 for 0-4 and 1,000 for 85+ out of 100,000
    expected = (8000 * 0.01 + 1000 * 0.05) / 100_000 * 100_000
    assert standardised_rate(yll, population) == pytest.approx(expected)
    assert crude_rate(yll, population) == pytest.approx(130.0 / sum(population.values()) * 100_000)
