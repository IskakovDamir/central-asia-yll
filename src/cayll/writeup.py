"""Where every number, table and counted claim of the write-up comes from.

scripts/render_writeup.py fills the templates from this module and checks them:

- NUMBERS gives the table, row and column of each placeholder such as {{kaz_latest_completeness}}, and how it is
  printed. TABLES builds the tables of the text from the same files.
- CLAIMS lists the sentences that count or rank ("in all five", "the largest", "none"), each with the exact phrase
  that states it in a template and a test against the tables. PAPER_CLAIMS does the same for the manuscript in
  paper/, whose phrases are its own.
- TYPED lists the forms of number that may be typed into a template by hand (a year that labels a value, a constant
  of the plan, a code of a classification, a date, a figure from a cited paper). `typed_numbers` finds any other.
"""

from __future__ import annotations

import csv
import re
from collections.abc import Callable
from functools import cache
from pathlib import Path
from typing import NamedTuple

from cayll.server import ROOT

DERIVED = ROOT / "data" / "derived"


class Document(NamedTuple):
    lang: str  # the language that labels, tables and the number style follow (LANG while it is rendered)
    template: Path
    output: Path


DOCUMENTS = {  # the documents rendered from a template; the key names the document, and lang gives its language
    "writeup": Document("en", ROOT / "writeup" / "WRITEUP.template.md", ROOT / "WRITEUP.md"),
    "summary": Document("ru", ROOT / "writeup" / "SUMMARY.ru.template.md", ROOT / "writeup" / "SUMMARY.ru.md"),
    "paper": Document("en", ROOT / "paper" / "manuscript.template.md", ROOT / "paper" / "manuscript.md"),
}
IHME_LINE = "Source: Institute for Health Metrics and Evaluation. Used with permission. All rights reserved."
LANG = "en"  # language of the document being rendered; labels, tables and the number style follow it

C = ["KAZ", "KGZ", "TJK", "TKM", "UZB"]
COUNTRY = {
    "en": dict(zip(C, ["Kazakhstan", "Kyrgyzstan", "Tajikistan", "Turkmenistan", "Uzbekistan"], strict=True)),
    "ru": dict(zip(C, ["Казахстан", "Кыргызстан", "Таджикистан", "Туркменистан", "Узбекистан"], strict=True)),
}
GROUP = {
    "en": {
        "circulatory": "circulatory disease",
        "respiratory": "respiratory diseases",
        "all_other": "all other diseases (residual group)",
        "ill_defined": "ill-defined causes",
        "perinatal": "perinatal conditions",
        "neoplasms": "neoplasms",
        "other_external": "other external causes",
        "infectious": "infectious and parasitic diseases",
    },
    "ru": {
        "circulatory": "болезни системы кровообращения",
        "respiratory": "болезни органов дыхания",
        "all_other": "прочие болезни (остаточная группа)",
        "ill_defined": "неточно обозначенные причины",
        "perinatal": "перинатальные состояния",
        "neoplasms": "новообразования",
        "other_external": "прочие внешние причины",
        "infectious": "инфекционные и паразитарные болезни",
    },
}
# Short names, in the author's words, for the List 1 categories that the text mentions (WHO's own table of names
# stays in WHO's documentation, Table 8).
LIST1 = {
    "1061": "remainder of nervous system diseases",
    "1066": "hypertensive diseases",
    "1067": "ischaemic heart diseases",
    "1068": "other heart diseases",
    "1069": "cerebrovascular diseases",
    "1080": "diseases of the liver",
    "1092": "perinatal conditions",
    "1094": "ill-defined causes",
}


@cache
def table(name: str) -> tuple[dict[str, str], ...]:
    with (DERIVED / name).open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def rows(name: str, **where: str) -> list[dict[str, str]]:
    return [r for r in table(name) if all(r[k] == v for k, v in where.items())]


def cell(name: str, column: str, **where: str) -> str:
    found = rows(name, **where)
    if len(found) != 1:
        raise ValueError(f"{name} {where}: {len(found)} rows, expected 1")
    return found[0][column]


def source(name: str, column: str, **where: str) -> str:
    return f"{name}: {', '.join(f'{k}={v}' for k, v in where.items())}; column {column}"


def one(name: str, column: str, **where: str) -> tuple[float, str]:
    return float(cell(name, column, **where)), source(name, column, **where)


def text(name: str, column: str, **where: str) -> tuple[str, str]:
    return cell(name, column, **where), source(name, column, **where)


def agg(name: str, column: str, func: Callable, label: str, where: Callable) -> tuple[float, str]:
    values = [float(r[column]) for r in table(name) if where(r) and r[column] != ""]
    return func(values), f"{name}: {label}; column {column}"


def pct(v: float, digits: int = 1) -> str:
    return f"{v * 100:.{digits}f}%"


def points(v: float) -> str:
    return f"{v * 100:.1f}"


def r2(v: float) -> str:
    return f"{v:.2f}"


def r3(v: float) -> str:
    return f"{v:.3f}"


def n0(v: float) -> str:
    return f"{v:,.0f}"


def n0abs(v: float) -> str:
    return f"{abs(v):,.0f}"


def n1(v: float) -> str:
    return f"{v:,.1f}"


def group_label(code: str) -> str:
    return GROUP[LANG][code]


def style(value: str) -> str:
    """Russian number style in the Russian document: a space between thousands and a decimal comma."""
    if LANG != "ru" or not re.fullmatch(r"-?[\d,]+(\.\d+)?%?", value):
        return value
    return value.replace(",", "\u00a0").replace(".", ",")


NUMBERS: dict[str, tuple[Callable[[], tuple[float | str, str]], Callable[[float | str], str]]] = {}


def add(key: str, getter: Callable[[], tuple[float | str, str]], fmt: Callable = str) -> None:
    NUMBERS[key] = (getter, fmt)


def subtract(a: float, b: float) -> float:
    return a - b


def divide(a: float, b: float) -> float:
    return a / b


def both(a: Callable, b: Callable, func: Callable[[float, float], float], label: str) -> Callable:
    """A number computed from two table values, with both sources."""
    return lambda: (func(a()[0], b()[0]), f"{label} of [{a()[1]}] and [{b()[1]}]")


# --- years with data and windows -------------------------------------------------------------------------------
Q, QY = "quality_by_window.csv", "quality_by_year.csv"


def years_of(iso3: str) -> list[int]:
    return sorted(int(r["year"]) for r in rows(QY, iso3=iso3, sex="ALL"))


def gap(iso3: str) -> tuple[str, str]:
    years = years_of(iso3)
    missing = [y for y in range(years[0], years[-1] + 1) if y not in years]
    return f"{missing[0]}-{missing[-1]}", f"{QY}: years of {iso3} without a row between its first and last year"


def lag(func: Callable) -> tuple[float, str]:
    last = {c: years_of(c)[-1] for c in C}
    value = func(last[c] - last["TKM"] for c in C if c != "TKM")
    return float(value), f"{QY}: {func.__name__} over the other countries of their last year minus Turkmenistan's"


add("first_year", lambda: (str(min(years_of(c)[0] for c in C)), f"{QY}: first year with data"))
add("last_year", lambda: (str(max(years_of(c)[-1] for c in C)), f"{QY}: last year with data"))
add("tjk_gap", lambda: gap("TJK"))
add("uzb_gap", lambda: gap("UZB"))
add("tkm_last_year", lambda: (str(years_of("TKM")[-1]), f"{QY}: last year of TKM"))
add("tkm_lag_min", lambda: lag(min), n0)
add("tkm_lag_max", lambda: lag(max), n0)
add("early_years", lambda: text(Q, "years", iso3="KAZ", window="early", sex="ALL"))
for c in C:
    k = c.lower()
    for w in ("early", "latest"):
        add(f"{k}_{w}_years", lambda c=c, w=w: text(Q, "years", iso3=c, window=w, sex="ALL"))
        add(f"{k}_{w}_completeness", lambda c=c, w=w: one(Q, "completeness", iso3=c, window=w, sex="ALL"), r2)
        add(f"{k}_{w}_illdef", lambda c=c, w=w: one(Q, "ill_defined_share", iso3=c, window=w, sex="ALL"), pct)
add("kaz_pre_pandemic_years", lambda: text(Q, "years", iso3="KAZ", window="pre_pandemic", sex="ALL"))
add("tjk_pre_pandemic_years", lambda: text(Q, "years", iso3="TJK", window="pre_pandemic", sex="ALL"))
add("tkm_latest_completeness_female", lambda: one(Q, "completeness", iso3="TKM", window="latest", sex="FEMALE"), r2)
add("tkm_latest_completeness_male", lambda: one(Q, "completeness", iso3="TKM", window="latest", sex="MALE"), r2)
add("max_unspecified", lambda: agg(Q, "unspecified_age_share", max, "maximum over all windows, sex=ALL",
                                   lambda r: r["sex"] == "ALL"), pct)  # fmt: skip
add("kgz_2008_completeness", lambda: one(QY, "completeness", iso3="KGZ", year="2008", sex="ALL"), r2)
add("kgz_2023_completeness", lambda: one(QY, "completeness", iso3="KGZ", year="2023", sex="ALL"), r2)
add("kgz_2019_registered", lambda: one(QY, "registered_deaths", iso3="KGZ", year="2019", sex="ALL"), n0)
add("kgz_2019_wpp", lambda: one(QY, "wpp_deaths", iso3="KGZ", year="2019", sex="ALL"), n0)


def runs(iso3: str) -> tuple[str, str]:
    """The years with data of a country as runs of consecutive years, such as "1991-2005, 2016-2022"."""
    spans: list[list[int]] = []
    for year in years_of(iso3):
        if spans and year == spans[-1][1] + 1:
            spans[-1][1] = year
        else:
            spans.append([year, year])
    text_ = ", ".join(f"{a}-{b}" if a != b else str(a) for a, b in spans)
    return text_, f"{QY}: years of {iso3} with a row, sex=ALL, as runs of consecutive years"


for c in C:  # the manuscript's table of the data by country and window (paper/manuscript.template.md, Table 1)
    k = c.lower()
    add(f"{k}_data_years", lambda c=c: runs(c))
    for w in ("early", "latest"):
        add(f"{k}_{w}_deaths", lambda c=c, w=w: one(Q, "registered_deaths", iso3=c, window=w, sex="ALL"), n0)
        add(f"{k}_{w}_lists", lambda c=c, w=w: text(Q, "icd_lists", iso3=c, window=w, sex="ALL"))

# --- Kazakhstan's coding shifts --------------------------------------------------------------------------------
N, DS = "posthoc_nervous_system.csv", "posthoc_death_shares_by_year.csv"


def share(group: str, year: int) -> Callable:
    """Kazakhstan's share of registered deaths in a group and year, from the counts so that it is rounded once."""
    return both(
        lambda: one(DS, "deaths", iso3="KAZ", year=str(year), group=group),
        lambda: one(DS, "deaths", iso3="KAZ", year=str(year), group="all_causes"),
        divide,
        "ratio",
    )


for label, group in (("circ", "circulatory"), ("illdef", "ill_defined"), ("resp", "respiratory"),
                     ("dig", "digestive"), ("diab", "diabetes"), ("other", "all_other")):  # fmt: skip
    for year in (2004, 2008, 2012, 2013, 2019, 2024):
        add(f"kaz_{label}_{year}", share(group, year), pct)


KA = "posthoc_kazakhstan_by_age.csv"
KA_GROUPS = {"circ": "circulatory", "illdef": "ill_defined", "resp": "respiratory", "dig": "digestive",
             "endo": "endocrine", "other": "all_other", "all": "all_causes"}  # fmt: skip
KA_BANDS = {"young": "under_75", "old": "age_75_and_over", "70_74": "age_70_74", "75_79": "age_75_79"}


def by_age(label: str, band: str, year: int) -> Callable:
    """Kazakhstan's deaths in a group and age band in one of the years around its two steps."""
    return lambda: one(KA, KA_BANDS[band], iso3="KAZ", year=str(year), group=KA_GROUPS[label])


for label in KA_GROUPS:
    for band in KA_BANDS:
        for year in (2008, 2012, 2013):
            add(f"kaz_{band}_{label}_{year}", by_age(label, band, year), n0)
    add(f"kaz_old_{label}_change_2012_2013", both(by_age(label, "old", 2013), by_age(label, "old", 2012), subtract,
                                                  "difference"), n0abs)  # fmt: skip
    add(f"kaz_old_{label}_change_2008_2012", both(by_age(label, "old", 2012), by_age(label, "old", 2008), subtract,
                                                  "difference"), n0abs)  # fmt: skip
KA_RISING = ("circ", "resp", "dig", "endo", "other")  # the groups that rise at ages 75 and over from 2012 to 2013
KA_RISING_SOURCE = (f"{KA}: age_75_and_over, 2013 minus 2012, summed over circulatory, respiratory, digestive, "
                    "endocrine and all_other")  # fmt: skip
add("kaz_old_rise_2012_2013", lambda: (sum(by_age(g, "old", 2013)()[0] - by_age(g, "old", 2012)()[0]
                                           for g in KA_RISING), KA_RISING_SOURCE), n0)  # fmt: skip


def uzb_pandemic(r: dict[str, str]) -> bool:
    return r["iso3"] == "UZB" and r["year"] >= "2020"


add("kaz_circ_fall_2008_2012", both(share("circulatory", 2008), share("circulatory", 2012), subtract, "difference"),
    points)  # fmt: skip
add("kaz_circ_fall_2004_2024", both(share("circulatory", 2004), share("circulatory", 2024), subtract, "difference"),
    points)  # fmt: skip
for year in (2004, 2008, 2012, 2024):
    add(f"kaz_g_{year}", lambda y=year: one(N, "nervous_g00_g99_share", iso3="KAZ", year=str(y), sex="ALL"), pct)
add("kaz_g93_2013", lambda: one(N, "g93_share", iso3="KAZ", year="2013", sex="ALL"), pct)
add("kaz_g93_2024", lambda: one(N, "g93_share", iso3="KAZ", year="2024", sex="ALL"), pct)
add("kaz_g93_deaths_2024", lambda: one(N, "g93", iso3="KAZ", year="2024", sex="ALL"), n0)
add("others_g_max", lambda: agg(N, "nervous_g00_g99_share", max, "maximum over KGZ, TJK, TKM and UZB, sex=ALL, "
                                "leaving out UZB 2022", lambda r: r["sex"] == "ALL" and r["iso3"] != "KAZ"
                                and not (r["iso3"] == "UZB" and r["year"] == "2022")), pct)  # fmt: skip
add("uzb_g_2022", lambda: one(N, "nervous_g00_g99_share", iso3="UZB", year="2022", sex="ALL"), pct)

# --- COVID-19 codes --------------------------------------------------------------------------------------------
CV = "posthoc_covid_codes.csv"
for year in (2020, 2021, 2022):
    add(f"uzb_b342_{year}", lambda y=year: one(CV, "coronavirus_code_deaths", iso3="UZB", year=str(y)), n0)
add("kaz_b342_2020", lambda: one(CV, "coronavirus_code_deaths", iso3="KAZ", year="2020"), n0)
add("kaz_u07_2020", lambda: one(CV, "covid_group", iso3="KAZ", year="2020"), n0)
add("uzb_b34_2019_bound", lambda: one(CV, "coronavirus_code_at_most", iso3="UZB", year="2019"), n0)
add("kaz_b342_other_max", lambda: agg(CV, "coronavirus_code_at_most", max, "maximum over KAZ, years other than 2020",
                                      lambda r: r["iso3"] == "KAZ" and r["year"] != "2020"), n0)  # fmt: skip
add("uzb_b342_total", lambda: agg(CV, "coronavirus_code_deaths", sum, "sum over UZB, 2020-2024", uzb_pandemic), n0)
add("uzb_deaths_rise_2019_2020", both(lambda: one(CV, "all_causes", iso3="UZB", year="2020"),
                                      lambda: one(CV, "all_causes", iso3="UZB", year="2019"), subtract, "difference"),
    n0)  # fmt: skip


def years_span(name: str, label: str, where: Callable) -> tuple[str, str]:
    """The first and last year of the rows of a table that ``where`` keeps."""
    years = sorted(r["year"] for r in table(name) if where(r))
    return f"{years[0]}-{years[-1]}", f"{name}: first and last year of {label}"


add("uzb_b342_years", lambda: years_span(CV, "UZB from 2020", uzb_pandemic))
add("tjk_covid_years", lambda: years_span(CV, "TJK", lambda r: r["iso3"] == "TJK"))
add("uzb_b342_share_of_infectious", both(
    lambda: agg(CV, "coronavirus_code_deaths", sum, "sum over UZB, 2020-2024", uzb_pandemic),
    lambda: agg(CV, "infectious", sum, "sum over UZB, 2020-2024", uzb_pandemic), lambda a, b: a / b, "ratio"),
    lambda v: pct(v, 0))  # fmt: skip

# --- YLL shares, changes between the windows, between countries ----------------------------------------------------
Y, YC, YY = "yll_who_ghe_by_window.csv", "posthoc_shares_circulatory_combined.csv", "yll_who_ghe_by_year.csv"
for c in C:
    k = c.lower()
    for w in ("early", "latest"):
        add(f"{k}_{w}_ypd", lambda c=c, w=w: one(Y, "yll_per_death", iso3=c, window=w, sex="ALL",
                                                group="all_causes"), n1)  # fmt: skip
        add(f"{k}_{w}_share_circulatory", lambda c=c, w=w: one(YC, "share_of_yll", iso3=c, window=w, sex="ALL",
                                                               group="circulatory"), pct)  # fmt: skip
        for g in ("respiratory", "infectious", "ihd", "other_circulatory", "perinatal", "ill_defined", "all_other"):
            add(f"{k}_{w}_share_{g}", lambda c=c, w=w, g=g: one(Y, "share_of_yll", iso3=c, window=w, sex="ALL",
                                                                 group=g), pct)  # fmt: skip
PERINATAL_YEARS = (("KAZ", 2007), ("KAZ", 2008), ("KGZ", 2003), ("KGZ", 2004), ("TKM", 2006), ("TKM", 2015),
                   ("UZB", 2013), ("UZB", 2015))  # fmt: skip
for c, year in PERINATAL_YEARS:
    add(f"{c.lower()}_perinatal_{year}", lambda c=c, y=year: one(YY, "deaths", iso3=c, year=str(y), sex="ALL",
                                                                 group="perinatal"), n0)  # fmt: skip

W, WC = "section7_within.csv", "posthoc_circulatory_combined_change.csv"
for c in C:
    for g in ("all_causes", "respiratory", "infectious", "ihd", "other_circulatory", "perinatal", "neoplasms",
              "digestive", "diabetes"):  # fmt: skip
        add(f"{c.lower()}_ratio_{g}", lambda c=c, g=g: one(W, "rate_ratio", iso3=c, sex="ALL", group=g), r2)
    add(f"{c.lower()}_ratio_circulatory", lambda c=c: one(WC, "rate_ratio", iso3=c, sex="ALL", group="circulatory"), r2)
add("uzb_ratio_ihd_and_other", lambda: one(WC, "rate_ratio", iso3="UZB", sex="ALL",
                                           group="ihd_and_other_circulatory"), r2)  # fmt: skip
add("uzb_prepandemic_ratio_infectious", lambda: one("section9_pre_pandemic_within.csv", "rate_ratio", iso3="UZB",
                                                    sex="ALL", group="infectious"), r2)  # fmt: skip
I11 = "posthoc_uzbekistan_i11.csv"
add("uzb_i11_share_min", lambda: agg(I11, "i11_share", min, "minimum over the ICD-10 years", lambda r: True),
    lambda v: pct(v, 0))  # fmt: skip
add("uzb_i11_share_max", lambda: agg(I11, "i11_share", max, "maximum over the ICD-10 years", lambda r: True),
    lambda v: pct(v, 0))  # fmt: skip
SX = "results_by_sex.csv"
add("sex_ratio_min", lambda: agg(SX, "men_to_women_rate_ratio", min, "minimum over countries and windows",
                                 lambda r: True), r2)  # fmt: skip
add("sex_ratio_max", lambda: agg(SX, "men_to_women_rate_ratio", max, "maximum over countries and windows",
                                 lambda r: True), r2)  # fmt: skip

B, BS = "section7_between.csv", "posthoc_between_sensitivity.csv"
for c in ("KAZ", "TKM", "UZB"):
    k = c.lower()
    for g in ("all_causes", "ihd", "transport", "suicide", "other_circulatory"):
        add(f"{k}_between_{g}", lambda c=c, g=g: one(B, "standardised_rate", iso3=c, sex="ALL", group=g), n0)
    add(f"{k}_same_all_causes", lambda c=c: one(BS, "standardised_rate", variant="same_years", iso3=c,
                                                group="all_causes"), n0)  # fmt: skip
    add(f"{k}_adjusted_all_causes", lambda c=c: one(BS, "adjusted_rate", variant="latest", iso3=c,
                                                    group="all_causes"), n0)  # fmt: skip
for c in ("KAZ", "KGZ", "TKM", "UZB"):
    add(f"{c.lower()}_same_adjusted_all_causes", lambda c=c: one(BS, "adjusted_rate", variant="same_years", iso3=c,
                                                                 group="all_causes"), n0)  # fmt: skip
    add(f"{c.lower()}_same_transport", lambda c=c: one(BS, "standardised_rate", variant="same_years", iso3=c,
                                                       group="transport"), n0)  # fmt: skip
    add(f"{c.lower()}_same_adjusted_transport", lambda c=c: one(BS, "adjusted_rate", variant="same_years", iso3=c,
                                                                group="transport"), n0)  # fmt: skip
add("kgz_same_all_causes", lambda: one(BS, "standardised_rate", variant="same_years", iso3="KGZ", group="all_causes"),
    n0)  # fmt: skip
add("kgz_same_completeness", lambda: one(BS, "completeness", variant="same_years", iso3="KGZ", group="all_causes"), r2)
add("same_years", lambda: text(BS, "years", variant="same_years", iso3="KAZ", group="all_causes"))


def lead(first: tuple[str, str, str], second: tuple[str, str, str]) -> Callable:
    """By how much the all-cause rate of one (variant, column, country) exceeds that of another, as a share."""
    cells = [lambda v=v: one(BS, v[1], variant=v[0], iso3=v[2], group="all_causes") for v in (first, second)]
    return both(cells[0], cells[1], lambda a, b: a / b - 1, "relative difference")


add("kaz_tkm_same_gap", lead(("same_years", "standardised_rate", "KAZ"), ("same_years", "standardised_rate", "TKM")),
    pct)  # fmt: skip
add("uzb_kaz_adjusted_gap", lead(("latest", "adjusted_rate", "UZB"), ("latest", "adjusted_rate", "KAZ")), pct)

# --- regional comparison ---------------------------------------------------------------------------------------
S, SP = "sdr_ratios.csv", "posthoc_sdr_all_cause_periods.csv"
for c in C:
    k = c.lower()
    for m, label in (("HFAMDB_113", "all"), ("HFAMDB_275", "circ"), ("HFAMDB_377", "ext"), ("HFAMDB_782", "ill")):
        for w in ("early", "latest"):
            add(f"{k}_sdr_{label}_{w}", lambda c=c, w=w, m=m: one(S, "ratio_to_who_euro", measure=m, iso3=c,
                                                                  window=w), r2)  # fmt: skip
    for period, label in (("pre_pandemic", "pre"), ("pandemic", "pandemic"), ("after_pandemic", "after")):
        add(f"{k}_sdr_all_{label}", lambda c=c, p=period: one(SP, "ratio_to_who_euro", iso3=c, period=p), r2)
    for period, label in (("early", "early"), ("pre_pandemic", "pre"), ("latest", "latest")):
        add(f"{k}_sdr_completeness_{label}", lambda c=c, p=period: one(SP, "completeness", iso3=c, period=p), r2)


def since_early(c: str, column: str, period: str) -> Callable:
    """How many times a column of the regional comparison grew between 1991-1995 and a later period."""
    return both(lambda: one(SP, column, iso3=c, period=period), lambda: one(SP, column, iso3=c, period="early"),
                divide, "ratio")  # fmt: skip


def per_completeness(c: str, period: str) -> Callable:
    """The ratio to the Region divided by registration completeness of the same years."""
    return both(lambda: one(SP, "ratio_to_who_euro", iso3=c, period=period),
                lambda: one(SP, "completeness", iso3=c, period=period), divide, "ratio")  # fmt: skip


def span(name: str, column: str, **where: str) -> tuple[str, str]:
    """The first and last of the years listed in a cell, as "2015-2019", or the year itself when there is one."""
    years = cell(name, column, **where).split()
    return (years[0] if len(years) == 1 else f"{years[0]}-{years[-1]}"), source(name, column, **where)


add("tjk_sdr_growth", since_early("TJK", "ratio_to_who_euro", "latest"), r2)
add("tjk_completeness_growth", since_early("TJK", "completeness", "latest"), r2)
add("kaz_sdr_growth", since_early("KAZ", "ratio_to_who_euro", "pre_pandemic"), r2)
add("kaz_sdr_completeness_growth", since_early("KAZ", "completeness", "pre_pandemic"), r2)
add("kaz_sdr_per_completeness_early", per_completeness("KAZ", "early"), r2)
add("kaz_sdr_per_completeness_pre", per_completeness("KAZ", "pre_pandemic"), r2)
add("sdr_pre_years", lambda: span(SP, "years_used", iso3="KAZ", period="pre_pandemic"))
add("sdr_pandemic_years", lambda: span(SP, "years_used", iso3="KAZ", period="pandemic"))
add("sdr_after_year", lambda: span(SP, "years_used", iso3="KAZ", period="after_pandemic"))
for c in C:
    add(f"{c.lower()}_sdr_latest_years", lambda c=c: span(SP, "years_used", iso3=c, period="latest"))

# --- GBD comparison and the two benchmarks ---------------------------------------------------------------------
G, GS, GD, BM = (
    "gbd_comparison.csv",
    "gbd_comparison_spearman.csv",
    "gbd_disagreement_counts.csv",
    "posthoc_benchmarks.csv",
)
for c in C:
    k = c.lower()
    for w in ("early", "latest"):
        add(f"{k}_gbd_all_{w}", lambda c=c, w=w: one(G, "ratio", iso3=c, window=w, group="all_causes"), r2)
        add(f"{k}_bench_completeness_{w}", lambda c=c, w=w: one(BM, "completeness", iso3=c, window=w), r2)
        add(f"{k}_gbd_large_{w}", lambda c=c, w=w: one(GD, "large_disagreements", iso3=c, window=w), n0)
    add(f"{k}_gbd_latest_years", lambda c=c: text(BM, "years", iso3=c, window="latest"))


def per_registered_death(c: str, window: str) -> Callable:
    """The all-cause age-standardised YLL rate of a window divided by its registration completeness."""
    return both(lambda: one(W, f"{window}_rate", iso3=c, sex="ALL", group="all_causes"),
                lambda: one(Q, "completeness", iso3=c, window=window, sex="ALL"), divide, "ratio")  # fmt: skip


add("tkm_adjusted_ratio_all_causes", both(per_registered_death("TKM", "latest"), per_registered_death("TKM", "early"),
                                          divide, "ratio"), r2)  # fmt: skip
add("gbd_large_min", lambda: agg(GD, "large_disagreements", min, "minimum over countries and windows",
                                 lambda r: r["iso3"] != "ALL"), n0)  # fmt: skip
add("gbd_rho_min", lambda: agg(GS, "spearman", min, "minimum over countries and windows", lambda r: True), r2)
add("gbd_rho_max", lambda: agg(GS, "spearman", max, "maximum over countries and windows", lambda r: True), r2)
add("gbd_othercirc_min", lambda: agg(G, "ratio", min, "minimum over group=other_circulatory",
                                     lambda r: r["group"] == "other_circulatory"), r2)  # fmt: skip
add("gbd_othercirc_max", lambda: agg(G, "ratio", max, "maximum over group=other_circulatory",
                                     lambda r: r["group"] == "other_circulatory"), r2)  # fmt: skip
add("kaz_gbd_ihd_latest", lambda: one(G, "ratio", iso3="KAZ", window="latest", group="ihd"), r2)
add("kaz_gbd_covid_latest", lambda: one(G, "ratio", iso3="KAZ", window="latest", group="covid"), r2)
add("kgz_gbd_covid_latest", lambda: one(G, "ratio", iso3="KGZ", window="latest", group="covid"), r2)
add("tjk_gbd_perinatal_latest", lambda: one(G, "ratio", iso3="TJK", window="latest", group="perinatal"), r2)
add("uzb_gbd_perinatal_latest", lambda: one(G, "ratio", iso3="UZB", window="latest", group="perinatal"), r2)
add("gbd_compared", lambda: one(GD, "groups_compared", iso3="ALL"), n0)
add("gbd_large", lambda: one(GD, "large_disagreements", iso3="ALL"), n0)
add("gbd_below", lambda: one(GD, "below_0_67", iso3="ALL"), n0)
add("gbd_above", lambda: one(GD, "above_1_5", iso3="ALL"), n0)
add("gbd_groups_mapped", lambda: (float(len({r["group"] for r in table(G)} - {"all_causes"})),
                                  f"{G}: number of distinct groups other than all_causes"), n0)  # fmt: skip
add("n_groups", lambda: (float(len({r["group"] for r in table(Y)} - {"all_causes"})),
                         f"{Y}: number of distinct groups other than all_causes"), n0)  # fmt: skip
add("bench_total", lambda: (float(len(table(BM))), f"{BM}: number of rows"), n0)
add("bench_agree", lambda: (float(len(rows(BM, benchmarks_agree="True"))), f"{BM}: rows with benchmarks_agree"), n0)

# --- sensitivity analyses --------------------------------------------------------------------------------------
R, D = "section9_rank_correlations.csv", "section9_differences.csv"
for name in ("gbd_life_table", "pre_pandemic", "ill_defined_spread"):
    add(f"rho_{name}_min", lambda name=name: agg(R, "spearman", min, f"minimum over sensitivity={name}",
                                                 lambda r: r["sensitivity"] == name), r3)  # fmt: skip
add("tkm_spread_cereb_main", lambda: one(D, "main", sensitivity="ill_defined_spread", kind="sign of rate change",
                                         iso3="TKM", sex="ALL", group="cerebrovascular"), n0abs)  # fmt: skip
add("tkm_spread_cereb_sens", lambda: one(D, "sensitivity_value", sensitivity="ill_defined_spread",
                                         kind="sign of rate change", iso3="TKM", sex="ALL",
                                         group="cerebrovascular"), n0)  # fmt: skip
add("uzb_prepandemic_suicide_main", lambda: one(D, "main", sensitivity="pre_pandemic", kind="sign of rate change",
                                                iso3="UZB", sex="ALL", group="suicide"), n0abs)  # fmt: skip
add("uzb_prepandemic_suicide_sens", lambda: one(D, "sensitivity_value", sensitivity="pre_pandemic",
                                                kind="sign of rate change", iso3="UZB", sex="ALL",
                                                group="suicide"), n1)  # fmt: skip

# --- records ---------------------------------------------------------------------------------------------------
ST, SRC = "standard_population_check.csv", "sources.csv"
add("std_country_years", lambda: one(ST, "country_years", standard="ESP 1976"), n0)
add("std_1976_gap", lambda: one(ST, "median_absolute", standard="ESP 1976"), pct)
add("std_2013_gap", lambda: one(ST, "median_absolute", standard="ESP 2013"), pct)


@cache
def manifest() -> tuple[dict[str, str], ...]:
    csv.field_size_limit(10**8)
    with (ROOT / "data" / "manifest.csv").open(newline="") as handle:
        return tuple({"tool": r["tool"], "retrieved_at": r["retrieved_at"]} for r in csv.DictReader(handle))


def who_files_date() -> tuple[str, str]:
    dates = {r["last_modified_or_updated"][5:16] for r in rows(SRC, source="WHO Mortality Database")}
    (date,) = dates  # every file carries the same Last-Modified date
    day, month, year = date.split()
    months = {"Sep": "September"}
    return f"{int(day)} {months[month]} {year}", f"{SRC}: Last-Modified date of the WHO Mortality Database files"


add("manifest_rows", lambda: (float(len(manifest())), "data/manifest.csv: number of rows (stored answers)"), n0)
add("manifest_yll_rows", lambda: (float(sum(r["tool"] == "compute_years_of_life_lost" for r in manifest())),
                                  "data/manifest.csv: rows with tool=compute_years_of_life_lost"), n0)  # fmt: skip
add("first_retrieved", lambda: (min(r["retrieved_at"] for r in manifest())[11:16],
                                "data/manifest.csv: earliest retrieved_at (UTC)"))  # fmt: skip
add("icd9_downloaded", lambda: (cell(SRC, "downloaded_at", item="morticd09.zip")[11:16],
                                f"{SRC}: item=morticd09.zip; column downloaded_at (UTC)"))  # fmt: skip
add("who_files", lambda: (float(len(rows(SRC, source="WHO Mortality Database"))),
                          f"{SRC}: number of WHO Mortality Database files"), n0)  # fmt: skip
add("who_files_date", who_files_date)

# --- numbers that only the manuscript uses ----------------------------------------------------------------------
# Each reads a cell of a table in data/derived (or divides two cells, as kaz_sdr_growth above does); none is a new
# analysis. They answer the reviews of the manuscript of 2026-12-21.
for c in C:
    k = c.lower()
    for w in ("early", "latest"):  # the all-cause age-standardised YLL rate of each window, both sexes
        add(f"{k}_{w}_rate_all", lambda c=c, w=w: one(W, f"{w}_rate", iso3=c, sex="ALL", group="all_causes"), n0)
        for g in ("respiratory", "infectious"):
            add(f"{k}_{w}_ypd_{g}", lambda c=c, w=w, g=g: one(Y, "yll_per_death", iso3=c, window=w, sex="ALL",
                                                               group=g), n1)  # fmt: skip
    add(f"{k}_gbd_othercirc_latest", lambda c=c: one(G, "ratio", iso3=c, window="latest", group="other_circulatory"),
        r2)  # fmt: skip
for c in ("KAZ", "KGZ", "TKM"):  # Tajikistan's and Uzbekistan's are above
    add(f"{c.lower()}_gbd_perinatal_latest", lambda c=c: one(G, "ratio", iso3=c, window="latest", group="perinatal"),
        r2)  # fmt: skip
P9 = "section9_pre_pandemic_within.csv"
for c in ("KAZ", "UZB"):
    add(f"{c.lower()}_prepandemic_ratio_all_causes", lambda c=c: one(P9, "rate_ratio", iso3=c, sex="ALL",
                                                                     group="all_causes"), r2)  # fmt: skip
    add(f"{c.lower()}_prepandemic_rate_all", lambda c=c: one(P9, "latest_rate", iso3=c, sex="ALL", group="all_causes"),
        n0)  # fmt: skip
for c, g in (("UZB", "cerebrovascular"), ("TKM", "congenital"), ("TJK", "congenital")):
    add(f"{c.lower()}_ratio_{g}", lambda c=c, g=g: one(W, "rate_ratio", iso3=c, sex="ALL", group=g), r2)
for year in (2013, 2022, 2024):  # the highest and the lowest share, and the last year
    add(f"uzb_i11_share_{year}", lambda y=year: one(I11, "i11_share", year=str(y)), lambda v: pct(v, 0))
L1 = "list1_ranking.csv"
for c, code, label in (("KAZ", "1061", "nervous"), ("KAZ", "1094", "illdef"), ("UZB", "1066", "hypertensive"),
                       ("UZB", "1068", "otherheart"), ("UZB", "1070", "athero")):  # fmt: skip
    add(f"{c.lower()}_list1_{label}", lambda c=c, code=code: one(L1, "share_of_deaths", iso3=c, sex="ALL", code=code),
        pct)  # fmt: skip
for year in (1991, 1995, 2012, 2019, 2023):  # Kazakhstan's registered deaths against the UN's estimate by year
    add(f"kaz_{year}_completeness_3", lambda y=year: one(QY, "completeness", iso3="KAZ", year=str(y), sex="ALL"), r3)
for year in (1991, 1995):
    add(f"kaz_{year}_completeness", lambda y=year: one(QY, "completeness", iso3="KAZ", year=str(y), sex="ALL"), r2)
for year in (2009, 2010, 2011, 2015, 2016, 2022, 2023):  # Kazakhstan's yearly shares around the two steps
    add(f"kaz_illdef_{year}", share("ill_defined", year), pct)
for year in (2009, 2010, 2011):
    add(f"kaz_circ_{year}", share("circulatory", year), pct)
for group, label in (("ihd", "ihd"), ("other_circulatory", "othercirc")):  # the change of list in 2004
    for year in (2003, 2004):
        add(f"kaz_{label}_{year}", share(group, year), pct)
add("kaz_latest_illdef_female", lambda: one(Q, "ill_defined_share", iso3="KAZ", window="latest", sex="FEMALE"), pct)
for c, year in (("TKM", 2010), ("TJK", 2003), ("TJK", 2016)):
    add(f"{c.lower()}_perinatal_{year}", lambda c=c, y=year: one(YY, "deaths", iso3=c, year=str(y), sex="ALL",
                                                                 group="perinatal"), n0)  # fmt: skip
for year in (1998, 1999):  # Turkmenistan's change of list from 09N to 101
    add(f"tkm_{year}_completeness", lambda y=year: one(QY, "completeness", iso3="TKM", year=str(y), sex="ALL"), r2)
    add(f"tkm_{year}_registered", lambda y=year: one(QY, "registered_deaths", iso3="TKM", year=str(y), sex="ALL"), n0)
for c, year in (("KAZ", 1991), ("KAZ", 1995), ("TJK", 1993)):  # the annual all-cause rate in the early window
    add(f"{c.lower()}_rate_{year}", lambda c=c, y=year: one(YY, "standardised_rate", iso3=c, year=str(y), sex="ALL",
                                                            group="all_causes"), n0)  # fmt: skip
add("tkm_latest_maternal_deaths", lambda: one(Y, "deaths", iso3="TKM", window="latest", sex="ALL", group="maternal"),
    n0)  # fmt: skip
add("std_1976_largest", lambda: one(ST, "largest_absolute", standard="ESP 1976"), lambda v: pct(v, 0))
add("max_unspecified_any_sex", lambda: agg(Q, "unspecified_age_share", max, "maximum over all windows and sexes",
                                           lambda r: True), pct)  # fmt: skip
add("kgz_sdr_growth", since_early("KGZ", "ratio_to_who_euro", "pre_pandemic"), r2)
add("kgz_gbd_bench_growth", both(lambda: one(BM, "gbd_all_cause_ratio", iso3="KGZ", window="latest"),
                                 lambda: one(BM, "gbd_all_cause_ratio", iso3="KGZ", window="early"), divide, "ratio"),
    r2)  # fmt: skip


add("claims_tested", lambda: (float(len(CLAIMS)), "writeup/claims.csv: number of rows (statements tested)"), n0)
add("claims_tested_ru", lambda: (float(sum(bool(ru) for _, ru, _, _ in CLAIMS)),
                                 "writeup/claims.csv: rows with a phrase of the Russian summary"), n0)  # fmt: skip


# --- amendment 11: what the correction of the infant split changed ------------------------------------------------
A11 = "amendment11_changes.csv"


def corrected(source: str, column: str, how: Callable[[float], str], **where: str) -> bool:
    """Whether amendment 11 changed a value of a table as it is printed (rows of A11 for that value, printed by how)."""
    found = rows(A11, source=source, column=column, **where)
    return any(how(float(r["before"])) != how(float(r["after"])) for r in found)


def largest_change(source: str, column: str, **where: str) -> tuple[float, str]:
    found = rows(A11, source=source, column=column, **where)
    where_text = ", ".join(f"{k}={v}" for k, v in where.items())
    return max(abs(float(r["after"]) / float(r["before"]) - 1) for r in found), (
        f"{A11}: source={source}, column={column}, {where_text}; largest relative change of {len(found)} rows"
    )


add("a11_calls", lambda: (len(rows(A11, source="manifest.csv", version="who_ghe")),
                          f"{A11}: source=manifest.csv, version=who_ghe; number of rows"), n0)  # fmt: skip
add("a11_replaced", lambda: (len(rows(A11, source="manifest.csv")), f"{A11}: source=manifest.csv; number of rows"), n0)
add("a11_max_call_change", lambda: largest_change(YY, "yll", group="all_other"), lambda v: pct(v, 2))


def undiscussed_measures() -> set[str]:
    """The HFA-MDB measures of sdr_ratios.csv whose ratios the text does not report (it reports four)."""
    return {r["measure"] for r in table(S)} - {"HFAMDB_113", "HFAMDB_275", "HFAMDB_377", "HFAMDB_782"}


# --- tables of the text ----------------------------------------------------------------------------------------
def markdown(header: list[str], body: list[list[str]]) -> str:
    lines = [header, ["---"] * len(header), *body]
    return "\n".join("| " + " | ".join(line) + " |" for line in lines)


def fmt(value: str, how: Callable[[float], str]) -> str:
    return style(how(float(value)))


def table_results(paper: bool = False) -> tuple[str, str]:
    """The table at the top: one column per country.

    With paper=True it is Table 3 of the manuscript, with shorter row labels (its caption gives the years of GBD's
    row). The caveats are the same in both: the manuscript worded them after its reviews of 2026-12-21, and the
    write-up and the Russian summary follow that wording since amendment 12.
    """
    early = cell(Q, "years", iso3="KAZ", window="early", sex="ALL")
    # GBD 2023 ends in 2023, so the GBD row covers fewer years than the latest window of some countries.
    short = [c for c in C if cell(G, "years", iso3=c, window="latest", group="all_causes")
             != cell(Q, "years", iso3=c, window="latest", sex="ALL")]  # fmt: skip
    (gbd_years,) = {cell(G, "years", iso3=c, window="latest", group="all_causes") for c in short}
    assert gbd_years.endswith("2023") and short == ["KAZ", "UZB"]
    gbd_en = (f"Registered YLL as a share of GBD's estimate, latest window ({gbd_years} for Kazakhstan and Uzbekistan, "
              "the last year in GBD 2023)")  # fmt: skip
    gbd_ru = ("Потерянные годы по зарегистрированным смертям как доля оценки GBD, последний период (для Казахстана и "
              f"Узбекистана {gbd_years} годы: 2023 год последний в GBD 2023)")  # fmt: skip
    labels = {
        "en": ["Latest window", "Registered deaths as a share of the UN's estimate, latest window",
               gbd_en,
               f"Largest cause group by YLL in {early}, circulatory disease as one group",
               "Largest cause group by YLL in the latest window, circulatory disease as one group",
               f"Age-standardised YLL rate, latest window as a share of {early}",
               f"All-cause death rate relative to the WHO European Region, {early}",
               "The same in the last years before 2020", "Main caveat"],
        "ru": ["Последний период", "Зарегистрированные смерти как доля оценки ООН, последний период",
               gbd_ru,
               f"Крупнейшая группа причин по потерянным годам в {early} годах (болезни кровообращения одной группой)",
               "Крупнейшая группа причин в последнем периоде (болезни кровообращения одной группой)",
               f"Стандартизованный показатель потерянных лет: последний период как доля уровня {early} годов",
               f"Смертность от всех причин относительно Европейского региона ВОЗ, {early} годы",
               "То же в последние годы до 2020 года", "Главная оговорка"],
    }[LANG]  # fmt: skip
    kgz_gbd = fmt(cell(BM, "gbd_all_cause_ratio", iso3="KGZ", window="latest"), r2)
    caveats = {
        "en": [("two shifts in the shares of the cause groups, read here as changes in coding; many deaths coded G93 "
                "or R00-R99"),
               ("registered deaths below 0.80 of the UN's estimate and falling against it; the GBD benchmark is "
                f"{kgz_gbd}"),
               "registration below the rule in both windows; years without data",
               "no data after the latest window; many ill-defined causes",
               ("no death under the COVID-19 codes and many under B34.2; many deaths under other circulatory codes; the "
                "two benchmarks disagree")],
        "ru": [("два сдвига в долях групп причин, которые здесь толкуются как изменения в кодировании; много смертей "
                "с кодами G93 и R00-R99"),
               ("зарегистрированных смертей меньше 0,80 от оценки ООН, и эта доля снижается; ориентир GBD равен "
                f"{kgz_gbd}"),
               "полнота ниже порога в обоих периодах; есть годы без данных",
               "нет данных после последнего периода; много неточно обозначенных причин (R00-R99)",
               ("нет смертей с кодами COVID-19 и много смертей с кодом B34.2; много смертей с другими кодами болезней "
                "системы кровообращения; два ориентира расходятся")],
    }[LANG]  # fmt: skip
    not_compared = {"en": "not compared", "ru": "не сравнивается"}[LANG]

    def leader(c: str, window: str) -> str:
        first = cell(YC, "group", iso3=c, window=window, sex="ALL", rank="1")
        return f"{group_label(first)}, {fmt(cell(YC, 'share_of_yll', iso3=c, window=window, sex='ALL', rank='1'), pct)}"

    def change(c: str) -> str:
        usable = cell(W, "rate_change_usable", iso3=c, sex="ALL", group="all_causes") == "True"
        return fmt(cell(W, "rate_ratio", iso3=c, sex="ALL", group="all_causes"), r2) if usable else not_compared

    def before_2020(c: str) -> str:
        period = "pre_pandemic" if rows(SP, iso3=c, period="pre_pandemic") else "latest"
        years = cell(SP, "years_used", iso3=c, period=period).split()
        return f"{fmt(cell(SP, 'ratio_to_who_euro', iso3=c, period=period), r2)} ({years[0]}-{years[-1]})"

    body = [
        [cell(Q, "years", iso3=c, window="latest", sex="ALL") for c in C],
        [fmt(cell(Q, "completeness", iso3=c, window="latest", sex="ALL"), r2) for c in C],
        [fmt(cell(G, "ratio", iso3=c, window="latest", group="all_causes"), r2) for c in C],
        [leader(c, "early") for c in C],
        [leader(c, "latest") for c in C],
        [change(c) for c in C],
        [fmt(cell(SP, "ratio_to_who_euro", iso3=c, period="early"), r2) for c in C],
        [before_2020(c) for c in C],
        caveats,
    ]
    if paper:
        labels = ["Latest window", "Registered deaths / UN estimate, latest window",
                  "Registered YLL / GBD YLL, latest window", f"Largest group by YLL, {early}",
                  "Largest group by YLL, latest window", f"Age-standardised YLL rate, latest window / {early}",
                  f"All-cause death rate / WHO European Region, {early}", "The same, last years before 2020",
                  "Main caveat"]  # fmt: skip
    out = markdown(["", *COUNTRY[LANG].values()], [[label, *line] for label, line in zip(labels, body, strict=True)])
    used = f"{Q}, {G} (all_causes), {YC} (rank 1), {W} (all_causes), {SP}; sex=ALL"
    return f"{out}\n\n{IHME_LINE}", used


def table_benchmarks() -> tuple[str, str]:
    header = ["Country", "Window", "Years compared", "Registered deaths / UN estimate",
              "Registered YLL / GBD YLL", "Same side of 0.80"]  # fmt: skip
    body = [
        [COUNTRY[LANG][r["iso3"]], r["window"], r["years"], fmt(r["completeness"], r2),
         fmt(r["gbd_all_cause_ratio"], r2), "yes" if r["benchmarks_agree"] == "True" else "no"]
        for r in table(BM)
    ]  # fmt: skip
    return markdown(header, body), f"{BM}: every row; columns completeness, gbd_all_cause_ratio, benchmarks_agree"


def table_covid_codes() -> tuple[str, str]:
    shown = ("KAZ", "KGZ", "UZB")
    header = ["Year"]
    for c in shown:
        header += [f"{COUNTRY[LANG][c]}: U07.1 and U07.2", f"{COUNTRY[LANG][c]}: B34.2"]
    body = []
    for year in sorted({r["year"] for r in table(CV)}):
        line = [year]
        for c in shown:
            found = rows(CV, iso3=c, year=year)
            if not found:
                line += ["no data", "no data"]
                continue
            r = found[0]
            bound = fmt(r["coronavirus_code_at_most"], n0)
            code = bound if r["coronavirus_code_deaths"] or bound == "0" else f"at most {bound}"
            line += [fmt(r["covid_group"], n0), code + (" (B34)" if r["coronavirus_code"] == "B34" else "")]
        body.append(line)
    return markdown(header, body), f"{CV}: columns covid_group, coronavirus_code_deaths, coronavirus_code_at_most"


def table_sdr_periods() -> tuple[str, str]:
    periods = [("early", "1991-1995"), ("pre_pandemic", "2015-2019"), ("pandemic", "2020-2021"),
               ("after_pandemic", "2022"), ("latest", "Latest window of the plan")]  # fmt: skip
    body = []
    for c in C:
        line = [COUNTRY[LANG][c]]
        for period, label in periods:
            found = rows(SP, iso3=c, period=period)
            if not found:
                line.append("no data")
                continue
            r = found[0]
            years = r["years_used"].split()
            span = years[0] if len(years) == 1 else f"{years[0]}-{years[-1]}"
            note = "" if span == label else f", {span}"
            line.append(f"{fmt(r['ratio_to_who_euro'], r2)} ({fmt(r['completeness'], r2)}){note}")
        body.append(line)
    return markdown(["Country", *(label for _, label in periods)], body), (
        f"{SP}: every row; columns ratio_to_who_euro, completeness, years_used")  # fmt: skip


def table_by_sex() -> tuple[str, str]:
    header = ["Country", "Window", "Completeness, men", "Completeness, women", "YLL rate, men", "YLL rate, women",
              "Men to women", "Largest group, men", "Largest group, women"]  # fmt: skip
    body = []
    for c in C:
        for window in ("early", "latest"):
            m, f = (rows(SX, iso3=c, window=window, sex=s)[0] for s in ("MALE", "FEMALE"))
            body.append([COUNTRY[LANG][c], m["years"], fmt(m["completeness"], r3), fmt(f["completeness"], r3),
                         fmt(m["standardised_rate"], n0), fmt(f["standardised_rate"], n0),
                         fmt(m["men_to_women_rate_ratio"], r2),
                         f"{group_label(m['leading_group'])}, {fmt(m['leading_share'], pct)}",
                         f"{group_label(f['leading_group'])}, {fmt(f['leading_share'], pct)}"])  # fmt: skip
    return markdown(header, body), f"{SX}: every row"


def table_list1_top() -> tuple[str, str]:
    L1 = "list1_ranking.csv"
    body = []
    for c in C:
        line = [f"{COUNTRY[LANG][c]}, {cell(Q, 'years', iso3=c, window='latest', sex='ALL')}"]
        for rank in "1234":
            r = rows(L1, iso3=c, sex="ALL", rank=rank)[0]
            line.append(f"{LIST1[r['code']]} ({r['icd10']}), {fmt(r['share_of_deaths'], pct)}")
        body.append(line)
    return markdown(["Country and window", "First", "Second", "Third", "Fourth"], body), (
        f"{L1}: sex=ALL, ranks 1 to 4; columns code, icd10, share_of_deaths")  # fmt: skip


def table_kazakhstan_by_age() -> tuple[str, str]:
    """Kazakhstan's deaths below and from age 75 in the years around its two steps."""
    names = {"circulatory": "Circulatory disease", "ill_defined": "Ill-defined causes",
             "respiratory": "Respiratory diseases", "digestive": "Digestive diseases",
             "endocrine": "Diabetes and other endocrine diseases", "all_other": "Residual group",
             "all_causes": "All causes"}  # fmt: skip
    years = sorted({r["year"] for r in table(KA)})
    header = ["Cause group", *(f"Under 75, {y}" for y in years), *(f"75 and over, {y}" for y in years)]
    body = [
        [name, *(fmt(cell(KA, band, iso3="KAZ", year=y, group=group), n0)
                 for band in ("under_75", "age_75_and_over") for y in years)]
        for group, name in names.items()
    ]  # fmt: skip
    return markdown(header, body), f"{KA}: every row; columns under_75, age_75_and_over"


VERSIONS = [("latest", "standardised_rate"), ("latest", "adjusted_rate"), ("same_years", "standardised_rate"),
            ("same_years", "adjusted_rate")]  # fmt: skip


def table_between_versions() -> tuple[str, str]:
    """The all-cause age-standardised YLL rate in the four versions of the between-country comparison."""
    countries = [c for c in C if rows(BS, variant="same_years", iso3=c, group="all_causes")]
    body = []
    for variant, column in VERSIONS:
        years = {cell(BS, "years", variant=variant, iso3=c, group="all_causes") for c in countries}
        label = "Latest windows" if variant == "latest" else f"Same years, {min(years)}"
        line = [f"{label}, {'as registered' if column == 'standardised_rate' else 'divided by completeness'}"]
        for c in countries:
            r = rows(BS, variant=variant, iso3=c, group="all_causes")[0]
            mark = "\\*" if corrected(BS, column, n0, version=variant, iso3=c, group="all_causes") else ""
            line.append(fmt(r[column], n0) + mark if r["included"] == "True" else "below the rule")
        body.append(line)
    return markdown(["Version", *(COUNTRY[LANG][c] for c in countries)], body), (
        f"{BS}: group=all_causes; columns standardised_rate, adjusted_rate, included; an asterisk where "
        f"{A11} shows a printed value that amendment 11 changed")  # fmt: skip


def table_annual_all_cause() -> tuple[str, str]:
    """Supplementary table of the manuscript: the all-cause age-standardised YLL rate of every year with data."""
    years = sorted({r["year"] for r in table(YY)})
    body = []
    for year in years:
        line = [year]
        for c in C:
            found = rows(YY, iso3=c, year=year, sex="ALL", group="all_causes")
            mark = "\\*" if corrected(YY, "standardised_rate", n0, iso3=c, period=year, sex="ALL",
                                        group="all_causes") else ""  # fmt: skip
            line.append(fmt(found[0]["standardised_rate"], n0) + mark if found else "no data")
        body.append(line)
    return markdown(["Year", *COUNTRY[LANG].values()], body), (
        f"{YY}: sex=ALL, group=all_causes, every year; column standardised_rate; an asterisk where {A11} "
        f"shows a printed value that amendment 11 changed")  # fmt: skip


def table_groups(iso3: str) -> tuple[str, str]:
    """Supplementary table of the manuscript: each cause group of one country in both windows, both sexes."""
    from cayll.groups import GROUP_ORDER, LABELS

    header = ["Cause group", "Rate, early", "Share, early", "Rank, early", "YLL per death, early", "Rate, latest",
              "Share, latest", "Rank, latest", "YLL per death, latest", "Latest / early", "Note"]  # fmt: skip
    # Where no change of the country is usable (both sexes), the caption says so and no row repeats it.
    all_unusable = all(r["rate_change_usable"] != "True" for r in rows(W, iso3=iso3, sex="ALL"))
    body = []
    for group in [*GROUP_ORDER, "all_causes"]:
        r = rows(W, iso3=iso3, sex="ALL", group=group)[0]
        ypd = [cell(Y, "yll_per_death", iso3=iso3, window=w, sex="ALL", group=group) for w in ("early", "latest")]
        notes = []
        if r["rate_change_usable"] != "True" and not all_unusable:
            notes.append("not used")
        if r["unreliable_coding_change"] == "True":
            notes.append("coding")
        ratio = "" if r["rate_ratio"] == "" else fmt(r["rate_ratio"], r2)
        body.append([LABELS.get(group, "All causes"),
                     fmt(r["early_rate"], n0), "" if group == "all_causes" else fmt(r["early_share"], pct),
                     r["early_rank"], "" if ypd[0] == "" else fmt(ypd[0], n1),
                     fmt(r["latest_rate"], n0), "" if group == "all_causes" else fmt(r["latest_share"], pct),
                     r["latest_rank"], "" if ypd[1] == "" else fmt(ypd[1], n1), ratio, "; ".join(notes)])  # fmt: skip
    if not any(line[-1] for line in body):  # no note in any row: the column goes
        header, body = header[:-1], [line[:-1] for line in body]
    return markdown(header, body), (
        f"{W}: iso3={iso3}, sex=ALL, every group; columns early_rate, early_share, early_rank, latest_rate, "
        f"latest_share, latest_rank, rate_ratio, rate_change_usable, unreliable_coding_change; and {Y}: column "
        "yll_per_death")  # fmt: skip


TABLES = {
    "table_results_paper": lambda: table_results(paper=True),
    "table_annual_all_cause": table_annual_all_cause,
    **{f"table_groups_{c.lower()}": (lambda c=c: table_groups(c)) for c in C},
    "table_between_versions": table_between_versions,
    "table_kazakhstan_by_age": table_kazakhstan_by_age,
    "table_results": table_results,
    "table_benchmarks": table_benchmarks,
    "table_covid_codes": table_covid_codes,
    "table_sdr_periods": table_sdr_periods,
    "table_by_sex": table_by_sex,
    "table_list1_top": table_list1_top,
}

# --- claims that count or rank ---------------------------------------------------------------------------------
CLAIMS: list[tuple[str, str, Callable[[], bool], str]] = []


def claim(en: str, ru: str, test: Callable[[], bool], where: str) -> None:
    """A statement of the text (its exact phrase in each template, "" where a document does not make it)."""
    CLAIMS.append((en, ru, test, where))


def first(c: str, window: str, name: str = YC, sex: str = "ALL", rank: str = "1") -> str:
    """The group at a rank: YC ranks with circulatory disease as one group, Y ranks the groups one by one."""
    return cell(name, "group", iso3=c, window=window, sex=sex, rank=rank)


def value(name: str, column: str, **where: str) -> float:
    return float(cell(name, column, **where))


def versions(group: str, among: tuple[str, ...] = tuple(C)) -> list[tuple[str, ...]]:
    """The countries by falling rate in each of the four versions of the between-country comparison.

    A version holds every country of ``among`` that meets the completeness rule on its years: the latest windows or
    the same years, each with the rate as registered and with the rate divided by completeness.
    """
    found = []
    for variant, column in VERSIONS:
        rate = {r["iso3"]: float(r[column]) for r in rows(BS, variant=variant, group=group, included="True")
                if r["iso3"] in among}  # fmt: skip
        found.append(tuple(sorted(rate, key=lambda c: -rate[c])))
    return found


THREE = ("KAZ", "TKM", "UZB")  # the countries whose latest window meets the completeness rule


def period_years(c: str, period: str) -> list[str]:
    found = rows(SP, iso3=c, period=period)
    return found[0]["years_used"].split() if found else []


def grew(c: str, column: str, period: str = "pre_pandemic") -> float:
    """How many times a column of the regional comparison grew between 1991-1995 and a later period."""
    return value(SP, column, iso3=c, period=period) / value(SP, column, iso3=c, period="early")


def list1_rank(c: str, code: str) -> str:
    return cell("list1_ranking.csv", "rank", iso3=c, sex="ALL", code=code)


EARLY_LEADERS = {"KAZ": "circulatory", "KGZ": "circulatory", "TJK": "respiratory", "TKM": "respiratory",
                 "UZB": "respiratory"}  # fmt: skip
claim("Circulatory disease takes the largest share of YLL in all five latest windows",
      "именно они отнимают больше всего лет жизни во всех пяти странах",
      lambda: all(first(c, "latest") == "circulatory" for c in C), f"{YC}: rank 1, latest, sex=ALL")  # fmt: skip
claim("In the latest windows circulatory disease comes first in every country", "",
      lambda: all(first(c, "latest") == "circulatory" for c in C), f"{YC}: rank 1, latest, sex=ALL")  # fmt: skip
claim("respiratory diseases led in Tajikistan, Turkmenistan and Uzbekistan, and circulatory disease led in "
      "Kazakhstan and Kyrgyzstan",
      "в Таджикистане, Туркменистане и Узбекистане на первом месте были болезни органов дыхания, а в Казахстане и "
      "Кыргызстане болезни системы кровообращения",
      lambda: {c: first(c, "early") for c in C} == EARLY_LEADERS, f"{YC}: rank 1, early, sex=ALL")  # fmt: skip
claim("just ahead of respiratory diseases", "", lambda: first("KGZ", "early", rank="2") == "respiratory",
      f"{YC}: KGZ, early, rank 2")  # fmt: skip
claim("The group in second place differs: the residual group in Kazakhstan", "",
      lambda: {c: first(c, "latest", rank="2") for c in C} == {
          "KAZ": "all_other", "KGZ": "perinatal", "TJK": "perinatal", "TKM": "ill_defined", "UZB": "respiratory"},
      f"{YC}: rank 2, latest, sex=ALL")  # fmt: skip
claim("respiratory diseases are the largest single group in four of the five countries, and ischaemic heart disease "
      "is the largest in Kazakhstan", "",
      lambda: {c: first(c, "early", Y) for c in C} == {"KAZ": "ihd", **dict.fromkeys(C[1:], "respiratory")},
      f"{Y}: rank 1, early, sex=ALL")  # fmt: skip
claim("the first place goes to ischaemic heart disease in Kyrgyzstan", "",
      lambda: {c: first(c, "latest", Y) for c in C} == {
          "KAZ": "all_other", "KGZ": "ihd", "TJK": "other_circulatory", "TKM": "ill_defined",
          "UZB": "other_circulatory"}
      and first("UZB", "latest", Y, rank="2") == "ihd" and first("TKM", "latest", Y, rank="2") == "ihd",
      f"{Y}: ranks 1 and 2, latest, sex=ALL")  # fmt: skip
claim("fell in the three countries whose registration meets the completeness rule in both windows",
      "снизился в трёх странах, где регистрация смертей достаточно полная в обоих периодах",
      lambda: {c for c in C if cell(W, "rate_change_usable", iso3=c, sex="ALL", group="all_causes") == "True"}
      == {"KAZ", "TKM", "UZB"}
      and all(value(W, "rate_ratio", iso3=c, sex="ALL", group="all_causes") < 1 for c in ("KAZ", "TKM", "UZB")),
      f"{W}: all_causes, sex=ALL; columns rate_change_usable, rate_ratio")  # fmt: skip
claim("Kyrgyzstan and Tajikistan fall below the 0.80 threshold", "",
      lambda: {c for c in C if value(Q, "completeness", iso3=c, window="latest", sex="ALL") < 0.80} == {"KGZ", "TJK"},
      f"{Q}: latest, sex=ALL; column completeness")  # fmt: skip
claim("Three latest windows meet the completeness rule", "",
      lambda: len(rows(B, sex="ALL", group="all_causes", included="True")) == 3, f"{B}: all_causes; column included")  # fmt: skip
claim("below the rule for women", "", lambda: value(Q, "completeness", iso3="TKM", window="latest", sex="FEMALE")
      < 0.80 <= value(Q, "completeness", iso3="TKM", window="latest", sex="MALE"), f"{Q}: TKM, latest, by sex")  # fmt: skip
claim("and no window reached that share", "", lambda: all(float(r["ill_defined_share"]) < 0.20 for r in table(Q)),
      f"{Q}: column ill_defined_share")  # fmt: skip
claim("Kazakhstan's latest window sits just below the 10% caveat line", "",
      lambda: 0.09 < value(Q, "ill_defined_share", iso3="KAZ", window="latest", sex="ALL") < 0.10,
      f"{Q}: KAZ, latest")  # fmt: skip
claim("Until 2012 Kazakhstan's data use the condensed list 101, and from 2013 they use detailed ICD-10 codes", "",
      lambda: all((r["icd_list"] == "101") == (int(r["year"]) <= 2012) and r["icd_list"] in ("101", "103", "104")
                  for r in rows(QY, iso3="KAZ", sex="ALL") if int(r["year"]) >= 2004),
      f"{QY}: KAZ; column icd_list")  # fmt: skip
claim("Tajikistan, whose data have three-character codes", "",
      lambda: {r["icd_list"] for r in rows(CV, iso3="TJK")} == {"103"}, f"{CV}: TJK; column icd_list")  # fmt: skip
claim("its yearly share peaked at", "",
      lambda: max(rows(DS, iso3="KAZ", group="ill_defined"), key=lambda r: float(r["share_of_deaths"]))["year"]
      == "2012" and value(DS, "share_of_deaths", iso3="KAZ", year="2012", group="ill_defined") > 0.20,
      f"{DS}: KAZ, ill_defined, every year")  # fmt: skip
claim("is most of the", "",
      lambda: (value(DS, "share_of_deaths", iso3="KAZ", year="2008", group="circulatory")
               - value(DS, "share_of_deaths", iso3="KAZ", year="2012", group="circulatory"))
      > 0.5 * (value(DS, "share_of_deaths", iso3="KAZ", year="2004", group="circulatory")
               - value(DS, "share_of_deaths", iso3="KAZ", year="2024", group="circulatory")),
      f"{DS}: KAZ, circulatory, 2004, 2008, 2012 and 2024")  # fmt: skip


def ka(band: str, group: str, year: int) -> float:
    return value(KA, band, iso3="KAZ", year=str(year), group=group)


def yearly_share(group: str, year: int) -> float:
    """Kazakhstan's share of registered deaths in a group and year, from the counts."""
    return (value(DS, "deaths", iso3="KAZ", year=str(year), group=group)
            / value(DS, "deaths", iso3="KAZ", year=str(year), group="all_causes"))  # fmt: skip


def old_age_part(group: str) -> float:
    """The share of a group's change in deaths between 2008 and 2012 that lies at ages 75 and over."""
    return ((ka("age_75_and_over", group, 2012) - ka("age_75_and_over", group, 2008))
            / (ka("deaths", group, 2012) - ka("deaths", group, 2008)))  # fmt: skip


claim("The rise in ill-defined causes is at ages 75 and over",
      "Рост числа смертей с неточно обозначенными причинами приходится на возраст 75 лет и старше",
      lambda: old_age_part("ill_defined") > 0.95,
      f"{KA}: ill_defined, 2008 and 2012; ages 75 and over hold more than 95% of the rise")  # fmt: skip
claim("Nearly all of the rise in ill-defined causes and about two thirds of the circulatory fall are at ages 75 and "
      "over", "",
      lambda: old_age_part("ill_defined") > 0.95 and 0.6 < old_age_part("circulatory") < 0.7,
      f"{KA}: 2008 and 2012; ages 75 and over hold more than 95% of the rise in ill_defined and between 60% and 70% "
      "of the fall in circulatory")  # fmt: skip
claim("deaths from all causes at these ages changed little", "",
      lambda: all(abs(ka("age_75_and_over", "all_causes", y) / ka("age_75_and_over", "all_causes", 2008) - 1) < 0.05
                  for y in (2012, 2013)), f"{KA}: all_causes, age_75_and_over; 2012 and 2013 within 5% of 2008")  # fmt: skip
claim("and this hides two opposite steps by age", "",
      lambda: ka("age_75_and_over", "circulatory", 2013) > ka("age_75_and_over", "circulatory", 2012)
      and ka("under_75", "circulatory", 2013) < ka("under_75", "circulatory", 2012),
      f"{KA}: circulatory, 2012 and 2013; columns under_75, age_75_and_over")  # fmt: skip
claim("circulatory deaths below age 75 fell in both steps", "",
      lambda: ka("under_75", "circulatory", 2008) > ka("under_75", "circulatory", 2012)
      > ka("under_75", "circulatory", 2013)
      and all(abs(ka("under_75", "ill_defined", b) - ka("under_75", "ill_defined", a))
              < 0.1 * (ka("under_75", "circulatory", a) - ka("under_75", "circulatory", b))
              for a, b in ((2008, 2012), (2012, 2013))),
      f"{KA}: under_75; circulatory falls from 2008 to 2012 and from 2012 to 2013, and ill_defined changes by less "
      "than a tenth of each fall")  # fmt: skip
claim("the rise in digestive diseases coincides with the step of 2013", "",
      lambda: max(range(2005, 2025), key=lambda y: yearly_share("digestive", y) - yearly_share("digestive", y - 1))
      == 2013, f"{DS}: KAZ, digestive; the largest rise of the share from one year to the next, 2004 to 2024")  # fmt: skip
claim("goes on rising in every year to 2019", "",
      lambda: all(yearly_share("diabetes", y) > yearly_share("diabetes", y - 1) for y in range(2013, 2020)),
      f"{DS}: KAZ, diabetes; the share rises in every year from 2013 to 2019")  # fmt: skip
claim("with the steepest change of both from 2010 to 2011", "",
      lambda: all(max(range(2009, 2013), key=lambda y: sign * (yearly_share(g, y) - yearly_share(g, y - 1)))
                  == 2011 for g, sign in (("ill_defined", 1), ("circulatory", -1))),
      f"{DS}: KAZ, 2008 to 2012; the largest yearly rise of ill_defined and fall of circulatory are both "
      "2010 to 2011")  # fmt: skip
claim("Kazakhstan's changes in eight cause groups are treated as unreliable",
      "Изменения восьми групп причин у Казахстана между периодами в анализе отнесены к ненадёжным",
      lambda: len(rows(W, iso3="KAZ", sex="ALL", unreliable_coding_change="True")) == 8,
      f"{W}: KAZ, sex=ALL; column unreliable_coding_change")  # fmt: skip
claim("none of which shows a rise in nervous system codes of this size", "",
      lambda: max(float(r["nervous_g00_g99_share"]) for r in rows(N, sex="ALL") if r["iso3"] != "KAZ")
      < 0.5 * value(N, "nervous_g00_g99_share", iso3="KAZ", year="2024", sex="ALL"),
      f"{N}: sex=ALL; column nervous_g00_g99_share")  # fmt: skip
claim("Uzbekistan has no death under the COVID-19 codes and many deaths under B34.2",
      "нет ни одной смерти с кодами COVID-19",
      lambda: all(r["covid_group"] == "0" for r in rows(CV, iso3="UZB"))
      and value(CV, "coronavirus_code_deaths", iso3="UZB", year="2020")
      > 100 * value(CV, "coronavirus_code_at_most", iso3="UZB", year="2019"),
      f"{CV}: UZB; column covid_group, and coronavirus_code_deaths in 2020 more than 100 times "
      "coronavirus_code_at_most in 2019")  # fmt: skip
claim("It has no death under U07.1 or U07.2 in", "нет ни одной смерти с кодами U07.1 и U07.2 за",
      lambda: all(r["covid_group"] == "0" for r in rows(CV, iso3="UZB")), f"{CV}: UZB; column covid_group")  # fmt: skip
claim("Uzbekistan has no death under the COVID-19 codes in any year", "",
      lambda: all(r["covid_group"] == "0" for r in rows(CV, iso3="UZB")), f"{CV}: UZB; column covid_group")  # fmt: skip
claim("additional deaths registered in 2020 compared with 2019", "",
      lambda: 0 < value(CV, "coronavirus_code_deaths", iso3="UZB", year="2020")
      < value(CV, "all_causes", iso3="UZB", year="2020") - value(CV, "all_causes", iso3="UZB", year="2019"),
      f"{CV}: UZB, 2019 and 2020; columns all_causes, coronavirus_code_deaths")  # fmt: skip
claim("Kyrgyzstan registered all of its COVID-19 deaths under U07.2", "",
      lambda: all(r["u071"] == "0" and r["u072"] == r["covid_group"] for r in rows(CV, iso3="KGZ")),
      f"{CV}: KGZ; columns u071, u072, covid_group")  # fmt: skip
claim("has no death under U07 and none under B34 in", "",
      lambda: all(r["covid_group"] == "0" and r["coronavirus_code_at_most"] == "0" for r in rows(CV, iso3="TJK")),
      f"{CV}: TJK; columns covid_group, coronavirus_code_at_most")  # fmt: skip
claim("Tajikistan and Uzbekistan registered no death under the COVID-19 codes", "",
      lambda: all(value(G, "yll_registered", iso3=c, window="latest", group="covid") == 0 for c in ("TJK", "UZB")),
      f"{G}: TJK and UZB, latest, covid")  # fmt: skip
claim("All five countries had higher all-cause death rates than the WHO European Region in every period examined",
      "смертность от всех причин во всех пяти странах выше, чем в Европейском регионе ВОЗ, в каждом из "
      "рассмотренных периодов",
      lambda: all(float(r["ratio_to_who_euro"]) > 1 for r in table(SP)), f"{SP}: column ratio_to_who_euro")  # fmt: skip
claim("Every ratio in the table is above 1", "", lambda: all(float(r["ratio_to_who_euro"]) > 1 for r in table(SP)),
      f"{SP}: column ratio_to_who_euro")  # fmt: skip
claim("The ratio to the regional rate was higher in the last five years before the pandemic than in",
      "В последние пять лет перед пандемией отношение к региональному уровню было выше, чем в",
      lambda: {c for c in C if len(period_years(c, "pre_pandemic")) == 5 and grew(c, "ratio_to_who_euro") > 1}
      == {"KAZ", "KGZ", "UZB"},
      f"{SP}: the countries with five years in pre_pandemic; column ratio_to_who_euro, periods early and pre_pandemic")  # fmt: skip


def gbd_bench(c: str, window: str) -> float:
    return value(BM, "gbd_all_cause_ratio", iso3=c, window=window)


def gap_widened(c: str) -> bool:
    """Whether the gap to the Region widened by the UN-based benchmark without the GBD benchmark rising by more.

    The ratio to the Region rose while completeness against the UN's estimate fell (periods early and pre_pandemic),
    and the GBD benchmark (windows early and latest) did not rise by a larger factor than the ratio.
    """
    ratio = grew(c, "ratio_to_who_euro")
    return ratio > 1 > grew(c, "completeness") and gbd_bench(c, "latest") / gbd_bench(c, "early") <= ratio


claim("so by the UN-based benchmark the gap to the Region widened", "поэтому по ориентиру ООН разрыв с регионом вырос",
      lambda: grew("UZB", "ratio_to_who_euro") > 1 > grew("UZB", "completeness"),
      f"{SP}: UZB; the ratio to the Region rose and completeness against the UN fell over the same years "
      "(early and pre_pandemic)")  # fmt: skip
claim("years that the ratio does not cover and that include the pandemic", "",
      lambda: gbd_bench("UZB", "latest") < gbd_bench("UZB", "early")
      and int(cell(SP, "period_years", iso3="UZB", period="pre_pandemic")[-4:])
      < int(cell(BM, "years", iso3="UZB", window="latest")[:4]) <= 2020,
      f"{BM} and {SP}: UZB; the GBD benchmark fell (early and latest), and its latest years start after the "
      "last year of the pre-pandemic ratio and no later than 2020")  # fmt: skip
claim("so nothing is concluded about Kyrgyzstan's gap", "поэтому о разрыве Кыргызстана вывода нет",
      lambda: grew("KGZ", "ratio_to_who_euro") > 1 > grew("KGZ", "completeness")
      and gbd_bench("KGZ", "latest") / gbd_bench("KGZ", "early") > grew("KGZ", "ratio_to_who_euro"),
      f"{SP} and {BM}: KGZ; completeness against the UN fell while the GBD benchmark rose by a larger factor than "
      "the ratio to the Region")  # fmt: skip
claim("completeness rose by the same factor", "полнота регистрации выросла во столько же раз",
      lambda: grew("KAZ", "completeness") > 1
      and r2(grew("KAZ", "ratio_to_who_euro")) == r2(grew("KAZ", "completeness"))
      and r2(NUMBERS["kaz_sdr_per_completeness_early"][0]()[0]) == r2(NUMBERS["kaz_sdr_per_completeness_pre"][0]()[0]),
      f"{SP}: KAZ, periods early and pre_pandemic; the two factors and the two ratios per completeness agree to "
      "two decimals")  # fmt: skip
claim("Kazakhstan, Kyrgyzstan and Tajikistan are left out of the statement that the gap widened",
      "Казахстан, Кыргызстан и Таджикистан в утверждение о росте разрыва не входят",
      lambda: {c for c in C if rows(SP, iso3=c, period="pre_pandemic") and grew(c, "ratio_to_who_euro") > 1
               and not gap_widened(c)} == {"KAZ", "KGZ", "TJK"}
      and {c for c in C if rows(SP, iso3=c, period="pre_pandemic") and gap_widened(c)} == {"UZB"},
      f"{SP} and {BM}: the countries whose ratio to the Region rose between early and pre_pandemic, less those whose "
      "completeness against the UN fell while the GBD benchmark rose by no larger factor than the ratio "
      "(only UZB)")  # fmt: skip
claim("Turkmenistan's series ends in 2013", "Ряд Туркменистана заканчивается 2013 годом",
      lambda: cell(SP, "years_used", iso3="TKM", period="latest").endswith("2013")
      and not rows(SP, iso3="TKM", period="pre_pandemic"), f"{SP}: TKM")  # fmt: skip
claim("its two years also fall short of the three-year rule", "",
      lambda: len(cell(SP, "years_used", iso3="TJK", period="latest").split()) == 2, f"{SP}: TJK, latest")  # fmt: skip
claim("agree on the total for three countries", "",
      lambda: all(abs(value(G, "ratio", iso3=c, window="latest", group="all_causes") - 1) < 0.05
                  for c in ("KAZ", "KGZ", "TKM"))
      and all(value(G, "ratio", iso3=c, window="latest", group="all_causes") < 0.80 for c in ("TJK", "UZB")),
      f"{G}: all_causes, latest; column ratio (within 0.05 of 1 for three countries, below 0.80 for two)")  # fmt: skip
claim("They disagree for Kyrgyzstan's latest window", "",
      lambda: {(r["iso3"], r["window"]) for r in rows(BM, benchmarks_agree="False")}
      == {("KGZ", "latest"), ("UZB", "latest")}, f"{BM}: column benchmarks_agree")  # fmt: skip
claim("Kazakhstan and Turkmenistan pass both benchmarks in both windows", "",
      lambda: all(r["completeness_usable"] == r["gbd_ratio_usable"] == "True"
                  for c in ("KAZ", "TKM") for r in rows(BM, iso3=c)), f"{BM}: KAZ and TKM")  # fmt: skip
claim("Tajikistan fails both in both windows", "",
      lambda: all(r["completeness_usable"] == r["gbd_ratio_usable"] == "False" for r in rows(BM, iso3="TJK")),
      f"{BM}: TJK")  # fmt: skip
claim("Kyrgyzstan's rates would be comparable under the GBD benchmark", "",
      lambda: all(r["gbd_ratio_usable"] == "True" for r in rows(BM, iso3="KGZ")), f"{BM}: KGZ")  # fmt: skip
claim("Uzbekistan's fall holds under the UN-based rule only", "",
      lambda: [(r["completeness_usable"], r["gbd_ratio_usable"]) for r in rows(BM, iso3="UZB")]
      == [("True", "True"), ("True", "False")], f"{BM}: UZB")  # fmt: skip
claim("the order of the countries by all-cause YLL rate changes between the four versions of the comparison",
      "Порядок стран от варианта к варианту меняется",
      lambda: len(set(versions("all_causes", THREE))) > 1, f"{BS}: all_causes, four versions")  # fmt: skip
claim("The four versions give three different orders of Kazakhstan, Turkmenistan and Uzbekistan", "",
      lambda: len(set(versions("all_causes", THREE))) == 3, f"{BS}: all_causes, four versions, KAZ, TKM and UZB")  # fmt: skip
claim("Turkmenistan is first in three of the four", "Туркменистан стоит первым в трёх вариантах из четырёх",
      lambda: [order[0] for order in versions("all_causes")] == ["TKM", "TKM", "KAZ", "TKM"],
      f"{BS}: all_causes, four versions, every country that meets the rule")  # fmt: skip
claim("the two reversals among Kazakhstan, Turkmenistan and Uzbekistan",
      "две перестановки среди этих трёх стран",
      lambda: versions("all_causes", THREE) == [("TKM", "KAZ", "UZB"), ("TKM", "UZB", "KAZ"), ("KAZ", "TKM", "UZB"),
                                                ("TKM", "KAZ", "UZB")],
      f"{BS}: all_causes, four versions, KAZ, TKM and UZB: one pair changes places in the second version and one "
      "in the third")  # fmt: skip
claim("Kyrgyzstan also meets the completeness rule on these years", "",
      lambda: {c for c in C if rows(BS, variant="same_years", iso3=c, group="all_causes", included="True")}
      == {"KAZ", "KGZ", "TKM", "UZB"} and not rows(BS, variant="same_years", iso3="TJK"),
      f"{BS}: same_years, all_causes; column included")  # fmt: skip
claim("is third of the four as registered and second after the division",
      "стоит третьим из четырёх стран, а после деления на полноту вторым",
      lambda: (cell(BS, "rank", variant="same_years", iso3="KGZ", group="all_causes"),
               cell(BS, "adjusted_rank", variant="same_years", iso3="KGZ", group="all_causes")) == ("3", "2"),
      f"{BS}: same_years, all_causes, KGZ; columns rank, adjusted_rank")  # fmt: skip
claim("Among Kazakhstan, Turkmenistan and Uzbekistan, Kazakhstan has the highest rate for transport injuries in "
      "all four versions", "",
      lambda: {order[0] for order in versions("transport", THREE)} == {"KAZ"},
      f"{BS}: transport, four versions, KAZ, TKM and UZB")  # fmt: skip
claim("Kyrgyzstan's transport rate is slightly above Kazakhstan's as registered", "",
      lambda: [order[:2] for order in versions("transport")[2:]] == [("KGZ", "KAZ")] * 2
      and value(BS, "standardised_rate", variant="same_years", iso3="KGZ", group="transport")
      < 1.02 * value(BS, "standardised_rate", variant="same_years", iso3="KAZ", group="transport"),
      f"{BS}: transport, same_years, both columns (as registered within 2% of Kazakhstan's)")  # fmt: skip
claim("Kazakhstan has the highest rate for suicide in every version", "",
      lambda: {order[0] for order in versions("suicide")} == {"KAZ"},
      f"{BS}: suicide, four versions, every country that meets the rule")  # fmt: skip
claim("Kazakhstan has the lowest rate of ischaemic heart disease in every version", "",
      lambda: {order[-1] for order in versions("ihd")} == {"KAZ"},
      f"{BS}: ihd, four versions, every country that meets the rule")  # fmt: skip
claim("Uzbekistan has the highest rate of other circulatory diseases in every version", "",
      lambda: {order[0] for order in versions("other_circulatory")} == {"UZB"},
      f"{BS}: other_circulatory, four versions, every country that meets the rule")  # fmt: skip
claim("Every early window uses ICD-9 and every latest window ICD-10", "",
      lambda: all(r["icd_lists"].startswith("09" if r["window"] == "early" else "10") for r in table(Q)),
      f"{Q}: column icd_lists")  # fmt: skip
claim("In Kazakhstan the first category is the remainder of the nervous system chapter, which holds G93, followed "
      "by ill-defined causes", "", lambda: (list1_rank("KAZ", "1061"), list1_rank("KAZ", "1094")) == ("1", "2"),
      "list1_ranking.csv: KAZ, sex=ALL")  # fmt: skip
claim("Ischaemic heart diseases come first in the other four countries", "",
      lambda: all(list1_rank(c, "1067") == "1" for c in C[1:]), "list1_ranking.csv: sex=ALL, code 1067")  # fmt: skip
claim("Hypertensive diseases are second in Uzbekistan and fourth in Tajikistan and Turkmenistan, and ill-defined "
      "causes are second in Turkmenistan and third in Tajikistan", "",
      lambda: [list1_rank(c, "1066") for c in ("UZB", "TJK", "TKM")] == ["2", "4", "4"]
      and (list1_rank("TKM", "1094"), list1_rank("TJK", "1094")) == ("2", "3"),
      "list1_ranking.csv: sex=ALL, codes 1066 and 1094")  # fmt: skip
claim("is the largest category of other circulatory deaths in Uzbekistan in every ICD-10 year", "",
      lambda: all(r["largest_listed_category"] == "I11" for r in table(I11)), f"{I11}: column largest_listed_category")  # fmt: skip
claim("its share of the group was highest in 2013 and lowest in 2022", "",
      lambda: max(table(I11), key=lambda r: float(r["i11_share"]))["year"] == "2013"
      and min(table(I11), key=lambda r: float(r["i11_share"]))["year"] == "2022"
      and max(int(r["year"]) for r in table(I11)) == 2024,
      f"{I11}: column i11_share (highest in 2013, lowest in 2022) and column year (last year 2024)")  # fmt: skip
claim("highest in Kazakhstan", "",
      lambda: all(max(rows(SX, window=w, sex="MALE"), key=lambda r: float(r["men_to_women_rate_ratio"]))["iso3"]
                  == "KAZ" for w in ("early", "latest")), f"{SX}: column men_to_women_rate_ratio")  # fmt: skip
claim("Circulatory disease leads for both sexes in every latest window except for women in Kazakhstan", "",
      lambda: {(r["iso3"], r["sex"]) for r in rows(SX, window="latest") if r["leading_group"] != "circulatory"}
      == {("KAZ", "FEMALE")}, f"{SX}: latest; column leading_group")  # fmt: skip
claim("(Tajikistan's latest window)", "",
      lambda: min(table(GS), key=lambda r: float(r["spearman"]))["iso3"] == "TJK"
      and min(table(GS), key=lambda r: float(r["spearman"]))["window"] == "latest", f"{GS}: column spearman")  # fmt: skip
claim("in the early windows of Kazakhstan and Uzbekistan", "",
      lambda: {(r["iso3"], r["window"]) for r in table(GD) if r["iso3"] != "ALL" and r["large_disagreements"]
               == min(x["large_disagreements"] for x in table(GD) if x["iso3"] != "ALL")}
      == {("KAZ", "early"), ("UZB", "early")}, f"{GD}: the windows with the fewest large disagreements")  # fmt: skip
claim("eleven further causes", "",
      lambda: len(undiscussed_measures()) == 11 and len({r["measure"] for r in table(S)}) == 15
      and all(r["ratio_to_carinfonet"] != "" for r in rows(S, measure="HFAMDB_113")),
      f"{S}: 15 measures, of which the text reports four; column ratio_to_carinfonet")  # fmt: skip
claim("its latest rate is", "его последний уровень составит",
      lambda: value(Q, "completeness", iso3="TKM", window="latest", sex="ALL")
      < value(Q, "completeness", iso3="TKM", window="early", sex="ALL")
      and NUMBERS["tkm_adjusted_ratio_all_causes"][0]()[0] < 1,
      f"{Q} and {W}: TKM, all_causes; completeness falls, and the rate divided by completeness still falls")  # fmt: skip
claim("in every country and window", "",
      lambda: all(float(r["ratio"]) > 1.5 for r in rows(G, group="other_circulatory")), f"{G}: other_circulatory")  # fmt: skip
claim("reverses one usable change for both sexes", "",
      lambda: len(rows(D, sensitivity="pre_pandemic", kind="sign of rate change", sex="ALL")) == 1,
      f"{D}: pre_pandemic, sign of rate change, sex=ALL")  # fmt: skip
claim("for Turkmenistan's men", "",
      lambda: [(r["iso3"], r["sex"]) for r in [min(rows(R, sensitivity="ill_defined_spread"),
                                                   key=lambda r: float(r["spearman"]))]] == [("TKM", "MALE")],
      f"{R}: ill_defined_spread; column spearman")  # fmt: skip
claim("turns the fall in cerebrovascular YLL into a rise", "снижение потерянных лет сменяется ростом",
      lambda: value(D, "main", sensitivity="ill_defined_spread", kind="sign of rate change", iso3="TKM", sex="ALL",
                    group="cerebrovascular") < 0
      < value(D, "sensitivity_value", sensitivity="ill_defined_spread", kind="sign of rate change", iso3="TKM",
              sex="ALL", group="cerebrovascular"), f"{D}: ill_defined_spread, TKM, cerebrovascular")  # fmt: skip
claim("across the ten country-windows", "", lambda: len(table(GS)) == 10 and len(table(SX)) == 2 * 10,
      f"{GS} and {SX}: number of rows")  # fmt: skip
claim("and four of them include the COVID-19 pandemic", "Четыре из пяти последних периодов включают пандемию COVID-19",
      lambda: sum(r["years"][-4:] >= "2020" for r in rows(Q, window="latest", sex="ALL")) == 4,
      f"{Q}: latest; column years")  # fmt: skip

claim("with GBD's life table, which does not use the split, they gave the same YLL",
      "с таблицей GBD, где разбивка не нужна, результат не изменился",
      lambda: not [r for r in table(A11) if r["source"].startswith("yll_gbd_")]
      and len(rows(A11, source="manifest.csv", version="gbd")) == len(rows(A11, source="manifest.csv", version="who_ghe")),
      f"{A11}: no row of the yll_gbd_* tables, and as many calls of the manifest with the GBD table as with WHO's")  # fmt: skip
claim("no rank of the main analysis changed", "ни одно место групп причин в основном анализе не сдвинулось",
      lambda: not [r for r in table(A11) if r["source"] in (Y, B) and "rank" in r["column"]],
      f"{A11}: no row of {Y} or {B} in a column of ranks")  # fmt: skip
claim("both corrected by amendment 11", "",
      lambda: all(corrected(BS, column, n0, version="same_years", iso3="KGZ", group="all_causes")
                  for column in ("standardised_rate", "adjusted_rate")),
      f"{A11}: source={BS}, version=same_years, iso3=KGZ, group=all_causes; both printed rates changed")  # fmt: skip

# --- claims of the manuscript ------------------------------------------------------------------------------------
# The manuscript (paper/manuscript.template.md) words its statements in its own way, so it lists its own phrases.
# Each comes with a test of its own, or with the test of a claim above that states the same thing:
#     paper_claim("took the largest share of YLL in all five countries", *as_in_writeup("Circulatory disease ..."))
# scripts/render_writeup.py lists them in paper/claims.csv, and fails if a phrase is no longer in the template or its
# test fails.
PAPER_CLAIMS: list[tuple[str, Callable[[], bool], str]] = []


def paper_claim(phrase: str, test: Callable[[], bool], where: str) -> None:
    """A statement of the manuscript that counts or ranks: its exact phrase, its test and the tables tested."""
    PAPER_CLAIMS.append((phrase, test, where))


def as_in_writeup(en: str) -> tuple[Callable[[], bool], str]:
    """The test and the tables of the claim of the write-up whose English phrase is en."""
    (found,) = [(test, f"{where} (the test of the write-up's claim {en!r})") for e, _, test, where in CLAIMS if e == en]
    return found


def plan_amendments() -> list[str]:
    """The headings of the amendments of ANALYSIS_PLAN.md, in order."""
    return re.findall(r"^### (Amendment \d+ .*)$", (ROOT / "ANALYSIS_PLAN.md").read_text(), flags=re.MULTILINE)


def extremes(name: str, column: str, **where: str) -> tuple[str, str]:
    """The countries with the lowest and the highest value of a column among the rows of a table."""
    found = rows(name, **where)
    low, high = (f(found, key=lambda r: float(r[column]))["iso3"] for f in (min, max))
    return low, high


CIRCULATORY_FIRST = "Circulatory disease takes the largest share of YLL in all five latest windows"
THREE_FELL = "fell in the three countries whose registration meets the completeness rule in both windows"
BELOW_RULE = "Kyrgyzstan and Tajikistan fall below the 0.80 threshold"
BENCHMARKS_DISAGREE = "They disagree for Kyrgyzstan's latest window"
for en in (  # statements that the manuscript words exactly as the write-up does
    THREE_FELL,
    "agree on the total for three countries",
    "Every early window uses ICD-9 and every latest window ICD-10",
    "Kazakhstan's changes in eight cause groups are treated as unreliable",
    "eleven further causes",
    BELOW_RULE,
    "below the rule for women",
    BENCHMARKS_DISAGREE,
    "Kazakhstan and Turkmenistan pass both benchmarks in both windows",
    "Uzbekistan's fall holds under the UN-based rule only",
    "Kyrgyzstan's rates would be comparable under the GBD benchmark",
    "Tajikistan fails both in both windows",
    "Kazakhstan's latest window sits just below the 10% caveat line",
    "its yearly share peaked at",
    "and no window reached that share",
    "is most of the",
    (
        "Nearly all of the rise in ill-defined causes and about two thirds of the circulatory fall are at ages 75 and "
        "over"
    ),
    "deaths from all causes at these ages changed little",
    "Until 2012 Kazakhstan's data use the condensed list 101, and from 2013 they use detailed ICD-10 codes",
    "and this hides two opposite steps by age",
    "circulatory deaths below age 75 fell in both steps",
    "none of which shows a rise in nervous system codes of this size",
    "Uzbekistan has no death under the COVID-19 codes in any year",
    "additional deaths registered in 2020 compared with 2019",
    "Kyrgyzstan registered all of its COVID-19 deaths under U07.2",
    "Tajikistan, whose data have three-character codes",
    "has no death under U07 and none under B34 in",
    "Tajikistan and Uzbekistan registered no death under the COVID-19 codes",
    (
        "respiratory diseases led in Tajikistan, Turkmenistan and Uzbekistan, and circulatory disease led in Kazakhstan "
        "and Kyrgyzstan"
    ),
    "just ahead of respiratory diseases",
    "In the latest windows circulatory disease comes first in every country",
    "The group in second place differs: the residual group in Kazakhstan",
    (
        "respiratory diseases are the largest single group in four of the five countries, and ischaemic heart disease "
        "is the largest in Kazakhstan"
    ),
    "the first place goes to ischaemic heart disease in Kyrgyzstan",
    "Ischaemic heart diseases come first in the other four countries",
    "its latest rate is",
    "is the largest category of other circulatory deaths in Uzbekistan in every ICD-10 year",
    "its share of the group was highest in 2013 and lowest in 2022",
    "across the ten country-windows",
    "highest in Kazakhstan",
    "Circulatory disease leads for both sexes in every latest window except for women in Kazakhstan",
    "Kyrgyzstan also meets the completeness rule on these years",
    "The four versions give three different orders of Kazakhstan, Turkmenistan and Uzbekistan",
    "Turkmenistan is first in three of the four",
    "the two reversals among Kazakhstan, Turkmenistan and Uzbekistan",
    (
        "Among Kazakhstan, Turkmenistan and Uzbekistan, Kazakhstan has the highest rate for transport injuries in all "
        "four versions"
    ),
    "Kyrgyzstan's transport rate is slightly above Kazakhstan's as registered",
    "Kazakhstan has the highest rate for suicide in every version",
    "Kazakhstan has the lowest rate of ischaemic heart disease in every version",
    "Uzbekistan has the highest rate of other circulatory diseases in every version",
    "Every ratio in the table is above 1",
    "The ratio to the regional rate was higher in the last five years before the pandemic than in",
    "completeness rose by the same factor",
    "(Tajikistan's latest window)",
    "in the early windows of Kazakhstan and Uzbekistan",
    "in every country and window",
    "reverses one usable change for both sexes",
    "for Turkmenistan's men",
    "turns the fall in cerebrovascular YLL into a rise",
    "and four of them include the COVID-19 pandemic",
):
    paper_claim(en, *as_in_writeup(en))
for phrase, en in (  # statements that the manuscript words in its own way, with the test of the write-up's claim
    (
        "circulatory disease took the largest share of years of life lost (YLL) in every latest window",
        CIRCULATORY_FIRST,
    ),
    (
        "circulatory disease, with its three groups counted together (post hoc), as the largest cause of lost years of life",
        CIRCULATORY_FIRST,
    ),
    ("as the largest cause of lost years of life in every latest window", CIRCULATORY_FIRST),
    ("Kazakhstan, Turkmenistan and Uzbekistan, where registration met the rule in both windows", THREE_FELL),
    ("in the three countries whose registration is complete enough to compare over time", THREE_FELL),
    ("Uzbekistan registered no death under the COVID-19 codes", "It has no death under U07.1 or U07.2 in"),
    (
        "higher all-cause death rates than the WHO European Region in every period examined",
        "All five countries had higher all-cause death rates than the WHO European Region in every period examined",
    ),
    (
        (
            "Registered all-cause YLL agreed with GBD 2023, which uses these registers, in the latest windows of "
            "three countries"
        ),
        "agree on the total for three countries",
    ),
    ("Of the latest windows, three meet the completeness rule", "Three latest windows meet the completeness rule"),
    ("Turkmenistan leads three of the four versions", "Turkmenistan is first in three of the four"),
    (
        (
            "Of the fifteen measures and the ratios to WHO/Europe's Central Asian group (CARINFONET) that the plan "
            "registered"
        ),
        "eleven further causes",
    ),
    ("which are fewer than the plan's rule asks of a window", "its two years also fall short of the three-year rule"),
    ("Kyrgyzstan and Tajikistan register too few deaths for their rates to be compared", BELOW_RULE),
    ("incomplete registration in two countries", BELOW_RULE),
    ("the two benchmarks of completeness disagree for Kyrgyzstan and Uzbekistan", BENCHMARKS_DISAGREE),
    ("they disagree for Kyrgyzstan and Uzbekistan", BENCHMARKS_DISAGREE),
    (
        "while the number of deaths at ages 75 and over stays level",
        "deaths from all causes at these ages changed little",
    ),
    (
        (
            "the first category in Kazakhstan is the remainder of the nervous system chapter, which holds G93, followed by "
            "ill-defined causes"
        ),
        (
            "In Kazakhstan the first category is the remainder of the nervous system chapter, which holds G93, followed by "
            "ill-defined causes"
        ),
    ),
    (
        "is third of the four countries as registered and second after the division",
        "is third of the four as registered and second after the division",
    ),
):
    paper_claim(phrase, *as_in_writeup(en))

paper_claim("Completeness in the latest windows ranged from",
            lambda: extremes(Q, "completeness", window="latest", sex="ALL") == ("TJK", "KAZ"),
            f"{Q}: latest, sex=ALL; the lowest completeness is TJK's and the highest KAZ's")  # fmt: skip
paper_claim("{{kaz_latest_share_circulatory}} of YLL in Kazakhstan to {{uzb_latest_share_circulatory}} in Uzbekistan",
            lambda: all(first(c, "latest") == "circulatory" for c in C)
            and extremes(YC, "share_of_yll", window="latest", sex="ALL", rank="1") == ("KAZ", "UZB"),
            f"{YC}: rank 1, latest, sex=ALL; circulatory in every country, lowest share KAZ, highest UZB")  # fmt: skip
# A new amendment heading in ANALYSIS_PLAN.md makes this claim fail until the sentence counts it, so the heading, the
# sentence of the manuscript and the numbers of this test go into one commit (see amendment 12, item 5b).
paper_claim("Six of the twelve amendments are dated before the results they concern",
            lambda: len(plan_amendments()) == 12 and sum(", before " in h for h in plan_amendments()) == 6,
            "ANALYSIS_PLAN.md: headings of the amendments; twelve in all, six dated before the results they concern")  # fmt: skip
for en in ("with GBD's life table, which does not use the split, they gave the same YLL",
           "no rank of the main analysis changed"):  # fmt: skip
    paper_claim(en, *as_in_writeup(en))
paper_claim("and every window of the analysis meets this rule",
            lambda: all(r["enough_years"] == "True" for r in table(Q)), f"{Q}: column enough_years")  # fmt: skip
ILL_DEFINED_CAVEAT = ("TJK", "TKM")  # the latest windows with ill-defined causes at 10% of deaths or more
for phrase in ("cause shares of Tajikistan and Turkmenistan include many ill-defined causes",
               "many ill-defined causes in two"):  # fmt: skip
    paper_claim(phrase,
                lambda: tuple(sorted(r["iso3"] for r in rows(Q, window="latest", sex="ALL")
                                     if float(r["ill_defined_share"]) >= 0.10)) == ILL_DEFINED_CAVEAT,
                f"{Q}: latest, sex=ALL; the windows with ill_defined_share of 0.10 or more are TJK's and TKM's")  # fmt: skip


# Claims added after the reviews of the manuscript on 2026-12-21. Since amendment 12 the write-up words four of them
# in the same way, and those four take the test of the write-up's claim.
for en in ("so by the UN-based benchmark the gap to the Region widened",
           "years that the ratio does not cover and that include the pandemic",
           "so nothing is concluded about Kyrgyzstan's gap"):  # fmt: skip
    paper_claim(en, *as_in_writeup(en))
paper_claim("and it also turns into rises the falls of diabetes",
            lambda: {(r["iso3"], r["sex"], r["group"]) for r in rows(D, sensitivity="ill_defined_spread",
                                                                    kind="sign of rate change")}
            == {("TKM", "ALL", "cerebrovascular"), ("TKM", "ALL", "diabetes"), ("TKM", "MALE", "diabetes"),
                ("TKM", "MALE", "other_circulatory")}
            and all(float(r["main"]) < 0 < float(r["sensitivity_value"])
                    for r in rows(D, sensitivity="ill_defined_spread", kind="sign of rate change"))
            and len(rows(D, kind="sign of rate change")) == 5,
            f"{D}: sign of rate change; four rows for ill_defined_spread, every one a fall that becomes a rise, and "
            "five in all")  # fmt: skip
paper_claim("Kazakhstan's registered deaths exceed the UN's estimate in 2012, 2019 and 2023",
            lambda: [r["year"] for r in rows(QY, iso3="KAZ", sex="ALL") if float(r["completeness"]) > 1]
            == ["2012", "2019", "2023"],
            f"{QY}: KAZ, sex=ALL; the years with completeness above 1")  # fmt: skip
paper_claim("with the steepest change of both from 2010 to 2011",
            *as_in_writeup("with the steepest change of both from 2010 to 2011"))  # fmt: skip
paper_claim("is above 10% in two of the five years of its latest window",
            lambda: sum(yearly_share("ill_defined", y) > 0.10 for y in range(2020, 2025)) == 2
            and cell(Q, "years", iso3="KAZ", window="latest", sex="ALL") == "2020-2024",
            f"{DS}: KAZ, ill_defined, 2020 to 2024")  # fmt: skip
paper_claim("and above it for women",
            lambda: value(Q, "ill_defined_share", iso3="KAZ", window="latest", sex="FEMALE") >= 0.10,
            f"{Q}: KAZ, latest, FEMALE; column ill_defined_share")  # fmt: skip
paper_claim("Kazakhstan's latest window would be of high quality and the latest windows of the other four countries of "
            "intermediate quality",
            lambda: {r["iso3"] for r in rows(Q, window="latest", sex="ALL")
                     if float(r["completeness"]) > 0.90 and float(r["ill_defined_share"]) < 0.10} == {"KAZ"}
            and not any(float(r["completeness"]) < 0.70 or float(r["ill_defined_share"]) > 0.20
                        for r in rows(Q, window="latest", sex="ALL")),
            f"{Q}: latest, sex=ALL; completeness above 0.90 with ill-defined causes below 0.10 only in KAZ, and no "
            "window below 0.70 or above 0.20")  # fmt: skip
paper_claim("and Tajikistan's peaked at",
            lambda: max(rows(YY, iso3="TJK", sex="ALL", group="all_causes"),
                        key=lambda r: float(r["standardised_rate"]))["year"] == "1993",
            f"{YY}: TJK, all_causes, sex=ALL; the year with the highest standardised_rate")  # fmt: skip
paper_claim("far above the",
            lambda: value(WC, "rate_ratio", iso3="UZB", sex="ALL", group="circulatory")
            > value(W, "rate_ratio", iso3="UZB", sex="ALL", group="all_causes") + 0.10,
            f"{WC} and {W}: UZB, sex=ALL; circulatory against all_causes")  # fmt: skip
paper_claim("In Kazakhstan completeness rose and in Uzbekistan it fell little",
            lambda: value(Q, "completeness", iso3="KAZ", window="latest", sex="ALL")
            > value(Q, "completeness", iso3="KAZ", window="early", sex="ALL")
            and 0 < value(Q, "completeness", iso3="UZB", window="early", sex="ALL")
            - value(Q, "completeness", iso3="UZB", window="latest", sex="ALL") < 0.05,
            f"{Q}: KAZ and UZB, sex=ALL; completeness of the two windows")  # fmt: skip
SEX_GAP = {("KGZ", "latest"), ("TJK", "latest"), ("TKM", "latest"), ("UZB", "early"), ("UZB", "latest")}
paper_claim("in the latest windows of Kyrgyzstan, Tajikistan and Turkmenistan and in both windows of Uzbekistan",
            lambda: {(c, w) for c in C for w in ("early", "latest")
                     if abs(value(SX, "completeness", iso3=c, window=w, sex="MALE")
                            - value(SX, "completeness", iso3=c, window=w, sex="FEMALE")) >= 0.05} == SEX_GAP,
            f"{SX}: the country-windows where completeness of men and women differs by 0.05 or more")  # fmt: skip


def child_ratios() -> list[float]:
    """The change of respiratory and infectious diseases in Turkmenistan and Uzbekistan, both sexes."""
    return [value(W, "rate_ratio", iso3=c, sex="ALL", group=g) for c in ("TKM", "UZB") for g in ("respiratory",
                                                                                                "infectious")]  # fmt: skip


paper_claim("respiratory and infectious diseases fell to between",
            lambda: min(child_ratios()) == value(W, "rate_ratio", iso3="TKM", sex="ALL", group="infectious")
            and max(child_ratios()) == value(W, "rate_ratio", iso3="UZB", sex="ALL", group="respiratory"),
            f"{W}: TKM and UZB, sex=ALL, respiratory and infectious; the lowest ratio is TKM's infectious and the "
            "highest UZB's respiratory")  # fmt: skip
paper_claim("Most of that fall in completeness came at the change of cause list",
            lambda: value(QY, "completeness", iso3="TKM", year="1998", sex="ALL")
            - value(QY, "completeness", iso3="TKM", year="1999", sex="ALL")
            > 0.5 * (value(Q, "completeness", iso3="TKM", window="early", sex="ALL")
                     - value(Q, "completeness", iso3="TKM", window="latest", sex="ALL"))
            and [r["icd_list"] for r in rows(QY, iso3="TKM", sex="ALL") if r["year"] in ("1998", "1999")]
            == ["09N", "101"],
            f"{QY} and {Q}: TKM, sex=ALL; the fall from 1998 to 1999, when the list changes from 09N to 101, is more "
            "than half the fall between the windows")  # fmt: skip
paper_claim("Respiratory diseases led the early window in these three countries",
            lambda: all(first(c, "early") == "respiratory" for c in ("TJK", "TKM", "UZB")),
            f"{YC}: TJK, TKM and UZB, early, rank 1")  # fmt: skip


add("paper_claims_tested", lambda: (float(len(PAPER_CLAIMS)), "paper/claims.csv: number of rows (statements tested)"),
    n0)  # fmt: skip

# --- numbers that may be typed by hand ---------------------------------------------------------------------------
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
MONTHS_RU = "января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря"
TYPED = [  # (pattern, what it is and where it comes from); patterns are applied in this order
    (r"(?<![\w.])@\w[\w:.#$%&+?<>~/-]*", "the key of a citation in the manuscript, resolved from paper/references.bib"),
    (r"\bpp?\. \d+(?:-\d+)?", "a page of a cited source, in a citation of the manuscript"),
    (r"<?https?://[^\s<>)]+>?", "a web address"),
    (r"\{[#.][^{}\n]*\}", "a label or attribute of pandoc in the manuscript (a section, figure or table)"),
    (r"\bCOVID-19\b|\bSHA-256\b", "a name that contains a number"),
    (rf"\b\d{{1,2}} (?:{MONTHS}|{MONTHS_RU}) 20\d\d\b", "a date"),
    (r"\b\d\d:\d\d UTC\b", "a commit time from the git log of this repository"),
    (r"\b[A-Z]\d\d(?:\.\d)?(?:-[A-Z]\d\d(?:\.\d)?)?\b", "an ICD-10 code or range of codes"),
    (r"\b(?:ICD|МКБ)-(?:9|10)\b", "the name of a revision of the ICD"),
    (r"\b[Ll]ist 1(?:01)?\b", "the name of a cause list of the WHO Mortality Database"),
    (
        (
            r"\b(?:[Aa]mendments?|[Пп]оправк[а-яё]*|[Ss]ections?|[Ff]igure|Table|rule|item|step) \d+(?:\.\d+)?"
            r"(?: and \d+(?:\.\d+)?)?"
        ),
        "a reference to the plan (in English or Russian), a figure, a step of the recipe or a table of a source",
    ),
    (
        r"\b0[.,]80\b|\b0\.67\b|\b1\.5\b|\b(?:10|20)\s?%|\b100[,\u00a0]000\b",
        "a constant of ANALYSIS_PLAN.md (sections 5, 6 and 8)",
    ),
    (r"\bat most 20 codes\b", "the length of the list of most frequent codes in an answer of who-europe-mcp"),
    (
        r"\bages? (?:70-74|75-79|75)\b|\b75 and over\b|\bвозраст 75 лет\b",
        "an age or age group that names a column of posthoc_kazakhstan_by_age.csv",
    ),
    (r"\babove 1\b", "the ratio at which two rates are equal"),
    (r"\bTables? S\d+(?: (?:to|and) S\d+)?\b", "a reference to a supplementary table of the manuscript"),
    (r"\b85 (?:or later|and over)\b", "the open top age group of the WHO GHE loss function (Table 2.1 of WHO's paper)"),
    (r"\b(?:70|90)%", "the completeness classes of Mathers et al. 2005 (references of the manuscript)"),
    (r"\bCC BY(?:-[A-Z]+)* \d\.\d IGO\b", "the name and version of a Creative Commons licence"),
    (r"\b13th\b", "Aimyshev et al. 2025 (Sources)"),
    (r"\bBox 1\.2\b|\bврезка 1\.2\b", "a box of the OECD review of 2018 (Sources)"),
    (r"\b40\.39%|\b33\.38%", "Akhmedullin et al. 2026 (Sources)"),
    (r"\b2000-2023\b", "the years in the title of WHO's methods paper (Sources)"),
    (r"\b2014-2022\b", "the years of the records analysed by Aimyshev et al. 2025 and Akhmedullin et al. 2026"),
    (r"(?<![\d-])(?:19|20)\d\ds?(?![\d-])", "a single year or a decade that labels a value or names a source"),
]  # a range of years is no allowed form: apart from the two ranges of cited sources it is filled from the tables


def key_years_not_typed(template: str) -> list[str]:
    """Placeholders whose name holds a year that is not typed in the same paragraph, as "key (year)".

    A placeholder such as {{kaz_circ_2008}} is read from the table row of 2008, so the sentence around it must name
    2008. The check is by paragraph and cannot tell which of two years of a paragraph stands beside which value.
    """
    missing = []
    for paragraph in template.split("\n"):
        typed = set(re.findall(r"(?<![\d_])(?:19|20)\d\d(?!\d)", re.sub(r"\{\{[a-z0-9_]+\}\}", " ", paragraph)))
        for key in dict.fromkeys(re.findall(r"\{\{([a-z0-9_]+)\}\}", paragraph)):
            missing += [f"{key} ({year})" for year in re.findall(r"(?<=_)(?:19|20)\d\d(?![0-9])", key)
                        if year not in typed]  # fmt: skip
    return missing


def typed_numbers(template: str) -> list[str]:
    """Numbers typed into a template that match none of the forms in TYPED."""
    body = re.sub(r"```.*?```", " ", re.split(r"\n## Sources\n", template)[0], flags=re.DOTALL)
    body = re.sub(r"\{\{[a-z0-9_]+\}\}|`[^`\n]*`|\]\([^)\n]*\)", " ", body)
    for pattern, _ in TYPED:
        body = re.sub(pattern, " ", body)
    return re.findall(r"\S*\d\S*", body)
