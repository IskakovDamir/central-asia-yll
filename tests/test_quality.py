import pytest

from cayll.quality import Counts, completeness_class, enough_years, ill_defined_class, unspecified_age_flag


def test_window_figures_are_ratios_of_sums():
    a = Counts(registered=90, estimated=100, ill_defined=9, unspecified_age=0, years=(2020,), lists=("104",))
    b = Counts(registered=10, estimated=100, ill_defined=5, unspecified_age=1, years=(2021,), lists=("103",))
    window = a + b
    assert window.completeness == pytest.approx(100 / 200)
    assert window.ill_defined_share == pytest.approx(14 / 100)
    assert window.unspecified_age_share == pytest.approx(1 / 100)
    assert window.years == (2020, 2021)
    assert window.lists == ("103", "104")


def test_empty_counts_give_no_ratio():
    assert Counts().completeness is None
    assert Counts().ill_defined_share is None


@pytest.mark.parametrize(
    ("value", "expected"),
    [(0.95, "high"), (0.90, "high"), (0.8999, "moderate"), (0.80, "moderate"), (0.7999, "low"), (None, "unknown")],
)
def test_completeness_thresholds(value, expected):
    assert completeness_class(value) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [(0.05, "acceptable"), (0.0999, "acceptable"), (0.10, "caveat"), (0.1999, "caveat"), (0.20, "broad groups only")],
)
def test_ill_defined_thresholds(value, expected):
    assert ill_defined_class(value) == expected


def test_unspecified_age_and_years_rules():
    assert unspecified_age_flag(0.0501)
    assert not unspecified_age_flag(0.05)
    assert not unspecified_age_flag(None)
    assert enough_years(3)
    assert not enough_years(2)
